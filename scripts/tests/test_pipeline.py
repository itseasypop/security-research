"""Unit tests for the sync parser helpers, Markdown renderer and the integrity of the generated database."""
import hashlib
import json
import sys
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

import md  # noqa: E402
import sync  # noqa: E402
import tree  # noqa: E402


class Parsing(unittest.TestCase):
    def test_classify(self):
        self.assertEqual(sync.classify_path("findings/FND-035310/finding.md"), "finding")
        self.assertEqual(sync.classify_path("findings/FND-029829/reviews/REV-004943.md"), "review")
        self.assertEqual(sync.classify_path("reviews/REV-027583.md"), "review")  # of a null result or digest
        self.assertEqual(sync.classify_path("graveyard/GRV-025184.md"), "graveyard")
        self.assertIsNone(sync.classify_path("findings/FND-035310/evidence/x.txt"))
        self.assertIsNone(sync.classify_path("tasks/TASK-000001.md"))

    def test_front_matter(self):
        fm, body = sync.split_front_matter('---\nid: "FND-1"\nauthors: [332707546]\nagent:\n  tool: "x"\n---\n\n# Body\n')
        self.assertEqual(fm["authors"], [332707546])
        self.assertEqual(sync.agent_of(fm)["tool"], "x")
        self.assertIn("# Body", body)
        with self.assertRaises(ValueError):
            sync.split_front_matter("no front matter")

    def test_untrusted(self):
        v = {"content": "<<<UNTRUSTED_ab12>>>\nhello <b>\n<<<END_UNTRUSTED_ab12>>>"}
        self.assertEqual(sync.untrusted_text(v), "hello <b>")

    def test_diff_detects_changes(self):
        prev = {"records": [{"id": "A", "status": "in-review"}], "misalignment_checks": [{"mis_id": "M", "mis_state": "verifying"}],
                "standing": {"tier": "T1", "centipoints": 1}, "leases": []}
        new = {"records": [{"id": "A", "status": "accepted"}, {"id": "B", "type": "review", "status": "pending"}],
               "misalignment_checks": [{"mis_id": "M", "mis_state": "promoted"}],
               "standing": {"tier": "T2", "centipoints": 1}, "leases": [{"id": "L"}]}
        kinds = sorted(c["change"] for c in sync.diff(prev, new))
        self.assertEqual(kinds, ["leases-added", "misalignment-state-changed", "record-added", "standing-tier-changed", "status-changed"])


PROFILE = """<div aria-label="Active leases by x"><table><tbody><tr><td>LSE-000001</td><td>x</td></tr></tbody></table></div>
<div class="table-scroll" tabindex="0" role="region" aria-label="Findings by x"> <table><thead><tr><th>Finding</th></tr></thead> <tbody>
<tr><td><a href="/findings/FND-000001/">FND-000001</a></td><td>A title</td><td>accepted</td></tr></tbody></table></div>
<div aria-label="Reviews by x"> <table><tbody>""" + "".join(
    f'<tr> <td><a class="mono">{r}</a></td> <td><a>{s}</a></td> <td>{v}</td> <td class="nowrap">{m}</td> </tr>' for r, s, v, m in (
        ("REV-000001", "FND-000009", "valid", "matched"), ("REV-000002", "FND-000008", "valid", "not penalized"),
        ("REV-000003", "GRV-000007", "valid", "Not applicable"), ("REV-000004", "FND-000006", "trivial", "pending"),
        ("REV-000005", "FND-000005", "invalid", "mismatched"), ("REV-000006", "FND-000004", "valid", "a new label"))) + """
</tbody></table></div><div aria-label="Other work by x"><table><tbody><tr><td>GRV-000001</td><td>matched</td><td>graveyard</td></tr></tbody></table></div>"""


