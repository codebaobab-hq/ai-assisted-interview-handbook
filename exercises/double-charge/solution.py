"""One worked answer. Try the exercise before you read it."""


class Checkout:
    def __init__(self, gateway):
        self.gateway = gateway

    def charge(self, attempt_id, amount):
        # Only the gateway knows whether money moved, so it has to spot the repeat.
        return self.gateway.charge(amount, idempotency_key=attempt_id)
