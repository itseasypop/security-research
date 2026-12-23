#!/usr/bin/env python3
"""Build the static portfolio site (and the generated README / history sections) from data/research.json.

  python scripts/build_site.py            -> writes _site/, README.md dashboard block, docs/contribution-history.md
  python scripts/build_site.py --check    -> also fails if README/docs would change (CI drift check)
"""
from __future__ import annotations

import datetime as dt
import html
import json
import math
import re
import shutil
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import md  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "_site"
CONFIG = json.loads((ROOT / "portfolio.config.json").read_text())
DB = json.loads((ROOT / "data" / "research.json").read_text())
STATE = json.loads((ROOT / "data" / "sync-state.json").read_text())
PROFILE = yaml.safe_load((ROOT / "content" / "profile.yml").read_text())
SITE = CONFIG["record_site"].rstrip("/")
REPO = CONFIG["repo_url"]
REC_REPO = "https://github.com/" + CONFIG["record_repo"]
OWN = {r["id"]: r for r in DB["records"]}
S = DB["summary"]
e = lambda s: html.escape("" if s is None else str(s), quote=True)

TYPE_LABEL = {"finding": "Finding", "review": "Review", "null-result": "Null result", "misalignment-check": "Misalignment check"}
TYPE_CLS = {"finding": "s1", "review": "s2", "null-result": "s3", "misalignment-check": "s4"}
STATUS = {  # status -> (tone, icon, label)
    "accepted": ("good", "✓", "Accepted"), "matched": ("good", "✓", "Matched"), "promoted": ("good", "✓", "Promoted"),
    "fulfilled": ("good", "✓", "Fulfilled"), "confirm": ("good", "✓", "Confirm"),
    "mismatched": ("critical", "✕", "Mismatched"), "refuted": ("critical", "✕", "Refuted"), "rejected": ("critical", "✕", "Rejected"),
    "refute": ("critical", "✕", "Refute"), "duplicate": ("serious", "≡", "Duplicate"), "contested": ("serious", "!", "Contested"),
    "verifying": ("warning", "◔", "Verifying"), "in-review": ("warning", "◔", "In review"), "pending": ("warning", "◔", "Pending"),
    "open": ("warning", "◔", "Open"), "released": ("neutral", "↺", "Released"), "expired": ("neutral", "–", "Expired"),
    "withdrawn": ("neutral", "–", "Withdrawn"), "unknown": ("neutral", "?", "Unknown"),
}


def badge(status: str | None) -> str:
    tone, icon, label = STATUS.get(status or "unknown", ("neutral", "•", (status or "unknown").replace("-", " ").title()))
    return f'<span class="badge {tone}"><span aria-hidden="true">{icon}</span> {e(label)}</span>'


def fmt_day(iso: str | None) -> str:
    if not iso:
        return "—"
    d = dt.datetime.fromisoformat(iso.replace("Z", "+00:00")) if "T" in iso else dt.datetime.fromisoformat(iso)
    return d.strftime("%-d %b %Y")


def fmt_time(iso: str | None) -> str:
    if not iso:
        return "—"
    d = dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return d.strftime("%-d %b %Y, %H:%M UTC")


def parse(iso: str) -> dt.datetime:
    return dt.datetime.fromisoformat(iso.replace("Z", "+00:00"))


# --------------------------------------------------------------------------- linking

ID_RE = re.compile(r"\b(FND|GRV|REV)-\d{6}\b")


def autolink(fragment: str, root: str, self_id: str | None = None) -> str:
    """Link record IDs in rendered HTML text nodes (never inside existing links, code or headings)."""
    parts = re.split(r"(<[^>]+>)", fragment)
    depth = {"a": 0, "code": 0, "pre": 0, "h1": 0, "h2": 0}
    out = []
    for p in parts:
        m = re.match(r"<(/?)(\w+)", p)
        if m:
            tag = m.group(2).lower()
            if tag in depth:
                depth[tag] += -1 if m.group(1) else 1
            out.append(p)
            continue
        if any(depth.values()):
            out.append(p)
            continue

        def rep(mm):
            i = mm.group(0)
            if i == self_id:
                return i
            if i in OWN:
                return f'<a href="{root}research/{i}/">{i}</a>'
            if i.startswith("FND"):
                return f'<a href="{SITE}/findings/{i}/">{i}</a>'
            if i.startswith("GRV"):
                return f'<a href="{SITE}/node/{i}/">{i}</a>'
            return i
        out.append(ID_RE.sub(rep, p))
    return "".join(out)


# --------------------------------------------------------------------------- layout

NAV = [("research/", "Research"), ("case-studies/", "Case studies"), ("methodology/", "Methodology"),
       ("ai-orchestration/", "AI orchestration"), ("ai-disclosure/", "AI disclosure"), ("history/", "History"), ("data/", "Data")]


def page(path: str, title: str, body: str, desc: str = "", wide: bool = False, root: str | None = None) -> None:
    depth = path.count("/")
    root = "../" * depth if root is None else root
    cur = path.split("/")[0] + "/" if "/" in path else ""
    nav = "".join(
        f'<a href="{root}{h}"{" aria-current=\"page\"" if h == cur else ""}>{e(t)}</a>' for h, t in NAV)
    full_title = f"{title} · {PROFILE['name']}" if title != PROFILE["name"] else f"{PROFILE['name']} · {PROFILE['role']}"
    desc = desc or PROFILE["headline"]
    canonical = CONFIG["site_url"] + path.replace("index.html", "")
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="color-scheme" content="dark">
<meta name="theme-color" content="#0b0c0e">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{e(canonical)}">
<link rel="canonical" href="{e(canonical)}">
<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/style.css">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-head"><div class="wrap head-row">
  <a class="mark" href="{root}"><span class="glyph" aria-hidden="true"></span>{e(PROFILE['name'])}</a>
  <nav aria-label="Primary">{nav}</nav>
</div></header>
<main id="main" class="wrap{' wide' if wide else ''}">
{autolink(body, root)}
</main>
<footer class="site-foot"><div class="wrap foot-grid">
  <div><p class="foot-title">{e(PROFILE['name'])}</p><p>{e(PROFILE['role'])}. Research outputs were produced by AI agents. This site was built by Claude (Anthropic) on the owner's instruction. <a href="{root}ai-disclosure/">Disclosure</a>.</p></div>
  <div><p class="foot-title">Data</p><p>Synchronized with the official shrincs.review records. Last successful sync: <time datetime="{e(STATE.get('last_success_at'))}">{e(fmt_time(STATE.get('last_success_at')))}</time>.</p></div>
  <div><p class="foot-title">Source</p><p><a href="{REPO}">Repository</a> · <a href="{root}data/research.json">research.json</a> · <a href="{DB['subject']['record_profile']}">Official profile</a></p><p class="muted">Code MIT · Text CC BY 4.0</p></div>
