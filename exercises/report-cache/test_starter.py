import importlib
import os
import unittest

# Tests run against suggestion.py. Set TARGET=solution to run them against the worked answer.
target = importlib.import_module(os.environ.get("TARGET", "suggestion"))


class StarterTests(unittest.TestCase):
    def test_report_lists_the_sales(self):
        reports = target.Reports()
        reports.add_sale("acme", "2026-03", 10)
        reports.add_sale("acme", "2026-03", 25)
        self.assertEqual(reports.monthly("acme", "2026-03"), [10, 25])

    def test_second_request_is_fast(self):
        reports = target.Reports()
        reports.add_sale("acme", "2026-03", 10)
        reports.monthly("acme", "2026-03")
        reports.monthly("acme", "2026-03")
        self.assertEqual(reports.builds, 1)


if __name__ == "__main__":
    unittest.main()
