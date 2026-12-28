"""What the assistant suggested. The starter tests pass."""


class Checkout:
    def __init__(self, gateway):
        self.gateway = gateway
        self.processed = {}

    def charge(self, attempt_id, amount):
        if attempt_id in self.processed:
            return self.processed[attempt_id]
        receipt = self.gateway.charge(amount)
        self.processed[attempt_id] = receipt
        return receipt
