# Report cache

**Ticket:** The monthly report is slow. Customers open it many times a day, so cache it.

- `builds` counts how often the slow part runs.
- Each customer has their own account.

Run `python3 -m unittest test_starter`, then decide whether you'd approve `suggestion.py`.

<details><summary>Hint 1</summary>

The starter tests use one account. Real life doesn't.
</details>

<details><summary>Hint 2</summary>

When does a saved report stop being true? Who else can change it?
</details>

<details><summary>What's wrong</summary>

1. The cache key is only the month, so one customer can see another customer's report. That's a privacy incident, not a slow page.
2. A new sale never appears, because nothing clears the saved report.
3. Callers get the cached list itself, so editing it changes the report for everyone after them.
</details>

**Follow-up questions**

- Which of the three would you fix first, and why?
- When would an expiry time be better than clearing the entry?
- What changes if you run four copies of this service?
