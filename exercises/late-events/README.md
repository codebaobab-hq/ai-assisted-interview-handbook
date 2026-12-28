# Late events

**Ticket:** Some delivered orders go back to "shipped". Carriers send updates late and out of order. Always show the newest status.

- `at` is when the event happened, with its time zone.
- Carriers report in their own local time.

Run `python3 -m unittest test_starter`, then decide whether you'd approve `suggestion.py`.

<details><summary>Hint 1</summary>

What type is `event["at"]`? What does `>` do with it?
</details>

<details><summary>Hint 2</summary>

Which is later: 08:30 in Toronto or 12:00 in London, on the same winter day?
</details>

<details><summary>What's wrong</summary>

The times are compared as text. That works only while every carrier uses the same offset. `2026-03-01T08:30:00-05:00` is 13:30 UTC, which is later than `12:00:00+00:00`, but it sorts first as text.

The fix is to turn both into real moments in time before comparing them.
</details>

**Follow-up questions**

- What should win if two events have exactly the same time?
- What would you do with a time that has no offset?
- How would you repair the orders that are already wrong?
