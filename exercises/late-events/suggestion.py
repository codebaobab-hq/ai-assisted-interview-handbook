"""What the assistant suggested. The starter tests pass."""


class Tracker:
    def __init__(self):
        self.latest = {}

    def receive(self, event):
        current = self.latest.get(event["order"])
        if current is None or event["at"] > current["at"]:
            self.latest[event["order"]] = event

    def status(self, order):
        return self.latest[order]["status"]
