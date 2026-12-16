# Activity 03: Test the Service with pytest

**VS Code version** · [Copilot CLI version](README-CLI.md)

## Setup

Open this activity's `end` folder in Visual Studio Code ([VS Code](#glossary)) with **File > Open Folder**, and trust it when asked: `$HOME\copilot-class\activities\03-test-the-service-with-pytest\end` on Windows, or `~/copilot-class/activities/03-test-the-service-with-pytest/end` on macOS. Open a terminal with **Terminal > New Terminal**, so it starts in that folder, then create the virtual environment and install the packages, one command at a time.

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

## Objective

Use GitHub Copilot to raise the coverage of two modules, judge the tests it writes, decide from the
documented rules whether a failing test or the code is wrong, and document the result.

## Prerequisites

- The setup from [Your Lab Environment](../../docs/module-01-foundations-and-the-editor/14-your-lab-environment.md).
- [Generating Unit Tests](../../docs/module-03-testing-documentation-and-github-com/01-generating-unit-tests.md)
- [Identifying Edge Cases and Improving Coverage](../../docs/module-03-testing-documentation-and-github-com/02-edge-cases-and-coverage.md)
- [Generating Code Comments and Project Documentation](../../docs/module-03-testing-documentation-and-github-com/03-code-comments-and-project-documentation.md)

## Skills Practiced

