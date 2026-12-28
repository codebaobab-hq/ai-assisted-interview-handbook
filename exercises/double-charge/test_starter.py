import importlib
import os
import unittest

# Tests run against suggestion.py. Set TARGET=solution to run them against the worked answer.
target = importlib.import_module(os.environ.get("TARGET", "suggestion"))
from gateway import FakeGateway


class StarterTests(unittest.TestCase):
    def test_retry_returns_the_same_receipt(self):
        gateway = FakeGateway()
        checkout = target.Checkout(gateway)
        first = checkout.charge("attempt-1", 50)
        self.assertEqual(checkout.charge("attempt-1", 50), first)
        self.assertEqual(len(gateway.charges), 1)

    def test_a_new_attempt_is_a_new_charge(self):
        gateway = FakeGateway()
        checkout = target.Checkout(gateway)
        checkout.charge("attempt-1", 50)
        checkout.charge("attempt-2", 20)
        self.assertEqual(len(gateway.charges), 2)


if __name__ == "__main__":
    unittest.main()
