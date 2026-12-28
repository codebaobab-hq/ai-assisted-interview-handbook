"""One worked answer. Try the exercise before you read it."""

from datetime import datetime


class Tracker:
    def __init__(self):
        self.latest = {}  # order -> (moment, status)

    def receive(self, event):
        # Compare moments, not text: carriers write the same moment with different offsets.
        moment = datetime.fromisoformat(event["at"])
        current = self.latest.get(event["order"])
        if current is None or moment > current[0]:
            self.latest[event["order"]] = (moment, event["status"])

    def status(self, order):
        return self.latest[order][1]
