# Demo 03: Tests and Docs

**VS Code version** · [Copilot CLI version](README-CLI.md)

## Setup

Open this demo's `live` folder in Visual Studio Code ([VS Code](#glossary)) with **File > Open Folder**, and trust it when asked: `$HOME\copilot-class\demos\03-tests-and-docs\live` on Windows, or `~/copilot-class/demos/03-tests-and-docs/live` on macOS. Open a terminal with **Terminal > New Terminal**, so it starts in that folder, then create the virtual environment and install the packages, one command at a time.

**Windows** (PowerShell):

```powershell
py -m venv .venv
```

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
```

**macOS** (zsh):

```bash
python3 -m venv .venv
```

```bash
.venv/bin/python -m pip install -r requirements.txt
```

Without the `py` launcher on Windows, use `python -m venv .venv`. On macOS, `python3 --version` must show 3.11 or later.

## Concept

Generated tests and documentation are kept only after they're checked against the code.

- **Conventions in the prompt.** Naming the existing test file as context and listing its habits
  produces tests that match the project.
- **Judge what each test asserts.** A test that computes its expected value with the code under test,
  or that would still pass with a bug, adds nothing. Changing the code on purpose shows which tests
  notice.
- **Edge cases first as a list.** Ask for cases with their expected results, check a few against a
  calendar, then turn the list into one parametrized test.
- **Documentation checked against the code.** A docstring or README example is kept only after each
  statement matches the function and a test.

## Before the demo

Visual Studio Code ([VS Code](#glossary)) has the `live` folder open, with `src/dockets/services/deadline_rules.py` and
`tests/test_deadline_rules.py` open in tabs and the folder set up for the lab commands.

## Demo trail

1. **Ask, Auto or a balanced-tier model: generate tests.** Open `tests/test_deadline_rules.py` and
   `src/dockets/services/deadline_rules.py` in the editor. In the Chat view, attach both files (type `#`
   in the chat box and pick each one), then send:

   ```text
   Using src/dockets/services/deadline_rules.py, write pytest tests for count_days and roll_past_weekend in a new module, tests/test_deadline_steps.py. Follow the conventions in tests/test_deadline_rules.py: plain test functions with type hints and -> None, @pytest.mark.parametrize for tables, a blank line before the assert, expected values written as date(...) literals with the weekday in a comment, no classes, no mocks, no database. Show only the new module.
   ```

   Create `tests/test_deadline_steps.py`, then apply or paste the code block into it, and save it.

   **Good:**
   - The module imports from `dockets.services.deadline_rules` and uses `parametrize`.
   - Expected values are `date(...)` literals, not expressions.
   - There's a case for Saturday, one for Sunday, and one for a weekday.

2. **Run the tests.**

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest
   ```

   **Good:**
   - The new tests pass.

3. **Edit the code to test the tests.** In `deadline_rules.py`, change the Saturday branch of
   `roll_past_weekend` from `timedelta(days=2)` to `timedelta(days=1)` and save. Run:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest
   ```

   Undo the edit with **Ctrl+Z** and save.

   **Good:**
   - At least one test in `tests/test_deadline_steps.py` fails, for a Saturday input.
   - After the undo, the file matches `completed/src/dockets/services/deadline_rules.py` apart from the
     docstrings added in step 7.

4. **Ask, same chat, Auto or a balanced-tier model: edge cases.** Attach
   `tests/test_deadline_steps.py`, then send:

   ```text
   List the edge cases for compute_deadline in src/dockets/services/deadline_rules.py that tests/test_deadline_rules.py and tests/test_deadline_steps.py don't cover yet. Include service on a Friday and on a weekend, periods that aren't multiples of seven, a result that crosses a year boundary, and a leap day. For each case give the period in days, the service date with its weekday, and the expected due date, counted on the calendar. Don't write code yet.
   ```

   Check two due dates against a calendar before moving on.

   **Good:**
   - Each case lists a period, a service date, and a due date.

