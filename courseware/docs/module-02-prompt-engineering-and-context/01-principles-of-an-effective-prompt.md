# Principles of an Effective Prompt

A prompt is the input Copilot turns into a response, and a vague prompt limits how good the answer can be. [Demo 02](../../demos/02-structured-prompts/) shows a structured prompt next to a vague one, and [Activity 02](../../activities/02-build-a-feature-with-structured-prompts/) has you write structured prompts for a new feature.

---

## The parts of a prompt

Copilot sends your prompt, with the context it gathers, to a language model, which predicts a response from that text. Anything the response needs has to be in the prompt or in that context (see [Supplying and Managing Context](03-supplying-and-managing-context.md)). A complete prompt has up to five parts.

![The five parts of a prompt (goal, context, constraints, examples, output format) feeding into one prompt, which produces a response the developer reviews against a definition of done.](../../diagrams/png/02-prompt-anatomy.png)

*Figure: The five parts of a prompt and where the definition of done is checked.*

| Part | Question it answers | Example |
|---|---|---|
| Goal | What should exist when this is done? | Add an endpoint that lists a matter's overdue deadlines |
| Context | What does Copilot need to know about the code? | The service layer is in `services/docket_service.py`; deadlines come from `deadline_rules.py` |
| Constraints | What must hold, and what must not change? | No new dependencies; follow ADR 0004 (court dates are calendar dates) |
| Examples | What does a correct result look like? | An input and the expected output |
| Output format | How should the answer be shaped? | A code block per file, with the file path above it |

Constraints come from the project's own records: the architecture document, the architecture decision records (ADRs), tests that check conventions, and any dependency policy.

Small requests need only a goal. A change that touches several layers benefits from all five.

```text
Add GET /matters/{matter_id}/overdue to the matters router. It returns the matter's deadlines whose due date is before today, ordered by due date.

Use the existing layers: the route calls DocketService, which calls the deadlines repository. Take today's date from the injected clock; don't call date.today().

Don't add dependencies or change existing routes. An unknown matter returns the same 404 problem response the other matter routes return.

Show each changed file as its own code block, preceded by its path.
```

---

## Be specific

Replace each vague word with the fact it stands for, so Copilot answers the question you meant.

| Vague | Specific |
|---|---|
| Fix the deadline code | `compute_deadline` returns `None` for a motion with a service date; the rule says it should create an opposition deadline |
| Make it faster | Profile `GET /matters?status=open` and replace any query that runs once per matter with a single query |
| Add validation | Reject a caption that contains neither `v.` nor `In re` with a 422 `invalid_caption` |
| Write tests | Write pytest tests for `roll_past_weekend` in `tests/test_deadline_rules.py`, using the existing parametrize style |

GitHub's guidance on prompting Copilot adds a few related habits:

- Start with a general description of the goal, then list the specifics.
- Use the names the codebase uses. A prompt that says `DocketService` finds the right file; "the service" may not.
- Select the code a question is about, or attach its file, so Copilot doesn't guess which code you mean.
- Keep the prompt free of details that no longer apply. Stale instructions earlier in a chat still count as context.

For the exam: the GH-300 material sums up these habits as the 4 Ss: Single (one well-defined task per prompt), Specific (explicit, detailed instructions), Short (concise), and Surround (descriptive file names and related files open, so Copilot has context).

---

## Break work into steps

One prompt that asks for a model, a repository, a service, a route, tests, and documentation gives Copilot many places to make an unchecked assumption. Smaller prompts give you a checkpoint after each step.

1. Ask for a plan first, and review it. In VS Code the **Plan** agent produces a step list without editing files; in **Ask** you can request a numbered plan in the prompt.
2. Ask for one step at a time, each building on the accepted result of the previous one.
3. Run the tests after each step. A failure then points at one change.

```text
Before writing code, list the steps to add an overdue-deadlines endpoint to this service, in the order they should be built. For each step name the file it changes. Don't write any code yet.
```

Review the plan against the architecture documents (`docs/ARCHITECTURE.md` and the ADRs in a project that has them). Correct the plan with a follow-up before the first line of code exists.

---

## State what done looks like

A definition of done lets both Copilot and you judge the result. Put it in the prompt as checks that can be run or read:

- Behavior: "returns 404 `matter_not_found` for an unknown matter" (name the error code the project uses).
- Tests: "`.venv\Scripts\python -m pytest -q` passes, with a new test for the empty case".
- Structure: "the route contains no business logic".
- Limits: "changes only the files named above".

```text
Done means: the new endpoint returns an empty list for a matter with no overdue deadlines, the existing tests still pass, and each new function has a test in tests/. Tell me which tests you added.
```

Then check each item yourself: run the tests, and read the change for the structure and limits.

---

## Summary

- A complete prompt has a goal, context, constraints, examples, and an output format. Small requests need only the goal.
- Replace vague words with the names, rules, and error codes the code and its documents use.
- Select code or attach files so Copilot does not guess what the prompt is about.
- Ask for a plan first, build one step at a time, and run the tests after each step.
- State what done looks like as checks you can run or read, then verify them yourself.
