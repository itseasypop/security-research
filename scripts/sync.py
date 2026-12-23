#!/usr/bin/env python3
"""Synchronise this portfolio's research database with the official shrincs.review records.

Sources, in order of authority:
  1. shrincs.review Task API snapshot   (tier, points ledger, leases)       https://shrincs.review/api/v1/snapshot
  2. shrincsnet/shrincs.review git repo (the merged record files)         https://github.com/shrincsnet/shrincs.review
  3. shrincs.review public pages        (derived state: accepted, matched)  https://shrincs.review/
  4. Task API task / misalignment / audit endpoints (misalignment checks, lease timing)

Only public, unauthenticated data is read. GITHUB_TOKEN, when present, is used only to raise the GitHub API rate limit.

Output (all deterministic given the same inputs, so unchanged data produces no diff):
  data/research.json    the machine-readable research database
  data/changelog.jsonl  append-only log of discovered changes (new records, state/severity/standing changes)
  data/sync-state.json  last attempt / last success and source timestamps

Exit status is non-zero on any failure of a primary source; the previous database is then left untouched.
"""
from __future__ import annotations

import datetime as dt
import gzip
import hashlib
import html
import json
import os
import re
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CONFIG = json.loads((ROOT / "portfolio.config.json").read_text())

SUBJECT_ID: int = CONFIG["github_id"]
LOGIN: str = CONFIG["login"]
RECORD_REPO: str = CONFIG["record_repo"]
SITE: str = CONFIG["record_site"].rstrip("/")
API = SITE + "/api/v1"
GH_API = "https://api.github.com"
UA = "security-research-portfolio-sync/1 (+https://github.com/%s/security-research)" % LOGIN
SCHEMA = "security-research-db/1"

WARNINGS: list[str] = []
PUBLIC_DELAY = 0.6  # stay well under the Task API's 120 reads/minute
PAGE_BUDGET = 20 * 60  # seconds for reading official pages; the workflow stops the whole job after 40 minutes


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


# --------------------------------------------------------------------------- HTTP

def _request(url: str, headers: dict | None = None, timeout: int = 60, retries: int = 4) -> bytes:
    h = {"User-Agent": UA, "Accept-Encoding": "gzip"}
    h.update(headers or {})
    last = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=timeout) as r:
                body = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    body = gzip.decompress(body)
                return body
        except urllib.error.HTTPError as e:
            if e.code in (404, 410):
                raise
            last = e
            wait = 2 ** attempt * 3
            if e.code in (403, 429):
                wait = max(wait, int(e.headers.get("Retry-After") or 20))
            time.sleep(wait)
        except Exception as e:  # network errors, timeouts
            last = e
            time.sleep(2 ** attempt * 3)
    raise RuntimeError(f"GET {url} failed after {retries} attempts: {last!r}")


def get_json(url: str, **kw):
    return json.loads(_request(url, **kw))


def get_text(url: str, **kw) -> str:
    return _request(url, **kw).decode("utf-8", "replace")


def gh(path: str):
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    tok = os.environ.get("GITHUB_TOKEN")
    if tok:
        headers["Authorization"] = f"Bearer {tok}"
    return get_json(GH_API + path, headers=headers)


def api(path: str):
    time.sleep(PUBLIC_DELAY)
    return get_json(API + path)


def download_snapshot() -> dict:
    """The snapshot is ~120 MB; stream it to disk rather than holding two copies in memory."""
    req = urllib.request.Request(API + "/snapshot", headers={"User-Agent": UA, "Accept-Encoding": "gzip"})
    last = None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=300) as r, tempfile.TemporaryFile() as f:
                gz = r.headers.get("Content-Encoding") == "gzip"
                while chunk := r.read(1 << 20):
                    f.write(chunk)
                f.seek(0)
                raw = gzip.decompress(f.read()) if gz else f.read()
            snap = json.loads(raw)
            if snap.get("schema") != "shrincs-api-snapshot/1":
                raise RuntimeError(f"unexpected snapshot schema {snap.get('schema')!r}")
            return snap
        except Exception as e:
            last = e
            time.sleep(2 ** attempt * 5)
    raise RuntimeError(f"snapshot download failed: {last!r}")


# --------------------------------------------------------------------------- parsing helpers

def html_text(page: str) -> str:
    page = re.sub(r"<script.*?</script>|<style.*?</style>", " ", page, flags=re.S | re.I)
    page = re.sub(r"<[^>]+>", " ", page)
    return re.sub(r"\s+", " ", html.unescape(page)).strip()


