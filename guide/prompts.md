# 3. Prompts that help

A good prompt in an interview is a small, clear task you could check in under a minute. It also shows the interviewer how you think.

## Ask for one piece

**Weak**

> Implement a rate limiter with sliding windows, add persistence and write unit tests.

**Strong**

> Write a function `allow(user_id, now)` that permits 5 calls in any 60 seconds. Keep the times in memory. A call exactly 60 seconds old no longer counts. Don't add storage or change other files.

The strong one names the input, the rule, the edge case and the limits.

## Ask it to investigate before it edits

**Weak**

> This test fails. Fix it.

**Strong**

> `test_daily_total` returns 3 and expects 2. Don't change any code yet. Trace how a play at 23:30 gets its date, and show me the lines.

You learn the cause, and you decide on the fix.

## Give it your rule

**Weak**

> Make checkout more robust.

**Strong**

> One payment attempt may charge the card at most once, even when the gateway times out after charging. Show me where the current code breaks that rule.

## Ask it to argue with you

> Here is my change. Give me three inputs that would make it return a wrong result, and explain why for each.

Then check each one yourself. Some will be wrong, and saying which ones is part of the skill.

## Ask for tests by behaviour

**Weak**

> Add tests.

**Strong**

> Add a test where the same event arrives twice, and one where an older event arrives after a newer one. Assert on the final status, not on which functions were called.

## Avoid

- **Pasting the whole task in at the start.** It skips the part you're being graded on.
- **"Follow best practices."** You'll get extra layers to explain.
- **"Try again."** Say what was wrong with the last answer.

Next: [Reviewing AI code](reviewing-ai-code.md)
