import importlib
import os
import unittest

# Tests run against suggestion.py. Set TARGET=solution to run them against the worked answer.
target = importlib.import_module(os.environ.get("TARGET", "suggestion"))
from gateway import FakeGateway, GatewayTimeout


class HiddenTests(unittest.TestCase):
    def test_retry_after_a_lost_reply_does_not_charge_again(self):
        gateway = FakeGateway()
        checkout = target.Checkout(gateway)
        gateway.lose_next_reply = True
        with self.assertRaises(GatewayTimeout):
            checkout.charge("attempt-1", 50)
        checkout.charge("attempt-1", 50)
        self.assertEqual(len(gateway.charges), 1)

    def test_overlapping_retries_charge_once(self):
        gateway = FakeGateway()
        checkout = target.Checkout(gateway)
        gateway.while_waiting = lambda: checkout.charge("attempt-1", 50)
        checkout.charge("attempt-1", 50)
        self.assertEqual(len(gateway.charges), 1)


if __name__ == "__main__":
    unittest.main()