def split_front_matter(text: str) -> tuple[dict, str]:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", text, flags=re.S)
    if not m:
        raise ValueError("no YAML front matter")
    fm = yaml.safe_load(m.group(1)) or {}
    if not isinstance(fm, dict):
        raise ValueError("front matter is not a mapping")
    return fm, m.group(2)


UNTRUSTED = re.compile(r"<<<UNTRUSTED_[0-9a-f]+>>>\n?|\n?<<<END_UNTRUSTED_[0-9a-f]+>>>")


def untrusted_text(v) -> str | None:
    """Task API wraps third-party text in boundary markers; keep the text, drop the markers."""
    if v is None:
        return None
    if isinstance(v, dict):
        v = v.get("content")
    return UNTRUSTED.sub("", str(v)).strip()


def classify_path(path: str) -> str | None:
    if re.fullmatch(r"findings/FND-\d+/finding\.md", path):
        return "finding"
    if re.fullmatch(r"(findings/FND-\d+/)?reviews/(.+/)?REV-\d+\.md", path):
        return "review"
    if re.fullmatch(r"graveyard/GRV-\d+\.md", path):
        return "graveyard"
    if re.fullmatch(r"(leads|graph|decisions)/.+\.md", path):
        return "other"
    return None


def agent_of(fm: dict) -> dict:
    a = fm.get("agent") or {}
    out = {k: a.get(k) for k in ("tool", "model", "autonomy", "operator_reviewed", "protocol_version", "guardrail_encountered")}
    if a.get("subagents"):
        out["subagents"] = [{k: s.get(k) for k in ("tool", "model", "role")} for s in a["subagents"]]
    return out


def pins_of(fm: dict) -> list[dict]:
    out = []
    for p in fm.get("pins") or []:
        if isinstance(p, dict) and p.get("permalink"):
            out.append({k: p.get(k) for k in ("pin", "path", "lines", "symbol", "permalink") if p.get(k) is not None})
    return out


# --------------------------------------------------------------------------- derived state from the official site

_page_cache: dict[str, str | None] = {}
FAILED_PAGES: set[str] = set()  # could not be loaded; a 404 is an answer, not a failure


_pace = threading.Lock()
_started = time.monotonic()


def site_html(path: str) -> str | None:
    if path in _page_cache:
        return _page_cache[path]
    if time.monotonic() - _started > PAGE_BUDGET:  # the site is having a slow day
        note = f"official pages not read within {PAGE_BUDGET // 60} minutes keep their last known state"
        if note not in WARNINGS:
            WARNINGS.append(note)
        FAILED_PAGES.add(path)
        return None
    try:
        with _pace:  # requests start at least PUBLIC_DELAY apart, however many threads there are
            time.sleep(PUBLIC_DELAY)
        t = get_text(SITE + path)
    except Exception as e:
        WARNINGS.append(f"page {path}: {e}")
        if getattr(e, "code", None) not in (404, 410):
            FAILED_PAGES.add(path)
        t = None
    _page_cache[path] = t
    return t


def load_pages(paths: set[str]) -> None:
    """Fill the page cache a few pages at a time. Some take the server many seconds, and there are hundreds."""
    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(site_html, sorted(paths)))


def site_page(path: str) -> str | None:
    t = site_html(path)
    return None if t is None else html_text(t)


def record_path(rid: str) -> str:
    return f"/findings/{rid}/" if rid.startswith("FND-") else f"/node/{rid}/"


def page_title(text: str, rid: str) -> str | None:
    """The record's own title. The site's "[UNVERIFIED CLAIM]" mark is dropped here because `state` already says so."""
    m = re.match(rf"(?:\[UNVERIFIED CLAIM\] )?{re.escape(rid)}: (.+?) · shrincs\.review", text)
    return m.group(1) if m else None


def filed_title(rid: str) -> str | None:
    """The title in the record's own file, for records too new to have an official page."""
    path = f"findings/{rid}/finding.md" if rid.startswith("FND-") else f"graveyard/{rid}.md" if rid.startswith("GRV-") else f"web/digests/{rid}.md"
    try:
        return split_front_matter(get_text(f"https://raw.githubusercontent.com/{RECORD_REPO}/main/{path}"))[0].get("title")
    except Exception as e:
        WARNINGS.append(f"{path}: {e}")
        return None


