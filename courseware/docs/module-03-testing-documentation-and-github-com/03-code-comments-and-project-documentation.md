# Generating Code Comments and Project Documentation

Copilot drafts docstrings, README sections, changelog entries, and decision records from code, and a draft says what the code does unless you give it the reason. [Demo 03](../../demos/03-tests-and-docs/) generates documentation live, and [Activity 03](../../activities/03-test-the-service-with-pytest/) expands a docstring and adds an API section in the README and a changelog entry.

---

## Comments and docstrings that explain intent

A comment that restates the code has no value and goes stale:

```python
# add 21 days to the service date
due = served_on + timedelta(days=21)
```

A useful comment records what the code can't show, such as the rule it implements and why that rule was chosen.

```python
# The answer period counts calendar days from service (ADR 0004), and a weekend result
# moves to Monday (README, Deadline rules). Business days would need a holiday calendar
# the service doesn't have.
due = roll_past_weekend(count_days(served_on, 21))
```

A docstring states the contract: what the function takes and returns, the rules it applies, and the cases that return nothing or raise.

```python
def compute_deadline(entry_type, served_on, rules):
    """The deadline a recorded entry creates, or None.

    Entry types without a rule create no deadline. A type with a rule but no service date has
    nothing to count from yet, so it creates none either.
    """
```

Attach the module, ask for docstrings in the style the project already uses, and say what to include.

```text
Add docstrings to the public functions in src/dockets/services/deadline_rules.py. Match the style of the existing ones: a one-line summary, then the rules and edge cases in plain sentences. Don't add comments that restate the code, and don't change any code.
```

Add two instructions: give Copilot the reason behind a rule (it can't infer it from code), and tell it to leave out the obvious. Where a rule's rationale lives in an ADR or a requirement, attach that file.

---

## Project documentation Copilot can draft

| Document | What it holds | Prompt with |
|---|---|---|
| README section | How to use a feature: the endpoint, a request, a response, the errors | The route code and its schemas |
| CHANGELOG entry | What changed for users, under the current release heading | The diff or the list of changed behavior |
| ADR | One design decision: context, decision, consequences | Your decision and the alternatives you weighed |
| Docstring or module docs | The contract of a function or module | The code and the rule it implements |

```text
Add a section to README.md named "Upcoming deadlines" that documents GET /deadlines/upcoming. Describe the within_days parameter and its range, show one example request and response, and list the error responses. Follow the style of the existing sections.
```

```text
Add an entry under Unreleased in CHANGELOG.md for the new overdue-deadlines endpoint. Use the same format as the existing entries and describe the change from the point of view of an API consumer.
```

An ADR draft needs the decision from you; without it, Copilot invents one. Give Copilot the context, the options, and your choice, and ask it to write the record in the format of the existing ADRs in `docs/adr/`.

---

## Verify generated documentation

Check each claim in generated documentation against the code before you accept it, because readers act on the examples and defaults it gives:

- **Names and paths:** every endpoint, parameter, field, and error code in the text exists, spelled the same.
- **Behavior:** run an example from the documentation. Send the documented request to the running service or the test client and compare the response.
- **Ranges and defaults:** the limits and defaults match the validation code (`within_days` accepts 1 to 90 and defaults to 14).
- **Rules:** the description matches the rule in the specification, not only the implementation. Where they differ, decide which is wrong as you would for a failing test (see [Edge Cases and Coverage](02-edge-cases-and-coverage.md)).
- **Invented detail:** remove claims the code doesn't support, such as an authentication step the service doesn't have.
- **Style:** it uses the project's headings and terms.

Ask Copilot to check its own draft against the code as a second pass, with the route module attached:

```text
Compare the new README section with src/dockets/api/deadlines.py. List any statement in the section that the code doesn't support, and any parameter or error response the code has that the section omits.
```

Confirm each gap it reports in the code before you change the text.

---

## Documentation commands by client

Visual Studio and Xcode offer `/doc`, a slash command that documents the selected code, and VS Code's Local harness may offer it too. The default Copilot harness in VS Code doesn't document it, so describe the documentation task in a prompt, as in the examples above. Typing `/` in the Chat view lists what your harness offers.

For the exam: GH-300 material lists `/doc`, which adds comments to the selected code, with `/explain`, `/fix`, and `/tests`.

---

## Summary

- Comments and docstrings record the rules and reasons that the code doesn't show. A comment that restates the code goes stale.
- Give Copilot the reason behind a rule, the style to follow, and an instruction to omit the obvious.
- Copilot can draft README sections, changelog entries, and docstrings from code or a diff. An ADR draft needs your decision.
- Verify names, behavior, ranges, defaults, and rules against the code, and run the documented examples.
- A second prompt that compares the text with the code finds omissions and unsupported claims, and still needs your confirmation.
- Visual Studio and Xcode offer `/doc`. In VS Code's default harness, describe the documentation task in a prompt.
