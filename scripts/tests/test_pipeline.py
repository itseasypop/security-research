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
        self.assertEqual([state(s) for s in ("accepted", "matched", "pending", "in-review", "mismatched", "rejected", "unknown")],
                         ["confirmed", "confirmed", "waiting", "waiting", "not-upheld", "not-upheld", "no-outcome"])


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
            self.assertIn(r["status"], {"accepted", "matched", "mismatched", "pending", "in-review", "escalated-review", "maintainer-decision", "open", "refuted", "rejected", "duplicate", "contested", "withdrawn", "unknown", "—"}, r["id"])

    def test_no_private_data(self):
        blob = (ROOT / "data" / "research.json").read_text()
        for needle in ("@gmail", "gho_", "ghp_", "github_pat_", "Bearer "):
            self.assertNotIn(needle, blob)


if __name__ == "__main__":
    unittest.main()