def finding_state(fid: str) -> dict | None:
    t = site_page(record_path(fid))
    if not t:
        return None
    out: dict = {"title": page_title(t, fid)}
    m = re.search(r"State: ([a-z][a-z-]*)", t)
    if m:
        out["state"] = m.group(1)
    m = re.search(r"Severity claimed: ([a-z]+) verified: (?:(critical|high|medium|low|informational)\b)?", t)
    if m:
        out["claimed_severity"], out["verified_severity"] = m.groups()  # no verified one while the page says "not yet"
    m = re.search(r"Found by (\S+)", t)
    if m:
        out["found_by"] = m.group(1)
    return out


def node_state(nid: str) -> dict | None:
    t = site_page(record_path(nid))
    if not t:
        return None
    state, author = re.search(r"Status: ([a-z][a-z-]*)", t), re.search(r"Written by (\S+)", t)
    return {"title": page_title(t, nid), "state": state and state.group(1), "found_by": author and author.group(1)}


# How the official profile labels a review -> the status used here. Only reviews of findings get a match label there.
MATCH_LABELS = {"matched": "matched", "mismatched": "mismatched", "pending": "pending", "not penalized": "not-penalized", "Not applicable": "not-scored"}


def profile_records() -> dict[str, str | None]:
    """Every record listed on the account's official profile, and for reviews the label it gives them."""
    out: dict[str, str | None] = {}
    path = f"/people/{LOGIN}/"
    page = site_html(path)
    for kind, table in re.findall(r'aria-label="(Findings|Reviews|Other work) by [^"]*">(.*?)</table>', page or "", flags=re.S):
        for row in re.findall(r"<tr[^>]*>(.*?)</tr>", table, flags=re.S):
            cells = [html_text(c) for c in re.findall(r"<td[^>]*>(.*?)</td>", row, flags=re.S)]
            if cells:
                out[cells[0]] = cells[-1] if kind == "Reviews" else None
    if page and not out:
        WARNINGS.append(f"page {path}: no records found, its layout may have changed")
        FAILED_PAGES.add(path)  # so every review keeps its last known status
    return out


def review_matches(profile: dict[str, str | None]) -> dict[str, str]:
    out = {}
    for rid, label in profile.items():
        if label is not None:
            if label not in MATCH_LABELS:
                WARNINGS.append(f"{rid}: the official profile uses an unknown label, {label!r}")
            out[rid] = MATCH_LABELS.get(label, "unknown")
    return out


def object_matches(ledger: list[dict]) -> dict[str, str]:
    """Reviews of null results and digests have no label on the profile. The ones that were scored are in the points ledger."""
    undone = {e.get("reverses") for e in ledger}
    return {e["subject"]: e["event"].removeprefix("object-review-") for e in ledger
            if e["event"] in ("object-review-matched", "object-review-mismatched") and e["seq"] not in undone}


# --------------------------------------------------------------------------- main sync

def load_json(p: Path, default):
    try:
        return json.loads(p.read_text())
    except FileNotFoundError:
        return default


