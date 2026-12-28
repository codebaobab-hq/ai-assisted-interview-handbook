"""A stand-in for a payment provider. You can read it, but you cannot change it."""


class GatewayTimeout(Exception):
    """The provider did not answer in time. The card may or may not have been charged."""


class FakeGateway:
    def __init__(self):
        self.charges = []  # every time money actually moved
        self.lose_next_reply = False
        self.while_waiting = None  # called once, in the middle of the next charge
        self._by_key = {}

    def charge(self, amount, idempotency_key=None):
        if self.while_waiting:
            interrupt, self.while_waiting = self.while_waiting, None
            interrupt()
        if idempotency_key in self._by_key:
            return self._by_key[idempotency_key]
        receipt = {"id": f"ch_{len(self.charges) + 1}", "amount": amount}
        self.charges.append(receipt)
        if idempotency_key is not None:
            self._by_key[idempotency_key] = receipt
        if self.lose_next_reply:
            self.lose_next_reply = False
            raise GatewayTimeout()
        return receipt