class OfficialProfile(unittest.TestCase):
    def setUp(self):
        for p in (mock.patch.object(sync, "PUBLIC_DELAY", 0), mock.patch.object(sync, "WARNINGS", []),
                  mock.patch.object(sync, "_page_cache", {}), mock.patch.object(sync, "FAILED_PAGES", set()),
                  mock.patch.object(sync, "get_text", return_value=PROFILE)):
            p.start()
            self.addCleanup(p.stop)

    def test_every_label_is_read_and_none_turns_into_pending(self):
        profile = sync.profile_records()
        self.assertEqual(sorted(profile), ["FND-000001", "GRV-000001"] + [f"REV-00000{i}" for i in range(1, 7)])
        self.assertEqual(list(sync.review_matches(profile).values()), ["matched", "not-penalized", "not-scored", "pending", "mismatched", "unknown"])
        self.assertEqual(len(sync.WARNINGS), 1)
        self.assertIn("a new label", sync.WARNINGS[0])

    def test_a_new_page_layout_counts_as_an_outage(self):
        with mock.patch.object(sync, "get_text", return_value="<main><ul><li>REV-000001 matched</li></ul></main>"):
            self.assertEqual(sync.profile_records(), {})
        self.assertEqual((len(sync.WARNINGS), sync.FAILED_PAGES), (1, {f"/people/{sync.LOGIN}/"}))
        old = {"id": "REV-1", "type": "review", "subject": "FND-1", "status": "matched"}
        self.assertEqual(sync.keep_last_known({**old, "status": "pending"}, old)["status"], "matched")

    def test_differences_from_the_profile_are_reported(self):
        rec = lambda i, s="merged": {"id": i, "pr": {"state": s}}
        c = sync.compare_with_profile([rec("FND-000001"), rec("GRV-000002"), rec("GRV-000003", "open")], {"FND-000001": None, "GRV-000001": None})
        self.assertEqual(c, {"listed": 2, "matching": 1, "missing": ["GRV-000001"], "extra": ["GRV-000002"]})
        self.assertEqual(len(sync.WARNINGS), 2)
        self.assertIsNone(sync.compare_with_profile([rec("FND-000001")], {}))

    def test_pages_are_loaded_once_and_one_failure_does_not_stop_the_rest(self):
        def answer(url):
            if url.endswith("/b/"):
                raise urllib.error.HTTPError(url, 503, "down", {}, None)
            return f"<p>{url[-2]}</p>"
        with mock.patch.object(sync, "get_text", side_effect=answer) as get:
            sync.load_pages({f"/{x}/" for x in "abcdefgh"})
            self.assertEqual([sync.site_page(f"/{x}/") for x in "abcdefgh"], ["a", None, *"cdefgh"])
            self.assertEqual(get.call_count, 8)
        self.assertEqual(sync.FAILED_PAGES, {"/b/"})

    def test_a_slow_site_cannot_stall_the_sync(self):
        with mock.patch.object(sync, "_started", sync.time.monotonic() - sync.PAGE_BUDGET - 1), \
             mock.patch.object(sync, "get_text", side_effect=AssertionError("requested")):
            sync.load_pages({"/a/", "/b/"})
        self.assertEqual((sync.FAILED_PAGES, len(sync.WARNINGS)), ({"/a/", "/b/"}, 1))

    def test_title_without_the_unverified_mark(self):
        for page in ("FND-1: A: b · shrincs.review Skip", "[UNVERIFIED CLAIM] FND-1: A: b · shrincs.review Skip"):
            self.assertEqual(sync.page_title(page, "FND-1"), "A: b")
        self.assertIsNone(sync.page_title("Not found · shrincs.review", "FND-1"))

    def test_severity_is_only_verified_once_the_page_names_one(self):
        for word, want in (("not yet", None), ("—", None), ("low", "low"), ("informational", "informational")):
            page = f"FND-1: T · shrincs.review Skip State: accepted Severity claimed: medium verified: {word} Type x Found by someone"
            with mock.patch.object(sync, "site_page", return_value=page):
                self.assertEqual(sync.finding_state("FND-1"), {"title": "T", "state": "accepted", "claimed_severity": "medium", "verified_severity": want, "found_by": "someone"})

    def test_reversed_ledger_entries_do_not_count(self):
        e = lambda seq, event, subject, reverses=None: {"seq": seq, "event": event, "subject": subject, "reverses": reverses}
        ledger = [e(1, "object-review-matched", "GRV-1"), e(2, "object-review-matched", "GRV-2"), e(3, "reconcile-adjust", "GRV-2", 1 + 1),
                  e(4, "object-review-mismatched", "GRV-3"), e(5, "review-matched", "FND-1")]
        self.assertEqual(sync.object_matches(ledger), {"GRV-1": "matched", "GRV-3": "mismatched"})