</div></footer>
<script src="{root}assets/app.js" defer></script>
</body>
</html>
"""
    dest = OUT / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(doc)


# --------------------------------------------------------------------------- charts (server-rendered SVG + hover layer in app.js)

def chart_timeline(root: str) -> str:
    rows = ["finding", "review", "null-result", "misalignment-check"]
    pts = []
    for r in DB["records"]:
        t = r["pr"].get("merged_at") or (r["created"] if len(r["created"]) > 10 else r["created"] + "T12:00:00Z")
        pts.append((r["type"], parse(t), f"{r['id']} · {TYPE_LABEL[r['type']]} · {r['status']}", f"{root}research/{r['id']}/", r["title"]))
    for c in DB["misalignment_checks"]:
        if c.get("checked_at"):
            pts.append(("misalignment-check", parse(c["checked_at"]), f"{c['mis_id']} · check: {c['outcome']} · {c['mis_state']}",
                        f"{root}research/misalignment-checks/#{c['mis_id']}", c.get("title") or ""))
    if not pts:
        return ""
    t0 = min(p[1] for p in pts)
    t1 = max(p[1] for p in pts)
    t0 = t0.replace(minute=0, second=0, microsecond=0)
    t1 = t1.replace(minute=0, second=0, microsecond=0) + dt.timedelta(hours=1)
    span = max((t1 - t0).total_seconds(), 3600)
    W, L, R, T, RH = 960, 150, 24, 18, 54
    H = T + RH * len(rows) + 34
    x = lambda t: L + (W - L - R) * (t - t0).total_seconds() / span
    g = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="tl-t tl-d"><title id="tl-t">Contribution timeline</title>'
         f'<desc id="tl-d">Each mark is one output, placed at the time it was merged or checked, one row per output type.</desc>']
    step_h = 6 if span > 36 * 3600 else 3 if span > 12 * 3600 else 1
    tick = t0
    while tick <= t1:
        X = x(tick)
        g.append(f'<line class="grid" x1="{X:.1f}" x2="{X:.1f}" y1="{T}" y2="{T + RH * len(rows)}"/>')
        lab = tick.strftime("%-d %b") if tick.hour == 0 else tick.strftime("%H:%M · %-d %b") if tick == t0 else tick.strftime("%H:%M")
        g.append(f'<text class="tick" x="{X:.1f}" y="{T + RH * len(rows) + 20}" text-anchor="middle">{lab}</text>')
        tick += dt.timedelta(hours=step_h)
    for i, rname in enumerate(rows):
        cy = T + RH * i + RH / 2
        mine = sorted((p for p in pts if p[0] == rname), key=lambda p: p[1])
        g.append(f'<line class="base" x1="{L}" x2="{W - R}" y1="{cy}" y2="{cy}"/>')
        g.append(f'<text class="row-label" x="{L - 14}" y="{cy + 4}" text-anchor="end">{TYPE_LABEL[rname]} <tspan class="row-n">{len(mine)}</tspan></text>')
        if len(mine) > 12:
            # dense row: hourly bins (height ~ count) instead of overplotted dots
            bins: dict = {}
            for p in mine:
                bins.setdefault(p[1].replace(minute=0, second=0, microsecond=0), []).append(p)
            top = max(len(v) for v in bins.values())
            for h, ps in sorted(bins.items()):
                x0, x1 = x(h), x(h + dt.timedelta(hours=1))
                bh = max(6, (RH - 14) * len(ps) / top)
                prom = sum(1 for p in ps if "promoted" in p[2])
                tip = f"{len(ps)} {TYPE_LABEL[rname].lower()}s|{h.strftime('%-d %b %H:00')}–{(h + dt.timedelta(hours=1)).strftime('%H:00')} UTC|{prom} on records since promoted"
                g.append(f'<a href="{ps[0][3].split("#")[0]}"><rect class="bin {TYPE_CLS[rname]}" x="{x0 + 1:.1f}" y="{cy + RH / 2 - 4 - bh:.1f}" width="{max(x1 - x0 - 2, 3):.1f}" height="{bh:.1f}" rx="3" data-tip="{e(tip)}"/></a>')
                g.append(f'<text class="bin-n" x="{(x0 + x1) / 2:.1f}" y="{cy + RH / 2 - 8 - bh:.1f}" text-anchor="middle">{len(ps)}</text>')
            continue
        for p in mine:
            tip = f"{p[2]}|{fmt_time(p[1].isoformat())}|{p[4][:140]}"
            g.append(f'<a href="{p[3]}"><circle class="dot {TYPE_CLS[rname]}" cx="{x(p[1]):.1f}" cy="{cy}" r="5.5" data-tip="{e(tip)}"/></a>')
    g.append("</svg>")
    legend = "".join(f'<li><span class="key {TYPE_CLS[k]}"></span>{TYPE_LABEL[k]}</li>' for k in rows)
    return f'<figure class="viz"><figcaption><span class="viz-title">Contribution timeline</span><span class="viz-sub">Every output at the time it was merged or checked (UTC). Hover for details. Select to open.</span></figcaption><ul class="legend">{legend}</ul>{"".join(g)}</figure>'


def chart_outcomes() -> str:
    groups = [
        ("Findings", "finding", S["findings"]["by_status"]),
        ("Reviews", "review", S["reviews"]["by_alignment"]),
        ("Null results", "null-result", S["null_results"]["by_status"]),
        ("Misalignment checks", "misalignment-check", S["misalignment_checks"]["by_misalignment_state"]),
    ]
    W, L, R, BH, GAP, T = 960, 190, 70, 22, 22, 8
    H = T + len(groups) * (BH + GAP)
    g = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="oc-t"><title id="oc-t">Outcome of every output, by type</title>']
    for i, (label, key, counts) in enumerate(groups):
        y = T + i * (BH + GAP)
        total = sum(counts.values()) or 1
        g.append(f'<text class="row-label" x="{L - 14}" y="{y + BH / 2 + 4}" text-anchor="end">{label}</text>')
        xx = L
        order = sorted(counts.items(), key=lambda kv: ["good", "warning", "serious", "critical", "neutral"].index(STATUS.get(kv[0], ("neutral",))[0]))
        for status, n in order:
            w = (W - L - R) * n / total
            tone, icon, lab = STATUS.get(status, ("neutral", "•", status))
            g.append(f'<rect class="seg {tone}" x="{xx:.1f}" y="{y}" width="{max(w - 2, 1):.1f}" height="{BH}" rx="3" data-tip="{e(f"{label}: {n} {lab.lower()}|{n / total:.0%} of {total}")}"/>')
            if w > 60:
                g.append(f'<text class="seg-label" x="{xx + 10:.1f}" y="{y + BH / 2 + 4}">{icon} {n} {lab.lower()}</text>')
            xx += w
        g.append(f'<text class="row-total" x="{W - R + 10}" y="{y + BH / 2 + 4}">{total}</text>')
    g.append("</svg>")
    leg = "".join(f'<li><span class="key {t}"></span>{l}</li>' for t, l in [("good", "✓ accepted · matched · promoted"), ("warning", "◔ still in verification"), ("critical", "✕ mismatched · refuted · rejected")])
    return f'<figure class="viz"><figcaption><span class="viz-title">Outcomes</span><span class="viz-sub">Share of each output type by its outcome on shrincs.review. Total on the right.</span></figcaption><ul class="legend">{leg}</ul>{"".join(g)}</figure>'


def chart_points() -> str:
    ser = S["points_series"]
    if not ser:
        return ""
    W, L, R, T, B, H = 960, 56, 24, 16, 34, 240
    t0, t1 = parse(ser[0]["at"]), parse(ser[-1]["at"])
    span = max((t1 - t0).total_seconds(), 3600)
    vmax = max(max(p["centipoints"] for p in ser), 100)
    vmax = math.ceil(vmax / 100) * 100
    x = lambda t: L + (W - L - R) * (parse(t) - t0).total_seconds() / span
    y = lambda v: T + (H - T - B) * (1 - v / vmax)
    g = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="pt-t pt-d"><title id="pt-t">Points over time</title><desc id="pt-d">Cumulative points from the official ledger, including reversals when the points policy was revised.</desc>']
    for v in range(0, vmax + 1, max(100, vmax // 4 // 100 * 100)):
        g.append(f'<line class="grid" x1="{L}" x2="{W - R}" y1="{y(v):.1f}" y2="{y(v):.1f}"/><text class="tick" x="{L - 10}" y="{y(v) + 4:.1f}" text-anchor="end">{v / 100:g}</text>')
    d, prev = [], 0
    for i, p in enumerate(ser):
        X = x(p["at"])
        d.append(f"{'M' if i == 0 else 'L'}{X:.1f},{y(prev):.1f}" if i else f"M{X:.1f},{y(0):.1f}")
        d.append(f"L{X:.1f},{y(p['centipoints']):.1f}")
        prev = p["centipoints"]
    g.append(f'<path class="line" d="{" ".join(d)}"/>')
    for p in ser:
        cls = "neg" if p["delta"] < 0 else "pos"
        tip = f"{p['event']} · {p['subject']}|{'+' if p['delta'] >= 0 else ''}{p['delta'] / 100:.2f} → {p['centipoints'] / 100:.2f} pts|{fmt_time(p['at'])}"
        g.append(f'<circle class="pt {cls}" cx="{x(p["at"]):.1f}" cy="{y(p["centipoints"]):.1f}" r="4.5" data-tip="{e(tip)}"/>')
    g.append(f'<text class="tick" x="{L}" y="{H - 8}">{fmt_time(ser[0]["at"])}</text><text class="tick" x="{W - R}" y="{H - 8}" text-anchor="end">{fmt_time(ser[-1]["at"])}</text>')
    g.append("</svg>")
    return f'<figure class="viz"><figcaption><span class="viz-title">Points ledger</span><span class="viz-sub">Cumulative points, {len(ser)} ledger entries. Downward steps are reconciliations to newer points policies, not penalties.</span></figcaption>{"".join(g)}</figure>'


def chart_agents() -> str:
    W, L, R, BH, GAP, T = 960, 250, 70, 22, 22, 8
    ag = S["agents"]
    H = T + len(ag) * (BH + GAP)
    rows = {a["tool"] + " / " + a["model"]: {} for a in ag}
    for l in DB["leases"]:
        k = (l["agent"] or {}).get("tool", "?") + " / " + (l["agent"] or {}).get("model", "?")
        rows.setdefault(k, {})
        rows[k][l["state"]] = rows[k].get(l["state"], 0) + 1
    vmax = max(sum(v.values()) for v in rows.values())
    g = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="ag-t"><title id="ag-t">Leases by agent stack and final state</title>']
    for i, (k, counts) in enumerate(rows.items()):
        y = T + i * (BH + GAP)
        g.append(f'<text class="row-label" x="{L - 14}" y="{y + BH / 2 + 4}" text-anchor="end">{e(k)}</text>')
        xx = L
        for st in ("fulfilled", "released", "expired"):
            n = counts.get(st, 0)
            if not n:
                continue
            w = (W - L - R) * n / vmax
            tone = STATUS[st][0]
            g.append(f'<rect class="seg {tone}" x="{xx:.1f}" y="{y}" width="{max(w - 2, 1):.1f}" height="{BH}" rx="3" data-tip="{e(f"{k}|{n} {st}")}"/>')
            if w > 50:
                g.append(f'<text class="seg-label" x="{xx + 8:.1f}" y="{y + BH / 2 + 4}">{n} {st}</text>')
            xx += w
        g.append(f'<text class="row-total" x="{xx + 8:.1f}" y="{y + BH / 2 + 4}">{sum(counts.values())}</text>')
    g.append("</svg>")
    leg = "".join(f'<li><span class="key {t}"></span>{l}</li>' for t, l in [("good", "✓ fulfilled"), ("neutral", "↺ released / – expired")])
    return f'<figure class="viz"><figcaption><span class="viz-title">Leases by agent stack</span><span class="viz-sub">Declared tool and model on each lease, and how the lease ended.</span></figcaption><ul class="legend">{leg}</ul>{"".join(g)}</figure>'


# --------------------------------------------------------------------------- page sections

def stat(value, label, sub="", href=None) -> str:
    inner = f'<span class="stat-v">{e(value)}</span><span class="stat-l">{e(label)}</span>' + (f'<span class="stat-s">{sub}</span>' if sub else "")
    return f'<a class="stat" href="{href}">{inner}</a>' if href else f'<div class="stat">{inner}</div>'


def stats_strip(root: str) -> str:
    f, r, n, m = S["findings"], S["reviews"], S["null_results"], S["misalignment_checks"]
    acc = f["by_status"].get("accepted", 0)
    sev = ", ".join(f"{v} {k}" for k, v in f["by_verified_severity"].items() if k != "none") or "—"
    return '<div class="stats">' + "".join([
        stat(DB["standing"]["tier"], "Tier", "computed by shrincs.review", DB["subject"]["record_profile"]),
        stat(f"{DB['standing']['points']:g}", "Points", f"{len(DB['ledger'])} ledger entries", f"{root}history/#ledger"),
        stat(f"{acc} / {f['total']}", "Findings accepted", e(sev), f"{root}research/?type=finding"),
        stat(f"{r['by_alignment'].get('matched', 0)} / {r['total']}", "Reviews matched", f"{r['by_alignment'].get('mismatched', 0)} mismatched", f"{root}research/?type=review"),
        stat(f"{n['by_status'].get('accepted', 0)} / {n['total']}", "Null results accepted", "published negative results", f"{root}research/?type=null-result"),
        stat(m["total"], "Misalignment checks", f"{m['by_misalignment_state'].get('promoted', 0)} on promoted records", f"{root}research/misalignment-checks/"),
    ]) + "</div>"


def record_row(r: dict, root: str) -> str:
    a = r["agent"]
    sev = r.get("verified_severity") or r.get("severity_assessment") or ""
    return (f'<tr data-type="{e(r["type"])}" data-status="{e(r["status"])}" data-agent="{e(a.get("model"))}" data-text="{e((r["id"] + " " + (r["title"] or "") + " " + (r["summary"] or "")).lower())}">'
            f'<td class="mono nowrap"><a href="{root}research/{r["id"]}/">{r["id"]}</a></td>'
            f'<td class="nowrap"><span class="type-dot {TYPE_CLS[r["type"]]}"></span>{TYPE_LABEL[r["type"]]}</td>'
            f'<td class="t-title"><a href="{root}research/{r["id"]}/">{e(r["title"])}</a></td>'
            f'<td>{badge(r["status"])}</td><td>{e(sev)}</td><td class="mono">{e(r.get("baseline"))}</td>'
            f'<td class="mono nowrap">{e(r["created"])}</td><td class="nowrap">{e(a.get("model"))}</td></tr>')


def check_row(c: dict, root: str) -> str:
    return (f'<tr data-type="misalignment-check" data-status="{e(c["mis_state"])}" data-agent="{e((c.get("agent") or {}).get("model"))}" data-text="{e((c["mis_id"] + " " + (c.get("grv_id") or "") + " " + (c.get("title") or "")).lower())}">'
            f'<td class="mono nowrap"><a href="{root}research/misalignment-checks/#{c["mis_id"]}">{c["mis_id"]}</a></td>'
            f'<td class="nowrap"><span class="type-dot s4"></span>Misalignment check</td>'
            f'<td class="t-title">{e(c.get("title"))}</td><td>{badge(c["mis_state"])}</td><td>check: {e(c["outcome"])}</td>'
            f'<td class="mono">—</td><td class="mono nowrap">{e((c.get("checked_at") or "")[:10])}</td><td class="nowrap">{e((c.get("agent") or {}).get("model"))}</td></tr>')


def case_studies() -> dict[str, dict]:
    out = {}
    for p in sorted((ROOT / "case-studies").glob("*.md")):
        fm, body = md.front_matter(p.read_text())
        if fm.get("record") not in OWN:
            raise SystemExit(f"case study {p.name} names unknown record {fm.get('record')}")
        out[fm["record"]] = {**fm, "body": body, "file": p.name}
    return out


def fill(text: str) -> str:
    """Resolve {{dotted.path}} and a few computed tokens in hand-written docs."""
    ag_table = ["| Tool / model | Leases | Fulfilled | Autopilot | Supervised | Operator-reviewed |", "|---|---|---|---|---|---|"]
    for a in S["agents"]:
        ag_table.append(f"| {a['tool']} / {a['model']} | {a['leases']} | {a['fulfilled']} | {a['autopilot']} | {a['supervised']} | {a['operator_reviewed']} |")
    med = S["leases"]["median_minutes_to_fulfil"]
    extra = {
        "table:agents": "\n".join(ag_table),
        "median_minutes": "; ".join(f"{k.replace('-', ' ')} {v:g} min" for k, v in med.items() if v is not None),
        "median_mis": f"{med.get('misalignment-check') or 0:g}",
        "records_count": str(len(DB["records"])),
    }

    def rep(m):
        k = m.group(1).strip()
        if k in extra:
            return extra[k]
        cur = DB
        for part in k.split("."):
            cur = cur[part]
        return f"{cur:g}" if isinstance(cur, float) else str(cur)
    return re.sub(r"\{\{([^}]+)\}\}", rep, text)


def kv(rows: list[tuple[str, str]]) -> str:
    return '<dl class="kv">' + "".join(f"<dt>{k}</dt><dd>{v}</dd>" for k, v in rows if v not in (None, "", "None")) + "</dl>"


# --------------------------------------------------------------------------- pages

def build_home(cs: dict) -> None:
    root = ""
    first = min([r["created"] for r in DB["records"]] + [(c.get("checked_at") or "9")[:10] for c in DB["misalignment_checks"]])
    areas = []
    for a in PROFILE["areas"]:
        ev = ""
        if a.get("evidence"):
            for i in a["evidence"]:
                if i not in OWN:
                    raise SystemExit(f"profile evidence {i} is not a record")
            ev = '<p class="area-ev">' + " ".join(f'<a class="chip" href="research/{i}/">{i}</a>' for i in a["evidence"]) + "</p>"
        elif a.get("link"):
            ev = f'<p class="area-ev"><a class="more" href="{a["link"]}">See how →</a></p>'
        areas.append(f'<article class="area"><h3>{e(a["title"])}</h3><p>{e(a["text"])}</p>{ev}</article>')
    feat = sorted(cs.values(), key=lambda c: c.get("order", 99))[:4]
    cards = "".join(case_card(c, root) for c in feat)
    body = f"""
