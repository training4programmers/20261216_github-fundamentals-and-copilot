# Zero-Shot and Few-Shot Prompting

The number of worked examples in a prompt changes what Copilot produces. [Demo 02](../../demos/02-structured-prompts/) builds a court caption from three examples, and [Activity 02](../../activities/02-build-a-feature-with-structured-prompts/) builds the full and short citation formatters from eight.

---

## Zero-shot, one-shot, and few-shot

A "shot" is a worked example inside the prompt.

| Style | Examples in the prompt | Use when |
|---|---|---|
| Zero-shot | None | The task is common and the description is enough |
| One-shot | One input and output pair | The format is unusual but a single example shows it |
| Few-shot | Several pairs | The rule has variations or edge cases that a description would leave open |

A zero-shot prompt relies on what the model already knows:

```text
Write a Python function that returns the next Monday on or after a given date.
```

The result is usually correct for a common task, and it follows whatever conventions Copilot guesses. A few-shot prompt pins the behavior down with pairs:

```text
Write a Python function roll_forward(day: date) -> date. Examples:

Input: 2026-03-27 (Friday)   Output: 2026-03-27
Input: 2026-03-28 (Saturday) Output: 2026-03-30
Input: 2026-03-29 (Sunday)   Output: 2026-03-30
Input: 2026-03-30 (Monday)   Output: 2026-03-30
```

The examples answer questions the description never raised: a weekday is unchanged, and both weekend days land on the following Monday. They also double as test cases.

---

## When examples beat description

Choose examples when:

- the format is easier to show than to describe, such as a log line, a commit message, or a JSON shape;
- a rule has boundaries, such as a deadline that rolls past a weekend;
- you want a new function to match the style of existing ones;
- Copilot keeps producing a result that is close but wrong in the same way.

Choose a description when the examples would be long or would invite the model to copy their incidental details. Give examples that differ from each other in the ways that matter, and say so when one is a boundary case.

Copilot also uses the code around it as context. Existing code in the open file or an attached file works as implicit examples: a new test written next to five similar tests tends to follow their layout. Attaching `tests/test_deadline_rules.py` and naming it in the prompt supplies the style explicitly.

```text
Add tests for roll_past_weekend that follow the parametrize style in tests/test_deadline_rules.py.
```

---

## Generating sample data

Copilot can generate fixtures, seed rows, and request bodies. A one-shot prompt suits this work: one example record sets the field names and formats.

```text
Generate 5 more records in the same shape as this one, as a Python list of dicts. Use fictional parties. Vary the court and the status, and include one closed matter.

{"docket_number": "WM-CV-2026-01201", "caption": "Synthetic Plaintiff v. Synthetic Defendant", "court_id": "WM-DIST", "opened_on": "2026-04-01", "status": "open", "responsible_attorney": "Synthetic Attorney"}
```

Rules for sample data:

- Use synthetic values only. Don't paste real people, customers, cases, or production rows into a prompt, even to show the shape. Replace real values before sending.
- Ask for the cases the data should cover (empty, boundary, invalid), not only typical rows.
- Check the output against the rules. Generated data can contain a date that falls on a weekend when your example needed a weekday, or a duplicate key.
- Keep generated data in test fixtures or seed files that the project already uses, so it stays under review like any other code.

---

## Role prompting and chain-of-thought

**Role prompting**, which the GH-300 material teaches, assigns a point of view: "Act as a senior reviewer who checks Python services for error handling." The role changes the emphasis and vocabulary of the answer. It adds no knowledge the model lacks, so it works best alongside a specific task and the code to review.

```text
Act as a reviewer who focuses on input validation. Review #selection and list each input that reaches the database without being checked.
```

**Chain-of-thought prompting** asks the model to work through intermediate steps before the answer. It helps with problems that have several dependent steps, such as tracing why a deadline lands on a particular date.

```text
A complaint is served on 2026-12-04 and the answer period is 21 calendar days. Work through the date calculation step by step, including any weekend adjustment, then give the due date.
```

Steps written out are easy to check: you can find which step is wrong and correct it with a follow-up. In Copilot's current agent experiences, models with a reasoning tier do this internally, so you rarely need to ask for the steps on a hard problem. Asking for them is still useful when you want to audit the reasoning.

For the exam: the GH-300 material describes chain prompting, a series of follow-ups that each build on the previous turn, and advises summarizing or starting a new chat when the history grows long.

---

## Summary

- Zero-shot has no examples, one-shot has one pair, and few-shot has several. Each pair is an input with its expected output.
- Examples beat description for formats, boundaries, and matching an existing style.
- Surrounding code and attached files act as implicit examples.
- Generate sample data from one example record, ask for edge cases, and use synthetic values only.
- Role prompting sets a point of view, and chain-of-thought asks for intermediate steps you can check.
