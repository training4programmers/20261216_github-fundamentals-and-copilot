# Choosing a Model for the Task

Copilot offers several language models, and they differ in speed, cost, and how well they handle hard problems. [Demo 02](../../demos/02-structured-prompts/) and [Activity 02](../../activities/02-build-a-feature-with-structured-prompts/) each send one prompt to two models and compare the answers.

---

## The model picker

The Chat view has a model picker next to the prompt box. It lists the models your plan and your organization make available, plus one option that chooses for you:

- **Auto** picks one model for each request, based on the task's complexity and which models are available. Where the service offers it, you can set Auto to favor efficiency, balance, or intelligence. Use Auto when you have no reason to pick a model.
- **Copilot Fusion** takes Auto's place in the picker where your account has a Fusion tier. It picks one model or coordinates several (one drafts, another reviews) for a task, at Standard, High, or Max effort, and uses more credits than a single model.

Auto's efficiency, balance, and intelligence settings and Fusion's effort levels are separate from the fast, balanced, and reasoning model tiers below.

Pick a specific model when you want repeatable behavior, such as comparing outputs or keeping a long task on one model. For some models, the arrow next to the name opens a configuration submenu for thinking effort and, where the model supports it, context size.

The chat picker doesn't change the model behind inline suggestions. Where more than one completions model is available, switch it from the Chat menu in the title bar: choose **Configure Inline Suggestions**, then **Change Completions Model**.

---

## Model tiers

Model names and versions change every few weeks, so choose by tier. Each provider offers models in roughly three tiers.

| Tier | Strengths | Trade-offs | Typical use |
|---|---|---|---|
| Fast | Low latency, low cost | Shallower reasoning; more mistakes on multi-step work | Explaining a function, renaming, small edits, boilerplate |
| Balanced | Good quality at moderate speed and cost | Not the best on the hardest problems | Most feature work, tests, refactors |
| Reasoning | Works through problems step by step; best on complex tasks | Slower, costs more per request, can be too thorough for simple asks | Debugging subtle failures, design decisions, multi-file changes, planning |

A larger context window lets the model read more of the codebase at once, but it doesn't improve reasoning on its own. Fix the prompt before you move up a tier: a reasoning model doesn't recover the goal, files, or constraints that a vague prompt leaves out.

---

## Cost

Copilot Business and Enterprise use usage-based billing in AI Credits (one credit is one cent). Each plan includes a monthly allowance per user: Business pools 1,900 credits per user and Enterprise 3,900. A request uses credits according to the model and the amount of text it reads and writes, so these raise the cost:

- a higher model tier or a higher effort level;
- Copilot Fusion where it replaces Auto, more so at High or Max effort;
- long chats and large attachments, because each request re-sends the context;
- agent runs, which make many model calls to finish one task.

To see what a request costs, hover over a model in the picker for its cost tier (Low, Medium, or High) and per-token prices, and hover over a response for the credits that turn used. The context window control in the chat input shows the session's total. Inline suggestions and next edit suggestions don't use credits.

Paid usage beyond the allowance is on unless an administrator turns the paid-usage policy off. Use Auto or a fast tier for routine questions, a balanced model for implementation, and a reasoning tier for subtle bugs and design work. Your administrator can see usage in the metrics and billing pages (see [Audit Logs and Usage Reporting](../module-04-cli-customization-and-team-management/12-audit-logs-and-usage-reporting.md) in Module 4).

---

## What an administrator controls

On Copilot Business and Enterprise, the organization or enterprise decides which models appear in your picker:

- Under **Settings**, **Copilot**, **Models**, an administrator enables or disables each model for the organization.
- Some models are preview releases. Each starts disabled, and an administrator enables it under **Models**.
- An enterprise-level setting of enabled or disabled can't be overridden by an organization.

If a model named in an article or a colleague's message is missing from your picker, an administrator policy or the plan is the likely reason. Ask the administrator whether the organization can enable it.

---

## Compare two models

Use the same prompt, the same context, and the same starting code so that the model is the only variable.

1. Write the prompt and attach the files. Save the prompt text so you can paste it again.
2. Choose the first model and run the prompt. Record what it produced: the approach, whether the tests passed, what you had to fix.
3. Open a new chat so the first answer isn't in the context. Choose the second model, paste the same prompt, and attach the same files.
4. Judge both against the same checks: the tests, the project's conventions, the amount of editing needed, and the time and credits used.

```text
Add a function days_until_due(due_on: date, today: date) -> int to services/deadline_rules.py. It returns the number of calendar days from today to due_on, negative when overdue. Add pytest tests in tests/test_deadline_rules.py that follow the existing parametrize style.
```

Responses vary from run to run, so one run per model doesn't rank them. Repeat the comparison on two or three different tasks before you decide that one model suits a kind of work, and record the tasks, the tier you chose, and why for your team.

---

## Summary

- The picker offers specific models and **Auto** (one model per request). Where the account has a Fusion tier, **Copilot Fusion** takes Auto's place (one model or several per task, at higher cost).
- Choose by tier: fast for small edits and explanations, balanced for most feature work and tests, reasoning for subtle bugs and multi-file design.
- Billing is in AI Credits. Higher tiers, Fusion, long chats, large context, and agent runs use more.
- Hover over a model for its cost tier and over a response for the credits it used.
- Administrators enable models per organization under **Models**, and preview models start disabled.
- Compare models with the same prompt, context, and starting code in separate chats, and judge them by tests and editing effort.