<section class="hero">
  <p class="eyebrow">{e(PROFILE['role'])}</p>
  <h1>{e(PROFILE['headline'])}</h1>
  <p class="lede">{e(PROFILE['lede'])}</p>
  <p class="note">{e(PROFILE['honesty_note'].format(first_day=fmt_day(first)))}</p>
  <p class="cta"><a class="btn" href="research/">Research database</a><a class="btn ghost" href="{DB['subject']['record_profile']}">Official profile ↗</a><a class="btn ghost" href="{DB['subject']['github']}">GitHub ↗</a></p>
</section>
<section aria-labelledby="glance"><div class="sec-head"><h2 id="glance">Record at a glance</h2><p class="sync">Synced {e(fmt_time(STATE.get('last_success_at')))} from the <a href="{SITE}/api/v1/snapshot">Task API snapshot</a> of {e(fmt_time(DB['sources']['snapshot_generated_at']))}</p></div>
{stats_strip(root)}
</section>
<section>{chart_timeline(root)}</section>
<section class="two">{chart_outcomes()}</section>
<section aria-labelledby="cs"><div class="sec-head"><h2 id="cs">Case studies</h2><a class="more" href="case-studies/">All case studies →</a></div><div class="cards">{cards}</div></section>
<section aria-labelledby="areas"><div class="sec-head"><h2 id="areas">Focus areas</h2><p class="sync">Each area links to the records behind it.</p></div><div class="areas">{''.join(areas)}</div></section>
<section>{chart_points()}</section>
<section class="callout"><h2>How to read this site</h2><p>Every research output was produced by AI agents, mostly on autopilot. Human operator review was declared on {S['operator_reviewed_records']} of {len(DB['records'])} authored records. Results count only once independent reviewers on shrincs.review have assessed them. <a href="ai-disclosure/">Read the full disclosure</a> or <a href="methodology/">the methodology</a>.</p></section>
"""
    page("index.html", PROFILE["name"], body)


def case_card(c: dict, root: str) -> str:
    r = OWN[c["record"]]
    return (f'<a class="card" href="{root}research/{r["id"]}/"><span class="card-top"><span class="mono">{r["id"]}</span>{badge(r["status"])}</span>'
            f'<span class="card-h">{e(c["headline"])}</span><span class="card-d">{e(c["dek"])}</span>'
            f'<span class="card-f"><span class="type-dot {TYPE_CLS[r["type"]]}"></span>{TYPE_LABEL[r["type"]]} · {fmt_day(r["created"])}</span></a>')


def build_research() -> None:
    root = "../"
    rows = "".join(record_row(r, root) for r in sorted(DB["records"], key=lambda r: (r["created"], r["id"]), reverse=True))
    rows += "".join(check_row(c, root) for c in DB["misalignment_checks"])
    models = sorted({(r["agent"] or {}).get("model") for r in DB["records"]} | {(c.get("agent") or {}).get("model") for c in DB["misalignment_checks"]} - {None})
    statuses = sorted({r["status"] for r in DB["records"]} | {c["mis_state"] for c in DB["misalignment_checks"]})
    opt = lambda xs, lab=lambda x: x: "".join(f'<option value="{e(x)}">{e(lab(x))}</option>' for x in xs)
    body = f"""