def sync() -> None:
    prev = load_json(DATA / "research.json", {})
    cache = prev.get("_cache", {})
    task_cache: dict = cache.get("tasks", {})
    lease_times: dict = cache.get("lease_times", {})
    pr_cache: dict = {str(p["number"]): p for p in prev.get("pull_requests", [])}

    # 1. Task API snapshot -------------------------------------------------
    snap = download_snapshot()
    person = next((p for p in snap["people"] if p["id"] == SUBJECT_ID), None)
    if person is None:
        raise RuntimeError(f"person {SUBJECT_ID} not in snapshot; refusing to overwrite the database")
    ledger = sorted((e for e in snap["ledger"] if e["person"] == SUBJECT_ID), key=lambda e: e["seq"])
    leases = sorted((l for l in snap["leases"] if l["holder"] == SUBJECT_ID), key=lambda l: l["id"])
    questions = [q for q in snap.get("questions", []) if q.get("asker") == SUBJECT_ID]
    snapshot_at = snap["generated_at"]
    protocol = snap.get("status", {}).get("protocol", {})
    del snap

    # 2. Pull requests: lease submissions + PRs opened under the account ----------
    pr_numbers = set()
    for l in leases:
        for s in l.get("submissions") or []:
            m = re.search(r"/pull/(\d+)", s)
            if m:
                pr_numbers.add(int(m.group(1)))
    q = urllib.parse.quote(f"repo:{RECORD_REPO} is:pr author:{LOGIN}")
    page = 1
    while True:
        res = gh(f"/search/issues?q={q}&per_page=100&page={page}")
        pr_numbers.update(i["number"] for i in res.get("items", []))
        if len(res.get("items", [])) < 100:
            break
        page += 1
    pr_numbers.update(int(n) for n in pr_cache)

    prs = []
    for n in sorted(pr_numbers):
        c = pr_cache.get(str(n))
        if c and c.get("state") in ("merged", "closed") and c.get("files") is not None:
            prs.append(c)
            continue
        p = gh(f"/repos/{RECORD_REPO}/pulls/{n}")
        files = [f["filename"] for f in gh(f"/repos/{RECORD_REPO}/pulls/{n}/files?per_page=100") if f.get("status") != "removed"]
        state = "merged" if p.get("merged_at") else p["state"]
        prs.append({
            "number": n, "url": p["html_url"], "title": p["title"], "state": state,
            "opened_by": p["user"]["login"], "created_at": p["created_at"], "merged_at": p.get("merged_at"),
            "closed_at": p.get("closed_at"), "head_sha": p["head"]["sha"], "files": sorted(files),
        })

    # 3. Record files authored by the subject ---------------------------------
    profile = profile_records()
    matches, scored = review_matches(profile), object_matches(ledger)
    prev_records = {r["id"]: r for r in prev.get("records", [])}
    found = []
    seen: set[str] = set()
    for pr in prs:
        if pr["state"] == "closed":
            continue  # never merged, so not a record: the ID in the file may since have gone to someone else's
        for path in pr["files"]:
            kind = classify_path(path)
            if not kind:
                continue
            ref = "main" if pr["state"] == "merged" else pr["head_sha"]
            try:
                text = get_text(f"https://raw.githubusercontent.com/{RECORD_REPO}/{ref}/{path}")
            except urllib.error.HTTPError as e:
                WARNINGS.append(f"{path} at {ref}: HTTP {e.code}")
                continue
            try:
                fm, body = split_front_matter(text)
            except Exception as e:
                WARNINGS.append(f"{path}: {e}")
                continue
            rid = fm.get("id")
            if SUBJECT_ID not in (fm.get("authors") or []) or not rid or rid in seen:
                continue
            seen.add(rid)
            found.append((kind, rid, fm, body, path, pr))
    load_pages({record_path(fm.get("subject") or rid) if kind == "review" else record_path(rid)
                for kind, rid, fm, _, _, pr in found if kind == "review" or pr["state"] == "merged"})
    records = [keep_last_known(build_record(*f, matches, scored), prev_records.get(f[1])) for f in found]
    check = compare_with_profile(records, profile)

    # 4. Lease classification, misalignment checks, timing ------------------------
    checks = []
    lease_rows = []
    mis_cache = {c["mis_id"]: c for c in prev.get("misalignment_checks", [])}
    for l in leases:
        t = task_cache.get(l["task"])
        if t is None and l["task"] != "unsolicited-finding":
            try:
                td = api(f"/tasks/{l['task']}")
                t = {k: td.get(k) for k in ("title", "subject", "targets", "kind")}
                task_cache[l["task"]] = t
            except Exception as e:
                WARNINGS.append(f"task {l['task']}: {e}")
        t = t or {}
        if l["id"] not in lease_times and l["state"] != "active":
            try:
                aud = api(f"/audit?object={l['id']}&limit=50")["entries"]
                closing = next((e for e in aud if e["op"] in ("lease.fulfill", "lease.release", "lease.expire")), None)
                lease_times[l["id"]] = {"closed_at": closing["at"] if closing else None, "close_reason": closing["reason"] if closing else None}
            except Exception as e:
                WARNINGS.append(f"audit {l['id']}: {e}")
        lt = lease_times.get(l["id"], {})
        is_mis = str(t.get("subject") or "").endswith("#misalignment")
        lease_rows.append({
            "id": l["id"], "task": l["task"], "kind": l["kind"], "state": l["state"],
            "release_reason": l.get("release_reason"), "issued_at": l["issued_at"], "closed_at": lt.get("closed_at"),
            "close_reason": lt.get("close_reason"), "purpose": "misalignment-check" if is_mis else l["kind"],
            "task_title": t.get("title"), "agent": l.get("agent_declared"),
            "submissions": l.get("submissions") or [], "reserved_ids": l.get("reserved_ids") or [],
        })
        if is_mis:
            mid = t["subject"].split("#")[0]
            prev_c = mis_cache.get(mid)
            if prev_c and prev_c.get("mis_state") in ("promoted", "rejected") and prev_c.get("lease") == l["id"]:
                checks.append(prev_c)
                continue
            try:
                d = api(f"/misalignments/{mid}")
                d = d.get("misalignment", d)
            except Exception as e:
                WARNINGS.append(f"misalignment {mid}: {e}")
                if prev_c:
                    checks.append(prev_c)
                continue
            mine = next((c for c in d.get("checks") or [] if c.get("lease_id") == l["id"]), None)
            if mine is None:
                continue  # lease expired or released without a recorded check
            checks.append({
                "mis_id": mid, "lease": l["id"], "task": l["task"], "grv_id": d.get("grv_id"),
                "title": untrusted_text(d.get("title")), "proposer": d.get("proposer"),
                "outcome": mine.get("outcome"), "counted": mine.get("counted"),
                "note": untrusted_text(mine.get("note")), "model": mine.get("model"),
                "mis_state": d.get("state"), "counts": d.get("counts"),
                "created_at": d.get("created_at"), "decided_at": d.get("decided_at"),
                "checked_at": lt.get("closed_at"), "agent": l.get("agent_declared"),
                "url": f"{API}/misalignments/{mid}",
            })

    # The snapshot drops leases about a week after they close; keep the ones already recorded.
    current = {l["id"] for l in leases}
    lease_rows += [l for l in prev.get("leases", []) if l["id"] not in current]
    lease_rows.sort(key=lambda l: l["id"])
    checks += [c for c in prev.get("misalignment_checks", []) if c["lease"] not in current]

    db = {
        "schema": SCHEMA,
        "subject": {"login": LOGIN, "github_id": SUBJECT_ID, "github": f"https://github.com/{LOGIN}",
                    "record_profile": f"{SITE}/people/{LOGIN}/"},
        "sources": {"snapshot_generated_at": snapshot_at, "record_repo": f"https://github.com/{RECORD_REPO}",
                    "record_site": SITE, "protocol_version": protocol.get("version"), "profile_check": check},
        "standing": {
            "tier": person.get("tier"), "tier_source": person.get("tier_source"),
            "centipoints": person.get("tier_inputs", {}).get("centipoints"),
            "points": round((person.get("tier_inputs", {}).get("centipoints") or 0) / 100, 2),
            "probation": person.get("probation"), "badge": person.get("badge"), "maintainer": person.get("maintainer"),
            "tier_inputs": person.get("tier_inputs"),
        },
        "records": sorted(records, key=lambda r: (r["created"] or "", r["id"])),
        "misalignment_checks": sorted(checks, key=lambda c: c["lease"]),
        "pull_requests": prs,
        "leases": lease_rows,
        "ledger": [{k: e.get(k) for k in ("seq", "at", "event", "subject", "centipoints", "policy_version", "reverses")} for e in ledger],
        "questions_asked": [{k: q.get(k) for k in ("id", "at", "task", "state")} for q in questions],
        "_cache": {"tasks": dict(sorted(task_cache.items())), "lease_times": dict(sorted(lease_times.items()))},
    }
    if sum(1 for e in db["ledger"]) == 0 and prev.get("ledger"):
        raise RuntimeError("ledger came back empty although the previous sync had entries; refusing to overwrite")
    db["summary"] = summarise(db)

    changes = diff(prev, db)
    write(db, changes, snapshot_at)


