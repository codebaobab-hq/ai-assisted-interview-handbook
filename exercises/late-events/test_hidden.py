import importlib
import os
import unittest

# Tests run against suggestion.py. Set TARGET=solution to run them against the worked answer.
target = importlib.import_module(os.environ.get("TARGET", "suggestion"))


def event(status, at):
    return {"order": "A1", "status": status, "at": at}


class HiddenTests(unittest.TestCase):
    def test_newer_event_from_another_time_zone_wins(self):
        tracker = target.Tracker()
        tracker.receive(event("shipped", "2026-03-01T12:00:00+00:00"))
        # 08:30 in Toronto is 13:30 UTC, so this is the newer event.
        tracker.receive(event("delivered", "2026-03-01T08:30:00-05:00"))
        self.assertEqual(tracker.status("A1"), "delivered")

    def test_older_event_from_another_time_zone_is_ignored(self):
        tracker = target.Tracker()
        tracker.receive(event("delivered", "2026-03-01T12:00:00+00:00"))
        # 12:30 in Lagos is 11:30 UTC, so this is the older event.
        tracker.receive(event("shipped", "2026-03-01T12:30:00+01:00"))
        self.assertEqual(tracker.status("A1"), "delivered")


if __name__ == "__main__":
    unittest.main()
