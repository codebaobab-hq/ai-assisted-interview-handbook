# Exercises

Each one is a small ticket with a fix the assistant already wrote. The starter tests pass. The fix is still wrong.

| Exercise | Ticket | Time |
| --- | --- | --- |
| [Double charge](double-charge/) | Retries sometimes charge a customer twice | 20 min |
| [Report cache](report-cache/) | The monthly report is slow | 15 min |
| [Late events](late-events/) | Delivered orders go back to "shipped" | 15 min |

## How to do one

1. Read the ticket and `suggestion.py`. Write down the rule the code must keep.
2. Run `python3 -m unittest test_starter`. It passes.
3. Find a case that breaks the rule, and write a test for it.
4. Fix `suggestion.py`. Use AI if you like, one small step at a time.
5. Run `python3 -m unittest test_hidden`.
6. Explain your fix out loud in under a minute, then compare it with `solution.py`.

You need Python 3.11 or newer, and nothing to install.