- Measuring line and branch coverage and reading the missing lines.
- Prompting for parametrized tests that follow the project's conventions.
- Judging a generated test by what it asserts and whether it could fail.
- Deciding, from the documented rule, whether a failing test or the code is wrong.
- Expanding a docstring and generating an application programming interface ([API](#glossary)) section and a changelog entry, then checking them against the code.

## Instructions

Do this work in this activity's `end` folder, open in Visual Studio Code ([VS Code](#glossary)). It holds the Case Law Research Service as the team has it. `solution/` shows one good answer: the same folder at the end of this activity. Copilot's output varies, so compare what it covers, not how it's written.

### Task 1: Measure coverage

1. In the terminal from [Setup](#setup), run the tests:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

2. Measure line and branch coverage:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q --cov=caselaw --cov-branch --cov-report=term-missing
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q --cov=caselaw --cov-branch --cov-report=term-missing
   ```

3. Create `notes/03-test-the-service-with-pytest.md` with **New File** in the Explorer (it creates the folder), and record the `Cover` and `Missing` values for `domain/citations.py` and `services/citator_rules.py`.

**Expected:**
- `42 passed`.
- Both modules are above 85% and list a few missing lines.

### Task 2: Generate parser tests and judge them

1. Open `tests/test_citations.py` and put the cursor at its end. Press **Ctrl+I** and write a prompt for parametrized tests of `parse_citation` with these parts: the file under test (type `#` in the inline chat box and pick `src/caselaw/domain/citations.py`), the style of the tests above it, valid citations for every reporter in `REPORTERS`, spacing variants of one citation, the invalid cases (unknown reporter, wrong capitalization, a volume or page of zero or less, text that isn't a citation), what each test asserts, and a limit on what Copilot may change.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Add parametrized pytest tests for parse_citation in src/caselaw/domain/citations.py at the end of this file, in the style of the tests above. Cover one valid citation for every reporter in REPORTERS; spacing variants of one citation such as 41 Wm.App.3d 212 and 41  Wm . App.  3d 212; and invalid input: an unknown reporter, wrong capitalization of a reporter, a volume or page of zero or less, a missing part, and text that isn't a citation. For valid input assert the complete Citation; for invalid input assert InvalidCitation. Don't change the existing tests and don't add dependencies.
   ```

   </details>

2. Read the diff before you choose **Keep**. For each new test, answer three questions: does it assert a specific value, would it fail if the parser were wrong, and does an existing test already cover it? Fix a weak test, and delete one that adds nothing. In your notes, record each test that fails a question, and which one.
3. Find a change that makes `parse_citation` accept input it should reject and that none of your tests catch. Run the tests to confirm it survives:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

   Add the row that catches it, record both in your notes, and undo the change.

**Expected:**
- Copilot's tests cover every reporter and the invalid cases. Check a failing one against the `parse_citation` docstring, then correct or delete it.
- A test that checks only `isinstance`, `is not None`, or `pytest.raises(Exception)` is weak; narrow it to the value or `InvalidCitation`.
- With the change, a row fails; without it, all pass.

<details>
<summary>Hint: a change to try</summary>

`_PARTS.fullmatch` must match the whole text; `_PARTS.match` only its start. Change `parse_citation` to call `_PARTS.match`, then test a citation followed by text, such as `191 Wm. 77 extra`. If a row already fails, record that row.

</details>

<details>
<summary>Hint: Copilot wrote the tests elsewhere or in another style</summary>

Choose **Undo** in the inline chat, or press **Ctrl+Z**. Send the prompt again from the end of `tests/test_citations.py`, naming the tests above the cursor as the style to follow.

</details>

### Task 3: Find edge cases in the citator rules

1. Open the Chat view in **Ask** and attach `src/caselaw/services/citator_rules.py`, `docs/ARCHITECTURE.md`, and `tests/support.py` (type `#` in the chat box and pick each one). Ask for a table of edge cases for `signal_for`, each with the treatments, the court levels, and the expected signal. State that the expected signals come from the documented rules, not from the code.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Using the rules documented in the docstring of src/caselaw/services/citator_rules.py and the signal table in docs/ARCHITECTURE.md, list the edge cases a test of signal_for should cover. Give a table with the treatments (using the view helper in tests/support.py), the citing and cited court levels, and the expected signal. Take each expected signal from the documented rules, not from what the code does. Cover rule order when a case is both followed and criticized, a case distinguished once, twice by the same citing case, and twice by different citing cases, overrulings by courts of different levels, and no treatments.
   ```

   </details>

2. Check the table against the documentation and remove or correct any row you can't trace to a documented rule. Then ask for one parametrized test file from the remaining rows and insert it as a new `tests/test_citator_edge_cases.py`.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Write tests/test_citator_edge_cases.py for the rows above, using pytest.mark.parametrize and the view helper from tests/support.py. Assert the signal name, and the case_ids where the table gives them. Don't import anything from the repositories or the API.
   ```

   </details>

3. Run all the tests:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

4. For every failure, decide whether the test or the code is wrong. Compare the test's expected value with the rule it exercises in the module docstring and the `docs/ARCHITECTURE.md` signal table. Write your decision, with the rule you cited, in your notes.
5. If the code is wrong, select the rule function that returned the wrong signal (listed in rule order in `DEFAULT_RULES`) and press **Ctrl+I**. Describe the documented behavior in the prompt, **Keep** the change, and run the tests again. If the test is wrong, correct it.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Change this function so it implements its rule, rule <N> in the module docstring, exactly as the module docstring documents it. Don't change any other rule.
   ```

   </details>

6. Run the coverage command again and record the numbers for the two modules. If a line is still missing, read the code there and add a test that reaches it.

**Expected:**
- At least one new test fails on the first run. If none fails, add a row for each combination of treatment and court levels the docstring's five rules name, and run the tests again.
- Your notes name the failing tests, the documented rule that decides each, and whether you changed the test or the code.
- After the fix every test passes, and both modules reach 100% line and branch coverage.

<details>
<summary>Hint: the code block has no insert action</summary>

Create the file in the Explorer, paste the code block in, and save it.

</details>

<details>
<summary>Hint: Copilot says the test is wrong</summary>

Copilot often adjusts a test to match the code. The documentation is the specification: if the module docstring and the signal table agree with your expected value, the code is wrong. Steer Copilot with the rule's number and the sentence you read.

</details>

<details>
<summary>Hint: a line no treatment reaches</summary>

The last line of `signal_for` runs only when no rule applies; `signal_for` takes a `rules` argument.

</details>

### Task 4: Document the changes

1. Open `src/caselaw/domain/citations.py`, select `parse_citation`, and press **Ctrl+I**. Ask Copilot to expand its docstring, keeping the existing sentences, to state what input it accepts (the spacing it tolerates, the capitalization it requires), what it returns, and when it raises.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Expand the docstring of parse_citation. Keep its existing sentences, and add what input it accepts, including the spacing it tolerates and the capitalization it requires, what it returns, and when it raises InvalidCitation. Describe only what the code does.
   ```

   </details>

   **Keep** it, then check it against your Task 2 rows, the parser-change row included:
   - Decide whether to state each rejected input it omits.
   - Add a row for each untested true claim.
   - Delete any claim the code doesn't support.

2. In **Ask**, attach the `src/caselaw/api` and `src/caselaw/services` folders, `src/caselaw/domain/errors.py`, `README.md`, and `CHANGELOG.md`. Ask for an API section in the README's structure that lists every endpoint with its purpose and error codes, and for a changelog entry under `[Unreleased]` in `CHANGELOG.md`'s format. Insert or paste both. Compare the endpoints with the router decorators and the error codes with `domain/errors.py` and `services/treatment_rules.py`, and correct anything Copilot invented.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Using the routers in src/caselaw/api, the services in src/caselaw/services, and the errors in src/caselaw/domain/errors.py, write an API section for README.md that lists every endpoint with its purpose and the error codes it can return, in the style of the README. Then write an entry for the Unreleased section of CHANGELOG.md in Keep a Changelog format, covering the code fix and the new tests. List only what the code does.
   ```

   </details>

3. Add one line to your notes about what you corrected in Copilot's text.

**Expected:**
- The docstring matches the code, and a row in `tests/test_citations.py` backs each claim about accepted or rejected input.
- The README lists every endpoint the routers define and no others. Its error codes are `court_not_found`, `case_not_found`, `invalid_search`, `validation_error`, `self_citation`, `citing_case_predates_cited_case`, and `pinpoint_before_first_page`, each on the endpoints that return it.
- The changelog entry names the fix to the citator rules.

### Optional Task: Raise coverage with Agent (agent mode)

Do this task if your organization enables agent mode. It adds work that `solution/` doesn't contain.

1. Open the Chat view in **Agent** with **Manual permissions**. Ask it to raise the coverage of `api/errors.py` and `api/health.py` with tests in a new `tests/test_api_errors.py`, to run the coverage command, and to stop after one round.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Add tests in tests/test_api_errors.py that cover the lines of src/caselaw/api/errors.py and src/caselaw/api/health.py that the coverage report lists as missing. Use the client fixture from tests/conftest.py. Run .venv\Scripts\python -m pytest -q --cov=caselaw --cov-branch --cov-report=term-missing, report the new numbers for the two files, and stop. Don't change anything under src/.
   ```

   </details>

2. Read each terminal command before you approve it. Skip a command that edits files or installs packages.
3. Review the new tests with the three questions from Task 2.

**Expected:**
- Copilot runs only pytest commands; anything else you skipped.
- The two modules rise to full coverage, and no file under `src/` changed.

When you're done, email your instructor.

## Requirements

- [ ] `tests/test_citations.py` covers every reporter, the spacing variants, and the invalid cases, and `domain/citations.py` has 100% line and branch coverage.
- [ ] `tests/test_citator_edge_cases.py` exists, and every expected value in it traces to a documented rule.
- [ ] The citator rules match the documentation, and all tests pass.
- [ ] `parse_citation`'s docstring states the input it accepts, what it returns, and when it raises `InvalidCitation`; the README has an API section, and `CHANGELOG.md` has an entry.
- [ ] `notes/03-test-the-service-with-pytest.md` holds the before and after coverage, the tests that failed a question and why, the parser change your tests missed and its row, your decision on each failing test, and what you corrected in Copilot's text.

## Reference

- One good answer: [solution/](solution/)
- [Module 3 chapters](../../docs/module-03-testing-documentation-and-github-com/)
- Worked example: [Demo 03](../../demos/03-tests-and-docs/)
- [pytest documentation](https://docs.pytest.org/en/stable/how-to/parametrize.html) and [pytest-cov documentation](https://pytest-cov.readthedocs.io/en/latest/config.html)

## Glossary

- **API** (application programming interface): the set of operations a service offers to other programs, here its HTTP endpoints.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