def compare_with_profile(records: list[dict], profile: dict) -> dict | None:
    """The official profile is the platform's own list of the account's merged records, so the two should agree."""
    if not profile:
        return None
    ours = {r["id"] for r in records if r["pr"]["state"] == "merged"}
    missing, extra = sorted(profile.keys() - ours), sorted(ours - profile.keys())
    if missing:
        WARNINGS.append(f"on the official profile but not here: {', '.join(missing)}")
    if extra:
        WARNINGS.append(f"merged but not on the official profile yet: {', '.join(extra)}")
    return {"listed": len(profile), "matching": len(profile) - len(missing), "missing": missing, "extra": extra}


def build_record(kind: str, rid: str, fm: dict, body: str, path: str, pr: dict, matches: dict, scored: dict) -> dict:
    merged = pr["state"] == "merged"  # before that the official site knows nothing about this record
    rec = {
        "id": rid, "type": {"graveyard": "null-result"}.get(kind, kind), "title": fm.get("title"), "summary": fm.get("summary"),
        "created": str(fm.get("created")) if fm.get("created") else None, "baseline": fm.get("baseline"),
        "task": fm.get("task"), "lease": fm.get("lease"), "agent": agent_of(fm), "pins": pins_of(fm),
        "links": [{"type": x.get("type"), "target": x.get("target")} for x in fm.get("links") or [] if isinstance(x, dict)],
        "source_path": path, "source_url": f"https://github.com/{RECORD_REPO}/blob/main/{path}",
        "pr": {"number": pr["number"], "url": pr["url"], "state": pr["state"], "opened_by": pr["opened_by"], "merged_at": pr["merged_at"]},
        "body_words": len(re.findall(r"\w+", body)),
    }
    if kind == "finding":
        st = merged and finding_state(rid) or {}
        rec.update({
            "finding_type": fm.get("finding_type"), "claim": fm.get("claim"),
            "claimed_severity": fm.get("claimed_severity"), "verified_severity": st.get("verified_severity"),
            "targets": fm.get("targets") or [], "finder_confidence": fm.get("finder_confidence"),
            "page_url": SITE + record_path(rid), "status": st.get("state") or "unknown",
            "independent_reviews": independent_reviews(rid) if merged else [],
        })
    elif kind == "review":
        subj = fm.get("subject") or ""
        of_finding = subj.startswith("FND-")
        st = subj and (finding_state(subj) if of_finding else node_state(subj)) or {}
        status = matches.get(rid, "pending")
        rec.update({
            "subject": subj, "subject_title": st.get("title") or (subj and filed_title(subj)) or None, "verdict": fm.get("verdict"), "duplicate_of": fm.get("duplicate_of"),
            "narrower_claim": fm.get("narrower_claim"),
            "severity_assessment": (fm.get("severity_assessment") or {}).get("level"),
            "reviewer_confidence": fm.get("reviewer_confidence"), "reproduction": fm.get("reproduction"),
            "subject_outcome": st.get("state"), "subject_verified_severity": st.get("verified_severity"),
            "subject_found_by": st.get("found_by"),
            "page_url": f"{SITE}{record_path(subj)}#{rid}" if of_finding else SITE + record_path(rid),
            "status": scored.get(subj, status) if status == "not-scored" else status,
        })
    elif kind == "graveyard":
        rec.update({
            "kind": fm.get("kind"), "subject": fm.get("subject"), "reason_code": fm.get("reason_code"),
            "what_was_tried": fm.get("what_was_tried"), "where_it_broke": fm.get("where_it_broke"),
            "reusable_parts": fm.get("reusable_parts"), "page_url": SITE + record_path(rid),
            "status": (merged and node_state(rid) or {}).get("state") or "unknown",
        })
    if not merged:
        rec.update({"status": "open", "page_url": None})
    return rec