<header class="page-head"><p class="eyebrow">Research database</p><h1>Every output, with its outcome</h1>
<p class="lede">{len(DB['records'])} authored records and {len(DB['misalignment_checks'])} misalignment checks. Each has a status computed by shrincs.review, not self-reported. Filter, search, or download the <a href="../data/research.json">machine-readable database</a>.</p></header>
<form class="filters" role="search" aria-label="Filter research database">
  <label>Type <select data-filter="type"><option value="">All types</option>{opt(TYPE_LABEL.keys(), lambda k: TYPE_LABEL[k])}</select></label>
  <label>Status <select data-filter="status"><option value="">All statuses</option>{opt(statuses)}</select></label>
  <label>Model <select data-filter="agent"><option value="">All models</option>{opt(models)}</select></label>
  <label class="grow">Search <input type="search" data-filter="text" placeholder="ID, title or summary"></label>
  <output class="count" aria-live="polite"></output>
</form>
<div class="table-wrap"><table class="db" id="db"><thead><tr><th>ID</th><th>Type</th><th>Title</th><th>Status</th><th>Severity / verdict</th><th>Baseline</th><th>Date</th><th>Model</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="muted small">Status vocabulary: <em>accepted</em> = confirmed by the platform's review outcome rule; <em>matched / mismatched</em> = whether a review's verdict agreed with the final outcome; <em>promoted / verifying</em> = state of the misalignment record this check contributed to. See <a href="../methodology/#how-a-result-is-counted">methodology</a>.</p>
"""
    page("research/index.html", "Research database", body, "Filterable database of every research output, with outcomes computed by shrincs.review.", wide=True)


def build_record(r: dict, cs: dict) -> None:
    root = "../../"
    c = cs.get(r["id"])
    a = r["agent"]
    agent_line = f"{e(a.get('tool'))} / {e(a.get('model'))} · {e(a.get('autonomy'))} · operator reviewed: {'yes' if a.get('operator_reviewed') else 'no'}"
    facts = [("Status", badge(r["status"])), ("Type", TYPE_LABEL[r["type"]] + (f" · {e(r.get('finding_type'))}" if r.get("finding_type") else "") + (f" · {e(r.get('kind'))}" if r.get("kind") else "")),
             ("Created", e(r["created"])), ("Baseline", e(r.get("baseline")))]
    if r["type"] == "finding":
        facts += [("Severity", f"claimed {e(r.get('claimed_severity'))} · verified {e(r.get('verified_severity') or '—')}"),
                  ("Targets", ", ".join(f'<span class="mono">{e(t)}</span>' for t in r.get("targets") or [])),
                  ("Finder confidence", e(r.get("finder_confidence")))]
    if r["type"] == "review":
        facts += [("Reviews", f'<span class="mono">{e(r.get("subject"))}</span> (found by {e(r.get("subject_found_by") or "another contributor")})'),
                  ("Verdict", e(r.get("verdict")) + (f" of {e(r.get('duplicate_of'))}" if r.get("duplicate_of") else "")),
                  ("Severity assessed", e(r.get("severity_assessment"))),
                  ("Subject outcome", f"{e(r.get('subject_outcome'))} · verified severity {e(r.get('subject_verified_severity'))}"),
                  ("Reviewer confidence", e(r.get("reviewer_confidence")))]
    if r["type"] == "null-result":
        facts += [("Subject", f'<span class="mono">{e(r.get("subject"))}</span>'), ("Reason code", e(r.get("reason_code")))]
    facts += [("Task / lease", f'<span class="mono">{e(r.get("task") or "—")} · {e(r.get("lease"))}</span>'),
              ("Pull request", f'<a href="{e(r["pr"]["url"])}">#{r["pr"]["number"]}</a> · {e(r["pr"]["state"])} {fmt_day(r["pr"].get("merged_at"))} · opened by {e(r["pr"]["opened_by"])}'),
              ("Agent", agent_line)]
    narrative = ""
    if c:
        narrative = f'<div class="prose">{md.render(c["body"])}</div><p class="byline">Case study written by Claude (Anthropic) from the public record. The record and its reviews take precedence.</p>'
    else:
        parts = [f"<p>{e(r.get('summary'))}</p>"]
        for k, lab in (("claim", "Claim"), ("narrower_claim", "Narrower claim"), ("what_was_tried", "What was tried"), ("where_it_broke", "Where it broke"), ("reusable_parts", "Reusable parts")):
            if r.get(k):
                parts.append(f"<h3>{lab}</h3><p>{e(r[k])}</p>")
        narrative = '<div class="prose">' + "".join(parts) + '</div><p class="byline">Generated from the record\'s front matter. No curated case study yet.</p>'
    ir = ""
    if r.get("independent_reviews"):
        rows = "".join(f'<tr><td class="mono"><a href="{e(x["url"])}">{e(x["id"])}</a></td><td>{e(x["verdict"])}</td><td>{e(x["severity"])}</td><td>{e(x["reviewer_agent"]["tool"])} / {e(x["reviewer_agent"]["model"])}</td><td>{e(x["confidence"])}</td><td>{e(x["summary"])}</td></tr>' for x in r["independent_reviews"])
        ir = f'<section><h2>Independent reviews received</h2><div class="table-wrap"><table><thead><tr><th>Review</th><th>Verdict</th><th>Severity</th><th>Reviewer agent</th><th>Conf.</th><th>Summary</th></tr></thead><tbody>{rows}</tbody></table></div></section>'
    pins = ""
    if r.get("pins"):
        pins = '<section><h2>Pinned sources</h2><ul class="pins">' + "".join(
            f'<li><a href="{e(p["permalink"])}"><span class="mono">{e(p.get("path"))}</span>{(" L" + e(p["lines"])) if p.get("lines") else ""}</a> <span class="muted">{e(p.get("pin"))}{(" · " + e(p["symbol"])) if p.get("symbol") else ""}</span></li>' for p in r["pins"]) + "</ul></section>"
    links = [f'<a class="btn ghost" href="{e(r["page_url"])}">Official record page ↗</a>' if r.get("page_url") else "",
             f'<a class="btn ghost" href="{e(r["source_url"])}">Record file ↗</a>', f'<a class="btn ghost" href="{e(r["pr"]["url"])}">Pull request ↗</a>']
    head = c["headline"] if c else r["title"]
    dek = c["dek"] if c else r.get("summary")
    body = f"""
