from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PublicHoldTests(unittest.TestCase):
    def test_public_homepage_is_neutral_and_non_indexable(self):
        page = (ROOT / "public" / "index.html").read_text(encoding="utf-8").lower()
        self.assertIn('name="robots" content="noindex, nofollow"', page)
        self.assertIn("old bill is temporarily unavailable", page)
        self.assertNotIn("draft damages", page)
        self.assertNotIn("negotiation schedule", page)
        self.assertNotIn("data/damages.json", page)
        self.assertNotIn("<script", page)

    def test_working_schedule_artifacts_are_absent(self):
        removed = [
            "public/data/damages.json",
            "public/data/ledger.json",
            "public/ledger/main.beancount",
            "ledger/main.beancount",
            "tools/damages.py",
            "tools/template.html",
            "tools/export.py",
            "tools/to_beancount.py",
        ]
        for relative in removed:
            with self.subTest(path=relative):
                self.assertFalse((ROOT / relative).exists())

    def test_legacy_builder_cannot_regenerate_outputs(self):
        builder = (ROOT / "tools" / "build.py").read_text(encoding="utf-8")
        self.assertIn("builder is retired", builder.lower())
        self.assertNotIn("import damages", builder.lower())
        self.assertNotIn("__damages__", builder.lower())

    def test_central_sync_only_reads_retained_ticket_index(self):
        sync = (ROOT / "tools" / "sync_central.py").read_text(encoding="utf-8")
        self.assertIn("NEEDS = ['public/data/tickets.json']", sync)
        self.assertNotIn("public/data/damages.json", sync)
        self.assertNotIn("public/data/ledger.json", sync)


if __name__ == "__main__":
    unittest.main()