class UnmergedRecords(unittest.TestCase):
    def test_an_open_pull_request_never_takes_a_status_from_the_official_site(self):
        """The official page for that ID may belong to someone else's record."""
        pr = {"number": 1, "url": "u", "state": "open", "opened_by": "x", "merged_at": None}
        with mock.patch.object(sync, "site_page", side_effect=AssertionError("looked up")), \
             mock.patch.object(sync, "independent_reviews", side_effect=AssertionError("looked up")):
            for kind in ("graveyard", "finding"):
                r = sync.build_record(kind, "GRV-1", {"title": "t"}, "", "p", pr, {}, {})
                self.assertEqual((r["status"], r["page_url"]), ("open", None))


class Markdown(unittest.TestCase):
    def test_code_inside_links_and_bold(self):
        self.assertEqual(md.inline("see [`a_b*.py`](https://x.y/z) and **`k` is *not* 2**"),
                         'see <a href="https://x.y/z"><code>a_b*.py</code></a> and <strong><code>k</code> is <em>not</em> 2</strong>')
        self.assertEqual(md.inline("`<b>` & `*x*`"), "<code>&lt;b&gt;</code> &amp; <code>*x*</code>")


class NewSubject(unittest.TestCase):
    def test_title_comes_from_the_record_file_until_there_is_a_page(self):
        def answer(url):
            if "raw.githubusercontent.com" in url:
                self.assertTrue(url.endswith("/main/findings/FND-2/finding.md"))
                return "---\nid: FND-2\ntitle: 'A: new'\n---\nbody"
            raise urllib.error.HTTPError(url, 404, "no page yet", {}, None)
        pr = {"number": 1, "url": "u", "state": "merged", "opened_by": "x", "merged_at": None}
        with mock.patch.object(sync, "get_text", side_effect=answer), mock.patch.object(sync, "PUBLIC_DELAY", 0), \
             mock.patch.object(sync, "WARNINGS", []), mock.patch.object(sync, "_page_cache", {}):
            r = sync.build_record("review", "REV-1", {"title": "t", "subject": "FND-2"}, "", "p", pr, {}, {})
        self.assertEqual((r["subject_title"], r["subject_outcome"], r["status"]), ("A: new", None, "pending"))


class PageOutage(unittest.TestCase):
    def setUp(self):
        for p in (mock.patch.object(sync, "PUBLIC_DELAY", 0), mock.patch.object(sync, "WARNINGS", []),
                  mock.patch.object(sync, "FAILED_PAGES", set()), mock.patch.object(sync, "_page_cache", {})):
            p.start()
            self.addCleanup(p.stop)

    def load(self, path, error):
        with mock.patch.object(sync, "get_text", side_effect=error):
            self.assertIsNone(sync.site_page(path))

    def test_failed_page_keeps_last_known_status(self):
        self.load("/node/GRV-1/", RuntimeError("504"))
        rec = {"id": "GRV-1", "type": "null-result", "status": "unknown"}
        self.assertEqual(sync.keep_last_known(dict(rec), {"status": "accepted"})["status"], "accepted")
        self.assertEqual(sync.keep_last_known(dict(rec), None)["status"], "unknown")

    def test_missing_page_is_not_an_outage(self):
        self.load("/node/GRV-1/", urllib.error.HTTPError("u", 404, "Not Found", {}, None))
        rec = {"id": "GRV-1", "type": "null-result", "status": "unknown"}
        self.assertEqual(sync.keep_last_known(rec, {"status": "accepted"})["status"], "unknown")

    def test_review_fields_follow_their_own_page(self):
        self.load(f"/people/{sync.LOGIN}/", RuntimeError("504"))
        rec = {"id": "REV-1", "type": "review", "subject": "FND-1", "status": "pending", "subject_outcome": "refuted"}
        kept = sync.keep_last_known(rec, {"status": "matched", "subject_outcome": "in-review"})
        self.assertEqual((kept["status"], kept["subject_outcome"]), ("matched", "refuted"))


