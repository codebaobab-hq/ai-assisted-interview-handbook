# Double charge

**Ticket:** Customers are sometimes charged twice when checkout retries after a timeout. Stop the double charge.

- Each payment attempt has its own `attempt_id`. A retry uses the same one.
- `gateway.py` stands in for the payment provider. Read it, but don't change it.

Run `python3 -m unittest test_starter`, then decide whether you'd approve `suggestion.py`.

<details><summary>Hint 1</summary>

When does the code save the receipt? What if it never gets that far?
</details>

<details><summary>Hint 2</summary>

A timeout doesn't tell you whether the card was charged. Who does know?
</details>

<details><summary>What's wrong</summary>

The receipt is saved only after the gateway replies. If the card is charged and the reply is lost, nothing is saved, so the retry charges again. Two overlapping retries can also both pass the check before either one saves.

The fix is to send `attempt_id` to the gateway as its idempotency key, so the gateway spots the repeat.
</details>

**Follow-up questions**

- Why use the attempt as the key, and not the order?
- What should happen if a retry arrives with a different amount?
- What would you do if the provider had no idempotency keys?
