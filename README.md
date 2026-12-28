# AI-Assisted Interview Handbook

<picture><source media="(prefers-color-scheme: dark)" srcset="./img/banner-dark.png"><img src="./img/banner-light.png" alt="The tests pass. Is it right?" width="100%"></picture>

A free guide to coding interviews where you may use AI: what they look like, what gets graded, and how to practice.

When everyone has the same assistant, working code says little about you. These rounds look at what you do around it: how you read the problem, what you ask for, what you check, and whether you can explain the result.

**Short on time?** Read [The 45-minute loop](guide/the-loop.md), then try [one exercise](exercises/).

## Contents

| Chapter | What it covers |
| --- | --- |
| [1. What to expect](guide/what-to-expect.md) | The common formats, and what to ask your recruiter |
| [2. The 45-minute loop](guide/the-loop.md) | What to do from the first minute to the last |
| [3. Prompts that help](guide/prompts.md) | Weak and strong prompts, side by side |
| [4. Reviewing AI code](guide/reviewing-ai-code.md) | Eight bugs that pass the tests |
| [5. Explaining your work](guide/explaining-your-work.md) | Follow-up questions and how to answer them |
| [6. A two-week plan](guide/two-week-plan.md) | About 45 minutes a day |
| [Exercises](exercises/) | Three small tickets where the AI's fix passes and is still wrong |

## Which companies allow AI?

Checked on 28 December 2026. Rules change and differ by role, so **confirm yours with your recruiter**.

| Company | Rule | Source |
| --- | --- | --- |
| Canva | Expects backend, frontend and machine learning candidates to use AI tools in technical interviews | [Canva](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/) |
| Shopify | An engineering manager listing includes pair programming "in your own IDE using AI" | [Shopify](https://www.shopify.com/careers/engineering-manager_227e8512-a274-4253-a0a1-825df6bbc0b9) |
| Datadog | Only in its AI coding interviews, for certain roles. You are told in advance | [Datadog](https://careers.datadoghq.com/candidate-experience/interviewing-at-datadog-ai-guidelines/) |
| LinkedIn | Not in live interviews, unless the recruiting team tells you in advance that AI is part of the format | [LinkedIn](https://careers.linkedin.com/Howwehire/ai-usage) |
| Meta | Candidates report one AI-enabled round and one without AI | [Hello Interview](https://www.hellointerview.com/blog/meta-ai-enabled-coding) (candidate reports) |
| Google | Reported to allow Gemini in a "code comprehension" round, starting in the second half of 2026 | [Yahoo Finance](https://finance.yahoo.com/sectors/technology/articles/asking-kid-math-test-without-151500986.html) (news report) |
| Anthropic | No AI in live interviews or take-homes unless it says otherwise | [Anthropic](https://www.anthropic.com/candidate-ai-guidance) |

If nobody has told you AI is allowed, assume it isn't. Using it anyway can get you disqualified.

## Try one now

You need Python 3.11 or newer, and nothing to install.

```sh
git clone https://github.com/codebaobab-hq/ai-assisted-interview-handbook.git
cd ai-assisted-interview-handbook/exercises/double-charge
python3 -m unittest test_starter   # passes
```

The assistant's fix is in `suggestion.py`. Find what's wrong with it before you run `test_hidden`.

## Contributing

Corrections are welcome, especially to the company table. Open an issue or a pull request with a link to a public source. Please don't share interview questions you agreed to keep private.

## About

Written by [Solomon Owerre](https://github.com/owerre), who builds [CodeBaobab](https://codebaobab.com). For a full timed round with a scorecard, try the free [Video Analytics round](https://codebaobab.com/griot/video-analytics-round) on Griot.

The text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code in `exercises/` under [MIT](exercises/LICENSE).