5. **Inline chat, Auto or a balanced-tier model: parametrize the cases.** Click at the end of
   `tests/test_deadline_steps.py`, press **Ctrl+I**, and send:

   ```text
   Add one parametrized test named test_edge_case_deadlines at the end of this file, adding any missing import. Each case builds the rule table {"motion": DeadlineRule(rule=f"test-{days}d", kind="opposition_due", days_after_service=days)}, calls compute_deadline("motion", served_on, rules), and asserts the due date. Use pytest.param with a short id for every case. The cases are days, served on, due on:
   - 3 days, 2026-04-10 (Friday), 2026-04-13 (Monday)
   - 1 day, 2026-04-10 (Friday), 2026-04-13 (Monday, rolled from Saturday)
   - 2 days, 2026-04-10 (Friday), 2026-04-13 (Monday, rolled from Sunday)
   - 10 days, 2026-04-07 (Tuesday), 2026-04-17 (Friday)
   - 7 days, 2026-04-11 (Saturday), 2026-04-20 (Monday, rolled from Saturday)
   - 14 days, 2026-04-12 (Sunday), 2026-04-27 (Monday, rolled from Sunday)
   - 21 days, 2026-12-15 (Tuesday), 2027-01-05 (Tuesday)
   - 10 days, 2026-12-23 (Wednesday), 2027-01-04 (Monday, rolled from Saturday 2027-01-02)
   - 14 days, 2028-02-15 (Tuesday), 2028-02-29 (Tuesday, a leap day)
   - 14 days, 2027-02-15 (Monday), 2027-03-01 (Monday, no leap day)
   - 14 days, 2032-02-15 (Sunday), 2032-03-01 (Monday, rolled from Sunday 2032-02-29)
   ```

   **Keep** the diff.

   **Good:**
   - One test function with eleven cases and an id for each.
   - The test asserts `deadline is not None` before reading `due_on`.

6. **Run the tests.**

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest
   ```

   **Good:**
   - All tests pass, the new cases included.

7. **Inline chat, Auto or a balanced-tier model: docstrings.** In `deadline_rules.py`, select the
   three functions from `def count_days` to the end of the file, press **Ctrl+I**, and send:

   ```text
   Expand each docstring to say what the function takes and returns, and what it does on a Saturday, a Sunday, a missing rule, and a missing service date, wherever that applies. Keep each first line as it is. Describe only what the code does, and don't claim it handles holidays.
   ```

   **Good:**
   - Each statement matches the function body: the service date is day 0, every calendar day counts,
     a weekend result moves to Monday.
   - **Keep** the diff, then delete any sentence that claims the code handles business days, holidays,
     or court-specific rules.

8. **Ask, new chat, Auto or a balanced-tier model: a README section.** Attach `README.md` and
   `src/dockets/services/deadline_rules.py`, then send:

   ```text
   Write a "### Worked examples" subsection for the end of the "Deadline rules" section of README.md. Use a table with the columns Entry type, Served, Counting, Due. Add these five examples, with weekdays, computed from src/dockets/services/deadline_rules.py: a complaint served 2026-04-07; a motion served 2026-04-12; an opposition served 2026-04-11; a complaint served 2026-12-15; a motion served 2028-02-15. Add a closing sentence that says only weekends move a deadline and holidays don't. Output only the Markdown.
   ```

   Paste the result at the end of the section in `README.md`.

   **Good:**
   - Each due date matches a case in `tests/test_deadline_steps.py` or `tests/test_deadline_rules.py`:
     2026-04-28, 2026-04-27, 2026-04-20, 2027-01-05, 2028-02-29.
   - The rows for 2026-04-12 and 2026-04-11 show a roll to Monday.
   - No row or sentence mentions holidays as handled.

## If Copilot does something different

- **A generated test fails.** Check its literal date on a calendar. A wrong date in the test is the
  likelier cause; the code in `deadline_rules.py` is the reference. Fix the date, or replace the
  contents of `tests/test_deadline_steps.py` with the imports and the tests above
  `test_edge_case_deadlines` in `completed/tests/test_deadline_steps.py` (after step 5, with the
  whole completed file).
- **No test in `tests/test_deadline_steps.py` fails in step 3.** Its tests don't reach the Saturday
  branch. Ask Copilot to add a Saturday case with a literal date, or replace the file's contents with
  the imports and the tests above `test_edge_case_deadlines` in the completed file.
- **Copilot proposes holiday cases.** Leave them out. Holidays are outside this change.
- **The docstrings or README section describe behavior the code lacks.** Delete the sentence, or
  paste the same file from `completed/`.

## How it relates to the activity

[Activity 03](../../activities/03-test-the-service-with-pytest/README.md) uses these techniques on the
Case Law Research Service and adds two the demo doesn't show: measuring line and branch coverage to
find untested paths, and deciding from the documented rules whether a failing edge-case test or the
code is wrong. Students write their own prompts, judge the generated tests themselves, and find a
change to the parser that their tests miss. They expand the `parse_citation` docstring, check it
against their own test rows, add a row for each untested true claim, and write an application
programming interface ([API](#glossary)) section and a changelog entry instead of worked examples.

## Reference

- [Generating Unit Tests](../../docs/module-03-testing-documentation-and-github-com/01-generating-unit-tests.md)
- [Identifying Edge Cases and Improving Coverage](../../docs/module-03-testing-documentation-and-github-com/02-edge-cases-and-coverage.md)
- [Generating Code Comments and Project Documentation](../../docs/module-03-testing-documentation-and-github-com/03-code-comments-and-project-documentation.md)

## Glossary

- **API** (application programming interface): the set of operations a service offers to other programs, here its HTTP endpoints.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
