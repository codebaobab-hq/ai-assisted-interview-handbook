# 2. The 45-minute loop

The times are a guide. The order matters more.

| Minutes | Do this | You're ready to move on when |
| --- | --- | --- |
| 0–5 | **Read.** No AI yet | You can say what the code does today |
| 5–8 | **State the rule and the plan** out loud | The interviewer agrees with it |
| 8–30 | **Change one thing, read it, test it.** Repeat | Each step works before the next one starts |
| 30–38 | **Try to break it** | You've tested a case nobody gave you |
| 38–45 | **Explain it** | You've said what you'd do next |

## Read first

Find the entry point and follow one request to the end. Then open the tests and ask what they *don't* cover. You can use AI to find your way around a large repository, but open the files it points to.

## State the rule

Before you ask for code, say in one sentence what must always be true:

> "One payment attempt charges the card at most once, even if we never get a reply."

You'll check every suggestion against that sentence. If you can't write it, you need to ask a question, and now is the best time.

## Change one thing at a time

1. Ask for one small piece.
2. Read the whole diff before you accept it.
3. Remove anything you didn't ask for.
4. Run the tests.

A 20-line change takes a moment to check. A 300-line change takes the rest of your interview.

Write the code yourself when that's quicker. Fixing a typo with three prompts looks worse than typing it.

## When the requirements change

Say what stays the same, what breaks, and what you'd change first. Then go back to the assistant. If you ask it before you've thought about it, everyone in the room can tell.

## When you're stuck

- **The assistant repeats a wrong answer:** stop prompting. Print the value, read the error and find the line yourself.
- **You accepted too much:** go back to the last working version. Saying so out loud is a good sign, not a bad one.
- **You're running out of time:** finish one working piece and describe the rest.

Next: [Prompts that help](prompts.md)