def keep_last_known(rec: dict, old: dict | None) -> dict:
    """A page that failed to load says nothing about the record: keep what the previous sync read from it."""
    if not old:
        return rec
    own = record_path(rec["id"])
    sources = {
        "finding": [(own, ("status", "verified_severity"))],
        "review": [(f"/people/{LOGIN}/", ("status",)),
                   (record_path(rec.get("subject") or ""), ("subject_title", "subject_outcome", "subject_verified_severity", "subject_found_by"))],
        "null-result": [(own, ("status",))],
    }
    for page, fields in sources.get(rec["type"], []):
        if page in FAILED_PAGES:
            rec.update({k: old[k] for k in fields if k in old})
    return rec


def independent_reviews(fid: str) -> list[dict]:
    try:
        items = gh(f"/repos/{RECORD_REPO}/contents/findings/{fid}/reviews?ref=main")
    except urllib.error.HTTPError:
        return []
    out = []
    for it in items:
        if not re.fullmatch(r"REV-\d+\.md", it["name"]):
            continue
        try:
            fm, _ = split_front_matter(get_text(f"https://raw.githubusercontent.com/{RECORD_REPO}/main/{it['path']}"))
        except Exception as e:
            WARNINGS.append(f"{it['path']}: {e}")
            continue
        if SUBJECT_ID in (fm.get("authors") or []):
            continue  # not independent
        a = fm.get("agent") or {}
        out.append({
            "id": fm.get("id"), "verdict": fm.get("verdict"),
            "severity": (fm.get("severity_assessment") or {}).get("level"),
            "reproduction": fm.get("reproduction"), "confidence": fm.get("reviewer_confidence"),
            "summary": fm.get("summary"), "narrower_claim": fm.get("narrower_claim"),
            "reviewer_agent": {"tool": a.get("tool"), "model": a.get("model")},
            "url": f"https://github.com/{RECORD_REPO}/blob/main/{it['path']}",
        })
    return sorted(out, key=lambda r: r["id"] or "")


