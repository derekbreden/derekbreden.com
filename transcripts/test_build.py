"""Unit tests for the dates and titles transcripts/build.py gives a chat."""

from __future__ import annotations

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build


class DatesAndTitles(unittest.TestCase):
    def test_a_late_chat_belongs_to_the_day_it_was_typed(self) -> None:
        self.assertEqual(f"{build.central('2026-09-01T04:30:00Z'):%Y-%m-%d %H}", "2026-08-31 23")
        self.assertEqual(f"{build.central('2026-12-22T05:30:00.250'):%Y-%m-%d %H}", "2026-12-21 23")
        for missing in (None, "", "yesterday"):
            self.assertIsNone(build.central(missing))

    def test_months_run_on_across_a_year_and_an_empty_one(self) -> None:
        self.assertEqual(build.month_range("2026-11", "2027-02"), ["2026-11", "2026-12", "2027-01", "2027-02"])
        self.assertEqual(build.month_range("2026-11", "2026-11"), ["2026-11"])

    def test_an_id_is_not_a_title(self) -> None:
        chat = "c0135ca2-8e00-4da3-80f2-b3cf2c5e88db"
        for title in (chat, f"{chat}/agent-aa3bfe20f727eb9b6"):
            self.assertTrue(build.ID_ONLY_RE.match(title))
        self.assertFalse(build.ID_ONLY_RE.match(f"Look at {chat}"))


if __name__ == "__main__":
    unittest.main()