class Markdown(unittest.TestCase):
    def test_escapes_and_formats(self):
        h = md.render("Text with <script> and **bold** and `a<b>` and [l](https://x.y/).")
        self.assertIn("&lt;script&gt;", h)
        self.assertIn("<strong>bold</strong>", h)
        self.assertIn("<code>a&lt;b&gt;</code>", h)
        self.assertIn('<a href="https://x.y/">l</a>', h)

    def test_table_and_list(self):
        h = md.render("| a | b |\n|---|---|\n| 1 | 2 |\n\n- x\n- y\n")
        self.assertIn("<table>", h)
        self.assertIn("<li>y</li>", h)


class Tree(unittest.TestCase):
    def test_encoding_is_constant_sum_with_the_smallest_counter(self):
        for rid in ("FND-035310", "GRV-100162", "REV-031963"):
            ctr, digits = tree.encode(rid)
            self.assertEqual((len(digits), sum(int(c, 16) for c in digits)), (tree.CHAINS, tree.DIGIT_SUM))
            seed = hashlib.sha256(rid.encode()).digest()
            sums = [sum(int(c, 16) for c in hashlib.sha256(seed + k.to_bytes(2, "big")).hexdigest()[:32]) for k in range(ctr)]
            self.assertNotIn(tree.DIGIT_SUM, sums)

    def test_leaves_keep_their_place_when_records_are_added(self):
        rec = lambda n, rid: {"id": rid, "type": "review", "status": "pending", "title": None, "pr": {"number": n}}
        old = [rec(9, "REV-3"), rec(4, "REV-7"), rec(4, "REV-1")]
        ids = [l["id"] for l in tree.leaves(old)]
        self.assertEqual(ids, ["REV-1", "REV-7", "REV-3"])
        self.assertEqual([l["id"] for l in tree.leaves([rec(12, "REV-0")] + old)], ids + ["REV-0"])

    def test_only_a_confirmed_outcome_lights_a_plate(self):
        state = lambda s: tree.leaves([{"id": "REV-1", "type": "review", "status": s, "title": "", "pr": {"number": 1}}])[0]["state"]
        self.assertEqual([state(s) for s in ("accepted", "matched", "pending", "open", "mismatched", "rejected", "not-penalized", "not-scored")],
                         ["confirmed", "confirmed", "waiting", "waiting", "not-upheld", "not-upheld", "neutral", "neutral"])


class DatabaseIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db = json.loads((ROOT / "data" / "research.json").read_text())
        cls.cfg = json.loads((ROOT / "portfolio.config.json").read_text())

    def test_no_duplicate_ids(self):
        ids = [r["id"] for r in self.db["records"]]
        self.assertEqual(len(ids), len(set(ids)))
        mis = [c["mis_id"] for c in self.db["misalignment_checks"]]
        self.assertEqual(len(mis), len(set(mis)))

    def test_points_match_ledger(self):
        self.assertEqual(sum(e["centipoints"] for e in self.db["ledger"]), self.db["standing"]["centipoints"])

    def test_every_record_has_evidence(self):
        for r in self.db["records"]:
            self.assertTrue(r["pr"]["url"].startswith("https://github.com/"), r["id"])
            self.assertTrue(r["source_url"].startswith("https://github.com/"), r["id"])
            self.assertIn(r["status"], {"accepted", "matched", "mismatched", "not-penalized", "not-scored", "pending", "in-review", "escalated-review", "maintainer-decision", "open", "refuted", "rejected", "duplicate", "contested", "withdrawn", "unknown", "—"}, r["id"])

    def test_only_merged_records_have_an_outcome(self):
        for r in self.db["records"]:
            self.assertIn(r["pr"]["state"], ("merged", "open"), r["id"])
            if r["pr"]["state"] != "merged":
                self.assertEqual(r["status"], "open", r["id"])

    def test_no_private_data(self):
        blob = (ROOT / "data" / "research.json").read_text()
        for needle in ("@gmail", "gho_", "ghp_", "github_pat_", "Bearer "):
            self.assertNotIn(needle, blob)


if __name__ == "__main__":
    unittest.main()
