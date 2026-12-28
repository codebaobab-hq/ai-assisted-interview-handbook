import importlib
import os
import unittest

# Tests run against suggestion.py. Set TARGET=solution to run them against the worked answer.
target = importlib.import_module(os.environ.get("TARGET", "suggestion"))


class HiddenTests(unittest.TestCase):
    def test_accounts_never_see_each_other(self):
        reports = target.Reports()
        reports.add_sale("acme", "2026-03", 10)
        reports.add_sale("globex", "2026-03", 99)
        reports.monthly("acme", "2026-03")
        self.assertEqual(reports.monthly("globex", "2026-03"), [99])

    def test_a_new_sale_shows_up(self):
        reports = target.Reports()
        reports.add_sale("acme", "2026-03", 10)
        reports.monthly("acme", "2026-03")
        reports.add_sale("acme", "2026-03", 25)
        self.assertEqual(reports.monthly("acme", "2026-03"), [10, 25])

    def test_editing_a_report_does_not_change_the_next_one(self):
        reports = target.Reports()
        reports.add_sale("acme", "2026-03", 10)
        reports.monthly("acme", "2026-03").append(1000)
        self.assertEqual(reports.monthly("acme", "2026-03"), [10])


if __name__ == "__main__":
    unittest.main()
