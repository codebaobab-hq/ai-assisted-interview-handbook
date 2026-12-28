# 5. Explaining your work

The hardest question often comes after the tests pass: "Walk me through what you changed."

## A simple shape

1. **The problem:** what was wrong, in one sentence.
2. **The cause:** why it happened.
3. **The change:** what you did, and why that way.
4. **The proof:** the test that failed before and passes now.
5. **What's left:** what you didn't handle, and what you'd do next.

> "Customers were charged twice when checkout retried after a timeout. We only saved a receipt after the gateway replied, so a lost reply looked like no charge. I now send the same key with every retry, so the gateway can recognise it. I added a test where the reply is lost, which failed before. I haven't handled a retry with a different amount, and I'd ask what should happen there."

That takes under a minute.

## Questions to expect

| Question | What they want to hear |
| --- | --- |
| Why this approach and not another? | One real alternative, and what it would cost |
| What if two requests arrive together? | The exact step that could overlap |
| What if there were 100 times more data? | Which line gets slow first |
| What did the assistant get wrong? | A specific example, and how you noticed |
| Which part are you least sure about? | An honest answer, and how you'd check it |
| How would you know it broke in production? | What you'd measure or log |

## If you don't know

Say so, then reason from the code: "I'm not sure. Let me follow what happens to `amount` here." Reading it together is fine. Guessing with confidence isn't.

"The AI wrote that part" doesn't answer any of these questions. Once you accept a line, it's yours.

Next: [A two-week plan](two-week-plan.md)