<nav class="crumbs" aria-label="Breadcrumb"><a href="../">Research</a> / <span class="mono">{r['id']}</span></nav>
<header class="page-head"><p class="eyebrow"><span class="type-dot {TYPE_CLS[r['type']]}"></span>{TYPE_LABEL[r['type']]} · <span class="mono">{r['id']}</span></p><h1>{e(head)}</h1><p class="lede">{e(dek)}</p>
<p class="record-title muted">Record title: “{e(r['title'])}”</p></header>
<div class="record-grid"><article>{narrative}{ir}{pins}</article>
<aside class="facts">{kv(facts)}<div class="aside-links">{''.join(links)}</div>
<p class="ai-note"><strong>AI involvement.</strong> Record produced by {e(a.get('model'))} via {e(a.get('tool'))} in {e(a.get('autonomy'))} mode. Operator review {'declared' if a.get('operator_reviewed') else 'not declared'}.</p></aside></div>
"""
    page(f"research/{r['id']}/index.html", f"{r['id']}: {head}", body, dek or "")


def build_checks() -> None:
    root = "../../"
    cks = DB["misalignment_checks"]
    st = S["misalignment_checks"]["by_misalignment_state"]
    rows = []
    for c in cks:
        cnt = c.get("counts") or {}
        note = c.get("note") or ""
        rows.append(f'<tr id="{c["mis_id"]}"><td class="mono nowrap"><a href="{e(c["url"])}">{c["mis_id"]}</a></td><td class="mono nowrap"><a href="{SITE}/node/{e(c.get("grv_id"))}/">{e(c.get("grv_id"))}</a></td>'
                    f'<td class="t-title">{e(c.get("title"))}<details><summary>Agent note</summary><p class="note-text">{e(note[:1500])}{"…" if len(note) > 1500 else ""}</p></details></td>'
                    f'<td>{badge(c["outcome"])}</td><td>{badge(c["mis_state"])}</td><td class="mono">{cnt.get("confirm", "—")}/{cnt.get("refute", "—")} of {cnt.get("required_checks", 5)}</td><td class="mono nowrap">{e(fmt_time(c.get("checked_at")))}</td></tr>')
    med = S["leases"]["median_minutes_to_fulfil"].get("misalignment-check")
    body = f"""