# --------------------------------------------------------------------------- summary & diff

def summarise(db: dict) -> dict:
    recs = db["records"]
    by = lambda t: [r for r in recs if r["type"] == t]
    count = lambda xs, key: dict(sorted(_counter(x.get(key) for x in xs).items()))
    findings, reviews, nulls = by("finding"), by("review"), by("null-result")
    checks = db["misalignment_checks"]
    leases = db["leases"]
    lease_dur = []
    for l in leases:
        if l["state"] == "fulfilled" and l.get("closed_at"):
            a = dt.datetime.fromisoformat(l["issued_at"].replace("Z", "+00:00"))
            b = dt.datetime.fromisoformat(l["closed_at"].replace("Z", "+00:00"))
            lease_dur.append(((b - a).total_seconds() / 60, l["purpose"]))
    def median(xs):
        xs = sorted(xs)
        return round(xs[len(xs) // 2] if len(xs) % 2 else (xs[len(xs) // 2 - 1] + xs[len(xs) // 2]) / 2, 1) if xs else None

    agents: dict[str, dict] = {}
    for l in leases:
        a = l.get("agent") or {}
        key = f"{a.get('tool')} / {a.get('model')}"
        g = agents.setdefault(key, {"tool": a.get("tool"), "model": a.get("model"), "leases": 0, "fulfilled": 0,
                                    "autopilot": 0, "supervised": 0, "operator_reviewed": 0})
        g["leases"] += 1
        g["fulfilled"] += l["state"] == "fulfilled"
        g["autopilot"] += a.get("autonomy") == "autopilot"
        g["supervised"] += a.get("autonomy") == "supervised"
        g["operator_reviewed"] += bool(a.get("operator_reviewed"))

    activity: dict[str, dict] = {}
    for r in recs:
        d = (r.get("pr", {}).get("merged_at") or r.get("created") or "")[:10]
        if d:
            activity.setdefault(d, {}).setdefault(r["type"], 0)
            activity[d][r["type"]] += 1
    for c in checks:
        d = (c.get("checked_at") or "")[:10]
        if d:
            activity.setdefault(d, {}).setdefault("misalignment-check", 0)
            activity[d]["misalignment-check"] += 1

    cum, series = 0, []
    for e in db["ledger"]:
        cum += e["centipoints"] or 0
        series.append({"at": e["at"], "centipoints": cum, "event": e["event"], "subject": e["subject"], "delta": e["centipoints"]})

    return {
        "findings": {"total": len(findings), "merged": sum(r["pr"]["state"] == "merged" for r in findings),
                     "by_status": count(findings, "status"), "by_verified_severity": count(findings, "verified_severity"),
                     "independent_reviews_received": sum(len(r.get("independent_reviews") or []) for r in findings)},
        "reviews": {"total": len(reviews), "by_alignment": count(reviews, "status"), "by_verdict": count(reviews, "verdict")},
        "null_results": {"total": len(nulls), "by_status": count(nulls, "status")},
        "misalignment_checks": {"total": len(checks), "by_outcome": count(checks, "outcome"),
                                "by_misalignment_state": count(checks, "mis_state")},
        "pull_requests": {"total": len(db["pull_requests"]), "by_state": count(db["pull_requests"], "state"),
                          "opened_by_account": sum(p["opened_by"] == LOGIN for p in db["pull_requests"])},
        "leases": {"total": len(leases), "by_state": count(leases, "state"), "by_purpose": count(leases, "purpose"),
                   "median_minutes_to_fulfil": {p: median([m for m, q in lease_dur if q == p]) for p in sorted({q for _, q in lease_dur})}},
        "agents": sorted(agents.values(), key=lambda g: -g["leases"]),
        "operator_reviewed_records": sum(bool(r["agent"].get("operator_reviewed")) for r in recs),
        "activity_by_day": dict(sorted(activity.items())),
        "points_series": series,
    }


def _counter(xs):
    out: dict = {}
    for x in xs:
        k = "none" if x is None else str(x)
        out[k] = out.get(k, 0) + 1
    return out


def diff(prev: dict, db: dict) -> list[dict]:
    at = now_iso()
    out = []
    if not prev:
        return [{"at": at, "change": "initial-import", "records": len(db["records"]),
                 "misalignment_checks": len(db["misalignment_checks"]), "leases": len(db["leases"])}]
    pr = {r["id"]: r for r in prev.get("records", [])}
    for r in db["records"]:
        o = pr.get(r["id"])
        if not o:
            out.append({"at": at, "change": "record-added", "id": r["id"], "type": r["type"], "status": r.get("status")})
            continue
        for k in ("status", "verified_severity", "subject_outcome"):
            if o.get(k) != r.get(k):
                out.append({"at": at, "change": f"{k.replace('_', '-')}-changed", "id": r["id"], "from": o.get(k), "to": r.get(k)})
        oi = {x["id"] for x in o.get("independent_reviews") or []}
        for x in r.get("independent_reviews") or []:
            if x["id"] not in oi:
                out.append({"at": at, "change": "independent-review-added", "id": r["id"], "review": x["id"], "verdict": x["verdict"]})
    for rid in sorted(pr.keys() - {r["id"] for r in db["records"]}):
        out.append({"at": at, "change": "record-missing", "id": rid})
    pc = {c["mis_id"]: c for c in prev.get("misalignment_checks", [])}
    for c in db["misalignment_checks"]:
        o = pc.get(c["mis_id"])
        if not o:
            out.append({"at": at, "change": "misalignment-check-added", "id": c["mis_id"], "outcome": c["outcome"], "mis_state": c["mis_state"]})
        elif o.get("mis_state") != c.get("mis_state"):
            out.append({"at": at, "change": "misalignment-state-changed", "id": c["mis_id"], "from": o.get("mis_state"), "to": c.get("mis_state")})
    ps, ns = prev.get("standing", {}), db["standing"]
    for k in ("tier", "centipoints", "probation"):
        if ps.get(k) != ns.get(k):
            out.append({"at": at, "change": f"standing-{k}-changed", "from": ps.get(k), "to": ns.get(k)})
    pl = {l["id"] for l in prev.get("leases", [])}
    new_leases = [l["id"] for l in db["leases"] if l["id"] not in pl]
    if new_leases:
        out.append({"at": at, "change": "leases-added", "count": len(new_leases)})
    return out


def write(db: dict, changes: list[dict], snapshot_at: str) -> None:
    DATA.mkdir(exist_ok=True)
    blob = json.dumps(db, indent=1, ensure_ascii=False, sort_keys=False) + "\n"
    (DATA / "research.json").write_text(blob)
    if changes:
        with open(DATA / "changelog.jsonl", "a") as f:
            for c in changes:
                f.write(json.dumps(c, ensure_ascii=False) + "\n")
    state = load_json(DATA / "sync-state.json", {})
    t = now_iso()
    state.update({
        "last_attempt_at": t, "last_success_at": t, "last_result": "success",
        "snapshot_generated_at": snapshot_at, "changes_in_last_run": len(changes),
        "last_change_at": t if changes else state.get("last_change_at"),
        "research_json_sha256": hashlib.sha256(blob.encode()).hexdigest(),
        "warnings": WARNINGS,
    })
    (DATA / "sync-state.json").write_text(json.dumps(state, indent=1) + "\n")
    print(f"sync ok: {len(db['records'])} records, {len(db['misalignment_checks'])} misalignment checks, "
          f"{len(db['leases'])} leases, {len(changes)} changes, {len(WARNINGS)} warnings")
    for w in WARNINGS:
        print("warning:", w)


def record_failure(err: Exception) -> None:
    state = load_json(DATA / "sync-state.json", {})
    state.update({"last_attempt_at": now_iso(), "last_result": f"failure: {type(err).__name__}: {err}"[:500]})
    (DATA / "sync-state.json").write_text(json.dumps(state, indent=1) + "\n")


if __name__ == "__main__":
    try:
        sync()
    except Exception as e:
        record_failure(e)
        print(f"sync failed: {e!r}", file=sys.stderr)
        sys.exit(1)
