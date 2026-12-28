import importlib
import os
import unittest

# Tests run against suggestion.py. Set TARGET=solution to run them against the worked answer.
target = importlib.import_module(os.environ.get("TARGET", "suggestion"))


def event(status, at):
    return {"order": "A1", "status": status, "at": at}


class StarterTests(unittest.TestCase):
    def test_newer_event_wins(self):
        tracker = target.Tracker()
        tracker.receive(event("shipped", "2026-03-01T09:00:00+00:00"))
        tracker.receive(event("delivered", "2026-03-01T12:00:00+00:00"))
        self.assertEqual(tracker.status("A1"), "delivered")

    def test_late_event_is_ignored(self):
        tracker = target.Tracker()
        tracker.receive(event("delivered", "2026-03-01T12:00:00+00:00"))
        tracker.receive(event("shipped", "2026-03-01T09:00:00+00:00"))
        self.assertEqual(tracker.status("A1"), "delivered")


if __name__ == "__main__":
    unittest.main()