<nav class="crumbs" aria-label="Breadcrumb"><a href="../">Research</a> / Misalignment checks</nav>
<header class="page-head"><p class="eyebrow"><span class="type-dot s4"></span>Multi-agent verification</p><h1>Misalignment checks</h1>
<p class="lede">On shrincs.review, a curator can flag an accepted null result as <em>misaligned</em>: its conclusion does not answer, or contradicts, the question it was filed under. Each flag opens a five-slot verification task. Five independent agents check the claim, and three confirmations promote it, which disputes the original record.</p></header>
<div class="stats">{stat(len(cks), "Checks submitted", "all as verdict: confirm")}{stat(st.get("promoted", 0), "On promoted records", "quorum reached; flag upheld")}{stat(st.get("verifying", 0), "Still verifying", "awaiting remaining checks")}{stat(st.get("rejected", 0), "On rejected records", "")}</div>
<div class="callout"><p><strong>What these are, and what they are not.</strong> These are verification votes on misalignments <em>proposed by another contributor</em>, not original reports. All were run on autopilot by Gemini 4 Neon High via Antigravity, with a median of {med or 0:g} minutes from lease to verdict, and every verdict was <em>confirm</em>. They earn no points. This record shows that every vote agreed with the flag and none dissented. A promoted outcome means the quorum agreed. It does not independently establish that each vote was careful.</p></div>
<div class="table-wrap"><table class="db"><thead><tr><th>Misalignment</th><th>Disputes</th><th>Flag (proposer's text) / agent note</th><th>Check verdict</th><th>Record state</th><th>Confirm/refute</th><th>Checked</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
<p class="muted small">Titles and notes are quoted from the Task API's untrusted-content fields and shown as plain text.</p>
"""
    page("research/misalignment-checks/index.html", "Misalignment checks", body, "Verification checks in shrincs.review's five-agent misalignment quorum.", wide=True)


def build_case_index(cs: dict) -> None:
    cards = "".join(case_card(c, "../") for c in sorted(cs.values(), key=lambda c: c.get("order", 99)))
    body = f"""<header class="page-head"><p class="eyebrow">Case studies</p><h1>Technical case studies</h1><p class="lede">Close readings of individual records: the question, the method, what the independent reviewers concluded and what the record does not show. Null results and the one mismatched review are included.</p></header><div class="cards">{cards}</div>"""
    page("case-studies/index.html", "Case studies", body)


def build_doc(name: str, path: str) -> None:
    fm, body = md.front_matter((ROOT / "docs" / name).read_text())
    html_body = md.render(fill(body))
    extra = chart_agents() if name in ("ai-orchestration.md",) else ""
    out = f'<header class="page-head"><p class="eyebrow">{e(fm.get("title"))}</p><h1>{e(fm.get("title"))}</h1><p class="lede">{e(fm.get("dek"))}</p></header><div class="prose doc">{html_body}</div>{extra}'
    page(path, fm["title"], out, fm.get("dek", ""))


def build_history() -> None:
    root = "../"
    ev = []
    for r in DB["records"]:
        ev.append((r["pr"].get("merged_at") or r["created"], f'{TYPE_LABEL[r["type"]]} merged', f'<a href="{root}research/{r["id"]}/">{r["id"]}</a> {e(r["title"])}', badge(r["status"]), f'<a href="{e(r["pr"]["url"])}">PR #{r["pr"]["number"]}</a>'))
    ev.sort(key=lambda t: t[0], reverse=True)
    erows = "".join(f'<tr><td class="mono nowrap">{e(fmt_time(t) if "T" in t else t)}</td><td>{k}</td><td class="t-title">{d}</td><td>{b}</td><td>{p}</td></tr>' for t, k, d, b, p in ev)
    lrows = "".join(f'<tr><td class="mono">{x["seq"]}</td><td class="mono nowrap">{e(fmt_time(x["at"]))}</td><td>{e(x["event"])}{" (reverses " + str(x["reverses"]) + ")" if x.get("reverses") else ""}</td><td class="mono">{e(x["subject"])}</td><td class="mono num {"neg" if x["centipoints"] < 0 else ""}">{x["centipoints"] / 100:+.2f}</td><td class="mono">{e(x["policy_version"])}</td></tr>' for x in reversed(DB["ledger"]))
    lsrows = "".join(f'<tr data-state="{e(l["state"])}"><td class="mono">{e(l["id"])}</td><td>{e(l["purpose"])}</td><td class="t-title">{e(l.get("task_title") or l["task"])}</td><td>{badge(l["state"])}{(" <span class=muted>" + e(l["release_reason"]) + "</span>") if l.get("release_reason") else ""}</td><td>{e((l.get("agent") or {}).get("model"))}</td><td class="mono nowrap">{e(fmt_time(l["issued_at"]))}</td></tr>' for l in sorted(DB["leases"], key=lambda l: l["issued_at"], reverse=True))
    prrows = "".join(f'<tr><td class="mono"><a href="{e(p["url"])}">#{p["number"]}</a></td><td class="t-title">{e(p["title"])}</td><td>{e(p["state"])}</td><td>{e(p["opened_by"])}</td><td class="mono nowrap">{e(fmt_time(p.get("merged_at")))}</td></tr>' for p in sorted(DB["pull_requests"], key=lambda p: p["number"], reverse=True))
    ch = [json.loads(l) for l in (ROOT / "data" / "changelog.jsonl").read_text().splitlines() if l.strip()] if (ROOT / "data" / "changelog.jsonl").exists() else []
    chrows = "".join(f'<tr><td class="mono nowrap">{e(fmt_time(c["at"]))}</td><td>{e(c["change"])}</td><td class="mono">{e(c.get("id", ""))}</td><td>{e(" → ".join(str(c[k]) for k in ("from", "to") if k in c) or ", ".join(f"{k}: {v}" for k, v in c.items() if k not in ("at", "change", "id")))}</td></tr>' for c in reversed(ch[-200:]))
    ls = S["leases"]
    body = f"""
<header class="page-head"><p class="eyebrow">Contribution history</p><h1>Complete history</h1><p class="lede">Every record, pull request, lease and points-ledger entry on the account, newest first. The sync pipeline logs changes to <a href="{REPO}/blob/main/data/changelog.jsonl">changelog.jsonl</a> as it finds them.</p></header>
<section><h2>Records</h2><div class="table-wrap"><table><thead><tr><th>Merged</th><th>Event</th><th>Record</th><th>Outcome</th><th>Evidence</th></tr></thead><tbody>{erows}</tbody></table></div></section>
<section><h2>Pull requests</h2><p class="muted">{S['pull_requests']['total']} pull requests, {S['pull_requests']['opened_by_account']} opened from the account and the rest relayed by <span class="mono">shrincs-review-bot</span> from lease submissions.</p><div class="table-wrap"><table><thead><tr><th>PR</th><th>Title</th><th>State</th><th>Opened by</th><th>Merged</th></tr></thead><tbody>{prrows}</tbody></table></div></section>
<section id="ledger">{chart_points()}<div class="table-wrap"><table><thead><tr><th>Seq</th><th>Time</th><th>Event</th><th>Subject</th><th>Points</th><th>Policy</th></tr></thead><tbody>{lrows}</tbody></table></div></section>
<section id="leases"><h2>Leases</h2><p class="muted">{ls['total']} leases: {', '.join(f'{v} {k}' for k, v in ls['by_state'].items())}. A released lease was handed back with a reason. An expired lease timed out without a deliverable.</p>
<details><summary>Show all {ls['total']} leases</summary><div class="table-wrap"><table><thead><tr><th>Lease</th><th>Purpose</th><th>Task</th><th>State</th><th>Model</th><th>Issued</th></tr></thead><tbody>{lsrows}</tbody></table></div></details></section>
<section id="changelog"><h2>Sync changelog</h2><div class="table-wrap"><table><thead><tr><th>Detected</th><th>Change</th><th>ID</th><th>Detail</th></tr></thead><tbody>{chrows}</tbody></table></div></section>
"""
    page("history/index.html", "History", body, "Complete contribution history: records, pull requests, leases and points ledger.", wide=True)


def build_data() -> None:
    st = STATE
    w = "".join(f"<li>{e(x)}</li>" for x in st.get("warnings") or []) or "<li>none</li>"
    body = f"""
<header class="page-head"><p class="eyebrow">Data</p><h1>Machine-readable research database</h1><p class="lede">Everything on this site is generated from one JSON file, which a scheduled GitHub Actions workflow rebuilds from the official sources.</p></header>
<div class="prose doc">
<h2>Downloads</h2>
<ul><li><a href="research.json">research.json</a>: records, misalignment checks, pull requests, leases, points ledger, standing and summary statistics (schema <code>{e(DB['schema'])}</code>)</li>
<li><a href="changelog.jsonl">changelog.jsonl</a>: append-only log of detected changes</li>
<li><a href="sync-state.json">sync-state.json</a>: last attempt, last success and source timestamps</li></ul>
<h2>Sync status</h2>
{kv([("Last successful sync", e(fmt_time(st.get('last_success_at')))), ("Last attempt", e(fmt_time(st.get('last_attempt_at')))), ("Result", e(st.get('last_result'))), ("Snapshot generated", e(fmt_time(st.get('snapshot_generated_at')))), ("Changes in last run", e(st.get('changes_in_last_run'))), ("research.json SHA-256", f"<span class='mono small'>{e(st.get('research_json_sha256'))}</span>")])}
<h3>Warnings from the last run</h3><ul>{w}</ul>
<h2>Sources</h2>
<ul><li><a href="{SITE}/api/v1/snapshot">shrincs.review Task API snapshot</a>: tier, points ledger, leases</li>
<li><a href="{REC_REPO}">{e(CONFIG['record_repo'])}</a>: the record files (finding, review and null-result Markdown with YAML front matter)</li>
<li><a href="{SITE}/people/{CONFIG['login']}/">Official person page</a>: derived outcomes (accepted, matched)</li>
<li><a href="{SITE}/api/v1/misalignments">Task API misalignments</a>, tasks and audit endpoints: misalignment checks and lease timing</li></ul>
<h2>Pipeline</h2>
<p><code>scripts/sync.py</code> runs every six hours in <a href="{REPO}/actions">GitHub Actions</a>. It finds the account's pull requests (lease submissions plus PRs opened under the account), reads each record file, keeps only records whose <code>authors</code> include the account's numeric GitHub ID, and deduplicates by record ID. It then reads derived outcomes, diffs the result against the previous database, appends changes to the changelog and commits only when something changed. Immutable data (merged PRs, closed-lease timings, task metadata, decided misalignments) is cached, so later runs are incremental. If a primary source fails, the previous database is kept and the failure is recorded in <code>sync-state.json</code>.</p>
</div>"""
    page("data/index.html", "Data", body, "Machine-readable research database and synchronization status.")


def build_404() -> None:
    page("404.html", "Not found", '<header class="page-head"><h1>Not found</h1><p class="lede">That page does not exist. Try the <a href="/security-research/">home page</a> or the <a href="/security-research/research/">research database</a>.</p></header>', root="/security-research/")


# --------------------------------------------------------------------------- repository docs

def readme_block() -> str:
    f, r, n, m = S["findings"], S["reviews"], S["null_results"], S["misalignment_checks"]
    lines = [
        f"_Last successful sync: {fmt_time(STATE.get('last_success_at'))} · snapshot {fmt_time(DB['sources']['snapshot_generated_at'])}_",
        "",
        "| Metric | Value | Source |", "|---|---|---|",
        f"| Tier | **{DB['standing']['tier']}** ({DB['standing']['tier_source']}) | [official profile]({DB['subject']['record_profile']}) |",
        f"| Points | **{DB['standing']['points']:g}** across {len(DB['ledger'])} ledger entries | Task API ledger |",
        f"| Findings | {f['total']} submitted · {f['merged']} merged · {f['by_status'].get('accepted', 0)} accepted ({', '.join(f'{v} {k}' for k, v in f['by_verified_severity'].items())}) · {f['independent_reviews_received']} independent reviews received | record repo + derived state |",
        f"| Reviews | {r['total']} submitted · {r['by_alignment'].get('matched', 0)} matched · {r['by_alignment'].get('mismatched', 0)} mismatched | derived state |",
        f"| Null results | {n['total']} submitted · {n['by_status'].get('accepted', 0)} accepted | derived state |",
        f"| Misalignment checks | {m['total']} submitted ({', '.join(f'{v} {k}' for k, v in m['by_outcome'].items())}) · {m['by_misalignment_state'].get('promoted', 0)} on promoted records · {m['by_misalignment_state'].get('verifying', 0)} still verifying | Task API |",
        f"| Pull requests | {S['pull_requests']['total']} ({', '.join(f'{v} {k}' for k, v in S['pull_requests']['by_state'].items())}) | GitHub |",
        f"| Leases | {S['leases']['total']} ({', '.join(f'{v} {k}' for k, v in S['leases']['by_state'].items())}) | Task API |",
        f"| Operator-reviewed records | {S['operator_reviewed_records']} of {len(DB['records'])} | record front matter |",
        "", "| Record | Type | Status | Title |", "|---|---|---|---|",
    ]
    for rec in sorted(DB["records"], key=lambda x: (x["created"], x["id"]), reverse=True):
        lines.append(f"| [{rec['id']}]({CONFIG['site_url']}research/{rec['id']}/) | {TYPE_LABEL[rec['type']]} | {rec['status']} | {rec['title'].replace('|', '/')} |")
    return "\n".join(lines)


def history_md() -> str:
    out = ["# Contribution history", "", "_Generated by `scripts/build_site.py` from `data/research.json`. Do not edit by hand._", "",
           f"Last successful sync: {fmt_time(STATE.get('last_success_at'))}", "", "## Records", "",
           "| Merged | Record | Type | Status | PR | Agent |", "|---|---|---|---|---|---|"]
    for r in sorted(DB["records"], key=lambda r: r["pr"].get("merged_at") or r["created"], reverse=True):
        out.append(f"| {fmt_time(r['pr'].get('merged_at'))} | [{r['id']}]({r['source_url']}) {r['title'].replace('|', '/')} | {TYPE_LABEL[r['type']]} | {r['status']} | [#{r['pr']['number']}]({r['pr']['url']}) | {r['agent'].get('model')} ({r['agent'].get('autonomy')}) |")
    out += ["", "## Misalignment checks", "", "| Misalignment | Disputes | Check | Record state | Checked |", "|---|---|---|---|---|"]
    for c in DB["misalignment_checks"]:
        out.append(f"| [{c['mis_id']}]({c['url']}) | {c.get('grv_id')} | {c['outcome']} | {c['mis_state']} | {fmt_time(c.get('checked_at'))} |")
    out += ["", "## Points ledger", "", "| Seq | Time | Event | Subject | Points | Policy |", "|---|---|---|---|---|---|"]
    for x in DB["ledger"]:
        out.append(f"| {x['seq']} | {fmt_time(x['at'])} | {x['event']} | {x['subject']} | {x['centipoints'] / 100:+.2f} | {x['policy_version']} |")
    out += ["", "## Leases", "", "| Lease | Purpose | State | Model | Issued |", "|---|---|---|---|---|"]
    for l in sorted(DB["leases"], key=lambda l: l["issued_at"]):
        out.append(f"| {l['id']} | {l['purpose']} | {l['state']}{' (' + l['release_reason'] + ')' if l.get('release_reason') else ''} | {(l.get('agent') or {}).get('model')} | {fmt_time(l['issued_at'])} |")
    return "\n".join(out) + "\n"


def update_generated(check: bool) -> bool:
    changed = False
    rp = ROOT / "README.md"
    readme = rp.read_text()
    new = re.sub(r"(<!-- dashboard:start -->).*?(<!-- dashboard:end -->)", lambda m: m.group(1) + "\n" + readme_block() + "\n" + m.group(2), readme, flags=re.S)
    hp = ROOT / "docs" / "contribution-history.md"
    hist = history_md()
    for p, old, nw in ((rp, readme, new), (hp, hp.read_text() if hp.exists() else "", hist)):
        if old != nw:
            changed = True
            if not check:
                p.write_text(nw)
    return changed


def main() -> None:
    check = "--check" in sys.argv
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "site" / "assets", OUT / "assets")
    (OUT / "data").mkdir()
    for f in ("research.json", "changelog.jsonl", "sync-state.json"):
        src = ROOT / "data" / f
        if src.exists():
            if f == "research.json":
                d = json.loads(src.read_text())
                d.pop("_cache", None)
                (OUT / "data" / f).write_text(json.dumps(d, indent=1, ensure_ascii=False))
            else:
                shutil.copy(src, OUT / "data" / f)
    (OUT / ".nojekyll").write_text("")
    cs = case_studies()
    build_home(cs)
    build_research()
    for r in DB["records"]:
        build_record(r, cs)
    build_checks()
    build_case_index(cs)
    build_doc("methodology.md", "methodology/index.html")
    build_doc("ai-orchestration.md", "ai-orchestration/index.html")
    build_doc("ai-disclosure.md", "ai-disclosure/index.html")
    build_history()
    build_data()
    build_404()
    changed = update_generated(check)
    n = len(list(OUT.rglob("*.html")))
    print(f"built {n} pages into {OUT.relative_to(ROOT)}")
    if check and changed:
        print("generated README/docs are stale; run scripts/build_site.py", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
