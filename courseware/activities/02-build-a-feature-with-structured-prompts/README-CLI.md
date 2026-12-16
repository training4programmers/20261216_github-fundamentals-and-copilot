# Activity 02: Build a Feature with Structured Prompts

[VS Code version](README.md) · **Copilot CLI version**

## Setup

Open this activity's `end` folder in Visual Studio Code ([VS Code](#glossary)) with **File > Open Folder**, and trust it when asked: `$HOME\copilot-class\activities\02-build-a-feature-with-structured-prompts\end` on Windows, or `~/copilot-class/activities/02-build-a-feature-with-structured-prompts/end` on macOS. Open a terminal with **Terminal > New Terminal**, so it starts in that folder, then create the virtual environment and install the packages, one command at a time.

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

Add a citation-formatting endpoint to the Case Law Research Service: compare a one-line prompt with a structured prompt that carries examples, correct the result, and compare two models.

## Prerequisites

- Demo 02 ([Structured Prompts](../../demos/02-structured-prompts/)) seen.
- The Python environment from [Your Lab Environment](../../docs/module-01-foundations-and-the-editor/14-your-lab-environment.md).
- The [Module 2 chapters](../../docs/module-02-prompt-engineering-and-context/).
- The GitHub Copilot command-line interface ([CLI](#glossary)), installed from the Student Machine Setup sheet, and your organization's **Copilot CLI** policy enabled. If either is missing, do the [VS Code version](README.md).

## Skills Practiced

- Writing a zero-shot prompt and judging what it guessed.
- Finding a change's constraints in the project's documents.
- Structuring a prompt with a goal, attached context, constraints, examples, and an output format.
- Steering a response with specific corrections, and restarting a drifting conversation.
- Choosing a model by correctness, speed, and cost.

## The team's citation examples

```markdown
# Citation style examples

Each example gives a case (title, citation, the court's citation abbreviation, year decided), a request, and the exact result.

## Example 1: full, no pin, supreme court (the reporter names the court, so the parenthetical holds only the year)

- Case: Dunmore Holdings v. Tavish Property Group, 191 Wm. 77, court abbreviation Wm., decided 2020
- Request: style=full
- Result: Dunmore Holdings v. Tavish Property Group, 191 Wm. 77 (2020)

## Example 2: full, with a pin

- Case: Dunmore Holdings v. Tavish Property Group, 191 Wm. 77, court abbreviation Wm., decided 2020
- Request: style=full, pin=80
- Result: Dunmore Holdings v. Tavish Property Group, 191 Wm. 77, 80 (2020)

## Example 3: full, court of appeals (the parenthetical holds the court abbreviation and the year)

- Case: Harlow v. Brandt Logistics Co., 41 Wm. App. 3d 212, court abbreviation Wm. Ct. App., decided 2023
- Request: style=full, pin=215
- Result: Harlow v. Brandt Logistics Co., 41 Wm. App. 3d 212, 215 (Wm. Ct. App. 2023)

## Example 4: full, Calder supreme court

- Case: Brennock v. Salt Marsh Cooperative, 97 Cald. 15, court abbreviation Cald., decided 2025
- Request: style=full, pin=18
- Result: Brennock v. Salt Marsh Cooperative, 97 Cald. 15, 18 (2025)

## Example 5: short

- Case: Okafor v. Westmark Department of Labor, 195 Wm. 301, court abbreviation Wm., decided 2022
- Request: style=short, pin=305
- Result: Okafor, 195 Wm. at 305

## Example 6: short, court of appeals

- Case: Fenwick Orchards v. Lathom County, 52 Wm. App. 3d 8, court abbreviation Wm. Ct. App., decided 2025
- Request: style=short, pin=11
- Result: Fenwick Orchards, 52 Wm. App. 3d at 11

## Example 7: a short citation without a pin is rejected

- Case: Okafor v. Westmark Department of Labor, 195 Wm. 301, court abbreviation Wm., decided 2022
- Request: style=short
- Result: status 422, code pinpoint_required

## Example 8: a pin before the case's first page is rejected

- Case: Okafor v. Westmark Department of Labor, 195 Wm. 301, court abbreviation Wm., decided 2022
- Request: style=full, pin=300
- Result: status 422, code pinpoint_before_first_page
```

## Instructions

Do this work in this activity's `end` folder, open in Visual Studio Code ([VS Code](#glossary)), with the Copilot command-line interface ([CLI](#glossary)) running in a VS Code terminal. It holds the Case Law Research Service as the team has it. `solution/` shows one good answer: the same folder at the end of this activity. Copilot's output varies, so compare what it covers, not how it's written.

The endpoint, `GET /cases/{case_id}/citation`, returns a case's citation in the team's style. Keep the session in manual approval. Review each edit request: **Yes** allows it once, and **No, and tell Copilot what to do differently** refuses it and lets you type the correction.

### Task 1: Send a zero-shot prompt

1. In the terminal from [Setup](#setup), run the tests:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

2. Open a second terminal with **Terminal > New Terminal** and start the CLI in it. Trust the folder, and sign in with `/login` if asked. Tests run in the first terminal, the CLI in the second.

   ```powershell
   copilot
   ```

3. Create `notes/02-build-a-feature-with-structured-prompts.md` with **New File** in the Explorer (it creates the folder). In the session, send a one-sentence request for the endpoint and its full and short styles, with no `@` mentions or examples, and say not to change files.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Add an endpoint to this service that returns a formatted citation for a case, in a full style or a short style. Answer in your reply and don't change any file.
   ```

   </details>

4. If it asks to edit a file, answer **No**. Under `## Task 1` in your notes, list what it guessed about the citation formats, the files it would change, and how it reports bad input. Mark each guess that the examples above or the decision records in `docs/adr/` contradict.

**Expected:**
- `42 passed` from the first run.
- At least three guesses listed. Typical ones: formatting code in the router, a court abbreviation on every citation, an optional page for the short form, and error responses that ignore architecture decision record ([ADR](#glossary)) 0002.
- The session can read the folder on its own. If the lines it prints show it read project files, list what it assumed instead; fewer than three guesses is fine then.

<details>
<summary>Hint: <code>copilot</code> isn't found, or the session won't start</summary>

If the command isn't found or the **Copilot CLI** policy is off, do the [VS Code version](README.md). For a sign-in prompt, run `/login` and finish in the browser. If you answered **No** to the folder trust, exit and run `copilot` again.

</details>

### Task 2: Write a structured prompt with examples

1. Find this change's constraints in `docs/ARCHITECTURE.md`, ADRs 0001 and 0002 in `docs/adr/`, `tests/test_conventions.py`, and `dependency-policy.toml`. Under `## Task 2` in your notes, list each one with its source file.
2. Run `/new` for a conversation that holds none of Task 1. Write a prompt for the two formatters, their error classes, and their tests, in five parts:
   - **Goal:** what each formatter returns. The endpoint comes in Task 3.
   - **Context:** `@` mentions of `src/caselaw/domain/citations.py`, `src/caselaw/domain/errors.py`, and ADRs 0001 and 0002. **Tab** completes a path.
   - **Constraints:** your list from step 1.
   - **Examples:** pasted from *The team's citation examples* above (also `assets/citation-examples.md`).
   - **Output format:** edit one file at a time, put the tests in `tests/test_case_citation.py`, and run no command.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Goal: add format_full_citation and format_short_citation to domain/citations.py, the error classes they raise, and tests for them in tests/test_case_citation.py. The endpoint comes later.
   Context: @src/caselaw/domain/citations.py, @src/caselaw/domain/errors.py, @docs/adr/0001-canonical-citations.md, and @docs/adr/0002-problem-details-for-errors.md.
   Constraints: both formatters go in domain/citations.py and take plain values (title, Citation, court abbreviation, year, pin). The errors are CaselawError subclasses in domain/errors.py with the codes pinpoint_required and pinpoint_before_first_page, both 422. No other module imports re, and no dependency is added.
   Examples: the examples below are the exact expected results.
   (paste the team's examples here)
   Output format: edit one file at a time, put the tests in tests/test_case_citation.py, don't repeat unchanged code, and run no command. List the files you changed.
   ```

   </details>

3. Read each edit request. Where one rewrites a whole file, answer **No, and tell Copilot what to do differently**: keep only the new functions and classes.
4. Run the tests in the first terminal:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

   Under `## Task 2`, note which Task 1 guesses the structured answer no longer makes.

**Expected:**
- Your constraints include, with their sources:
  - only `domain/citations.py` formats citations (ADR 0001) or imports `re` (ADR 0001, `tests/test_conventions.py`);
  - `api/errors.py` builds every error response, and routers build none (ADR 0002);
  - `api/` holds no rules (`docs/ARCHITECTURE.md`);
  - no unapproved package (`dependency-policy.toml`).
- The formatters in `domain/citations.py`, the two error classes in `domain/errors.py`, and `tests/test_case_citation.py`.
- Fewer contradicted guesses than in Task 1. Some examples can still fail on the first run.
- Refuse any edit that adds `re` outside `domain/citations.py` or changes an existing test.

<details>
<summary>Hint: an edit you declined or a change you want undone</summary>

To undo a turn that already changed files, run `/rewind`, pick the turn, and choose **Conversation + files**. A rewind removes the later turns.

</details>

### Task 3: Add the endpoint, then iterate until the examples pass

1. In the same session, send a follow-up for the endpoint, naming `@src/caselaw/services/case_service.py`, `@src/caselaw/api/cases.py`, and `@src/caselaw/schemas.py`: a service method that calls the formatters, a response schema, the route, and endpoint tests. Answer each edit request as in Task 2, and run the tests.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Now add GET /cases/{case_id}/citation with the query parameters style (full or short, default full) and pin (a page number). It returns {"case_id", "style", "citation"}. A CaseService method loads the case and its court and calls the formatters. The route holds no formatting and builds no error body. An unknown style is a 422, and an unknown case is the existing 404 case_not_found. Add endpoint tests to tests/test_case_citation.py for Examples 1 and 7 and an unknown case. Files: @src/caselaw/services/case_service.py, @src/caselaw/api/cases.py, and @src/caselaw/schemas.py. Run no command.
   ```

   </details>

2. For each failing test, send a follow-up naming the example, what the test got, and what it requires. Keep each follow-up to one correction, apply it, and rerun the tests.

   <details>
   <summary>Possible prompt</summary>

   ```text
   test_full_citation_formatter fails for Example 4: it returns "Brennock v. Salt Marsh Cooperative, 97 Cald. 15, 18 (Cald. 2025)", and the example requires "(2025)". When the reporter is the court's own abbreviation, the parenthetical holds only the year. Fix only that rule in the formatter.
   ```

   </details>

3. Take CASE-1017 from `src/caselaw/seed.py`, a Calder Court of Appeals case that no example shows (its court's abbreviation is in `SEED_COURTS` in the same file). Work out the full citation the examples' rule gives it, add it as a test with a prompt, and steer with a follow-up if the formatter disagrees.

   <details>
   <summary>Possible prompt</summary>

   ```text
   In @tests/test_case_citation.py, add a case to the full-citation test for CASE-1017 from @src/caselaw/seed.py, with no pin: (its title, citation, court abbreviation, and year), expected (the citation you worked out).
   ```

   </details>

4. Under `## Task 3`, write the corrections you sent and whether a new conversation was needed.

**Expected:**
- All tests pass, `tests/test_conventions.py` included: 59 in `solution/`, 17 of them in `tests/test_case_citation.py`.
- CASE-1017's full citation is `Ashgrove v. Penrose Hauling Ltd., 17 Cald. App. 2d 340 (Cald. Ct. App. 2020)`, because its reporter isn't the court's abbreviation.
- Failing examples are fixed in the code, and a test changes only when its expected value contradicts the examples.
- Refuse a route that formats the citation or builds an error body.

<details>
<summary>Hint: the conversation drifts</summary>

When a follow-up rewrites a test to match the code, answer **No, and tell Copilot what to do differently** with "The tests are correct; change only the implementation." When it changes a file you didn't name or repeats an earlier mistake, run `/new`, send the Task 2 prompt with the correction added as a constraint, and name the current files with `@` mentions.

</details>

### Task 4: Choose a model for the task

1. Run `/new`, then `/model` and pick a fast, low-cost model. If it doesn't offer both tiers, compare any two models.
2. Send a prompt with no `@` mentions: paste the `Citation` class from `src/caselaw/domain/citations.py` and Examples 5 to 8, ask for only `format_short_citation` with its pinpoint checks, and tell Copilot to use only what's in the prompt. Don't apply the answer. Run `/usage` and note what it shows.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Write only format_short_citation for domain/citations.py from Examples 5 to 7 below, including the pinpoint checks. Example 8 shows that a pin before the case's first page is rejected in every style. Use only what's in this prompt, read no files, and change no file. Return the function and nothing else.
   (paste the Citation class from src/caselaw/domain/citations.py here)
   (paste Examples 5 to 8 here)
   ```

   </details>

3. Run `/new`, then `/model` and pick a reasoning model. Send the same prompt, then run `/usage` again.
4. Under `## Task 4`, compare the two answers on correctness against the examples, time to answer, and cost (the credits `/usage` shows, or the cost tier `/model` lists). Record which model you'd use for this task and which for a change across several layers.

**Expected:**
- If the session read `citations.py`, its answer may copy your function: ask again after `/new`.
- Your notes say whether each answer matches Examples 5 to 8, or which check it misses: the pin, the first page, or the first party.
- The reasoning model is slower and costs more per request.

When you're done, email your instructor.

## Requirements

- [ ] The tests pass in `end` (`.venv\Scripts\python -m pytest -q`, or `.venv/bin/python -m pytest -q` on macOS).
- [ ] `GET /cases/{case_id}/citation` returns the case id, the style, and the citation, with `full` as the default style.
- [ ] Both formatters are in `src/caselaw/domain/citations.py`.
- [ ] A short citation without `pin` and a `pin` before the first page are 422, with the codes `pinpoint_required` and `pinpoint_before_first_page`.
- [ ] An unknown `style` is 422.
- [ ] `tests/test_case_citation.py` covers every example.
- [ ] `notes/02-build-a-feature-with-structured-prompts.md` has a section for each of Tasks 1 to 4.

## Reference

- Demo 02: [Structured Prompts](../../demos/02-structured-prompts/)
- [Principles of an Effective Prompt](../../docs/module-02-prompt-engineering-and-context/01-principles-of-an-effective-prompt.md)
- [Zero-Shot and Few-Shot Prompting](../../docs/module-02-prompt-engineering-and-context/02-zero-shot-and-few-shot-prompting.md)
- [Supplying and Managing Context](../../docs/module-02-prompt-engineering-and-context/03-supplying-and-managing-context.md)
- [Iterating on a Response](../../docs/module-02-prompt-engineering-and-context/04-iterating-on-a-response.md)
- [Choosing a Model for the Task](../../docs/module-02-prompt-engineering-and-context/05-choosing-a-model.md)
- [Interactive Sessions and Common Commands](../../docs/module-04-cli-customization-and-team-management/02-interactive-sessions-and-commands.md)
- The service's `docs/adr/` and `docs/ARCHITECTURE.md`, in `end`.

## Glossary

- **ADR** (architecture decision record): a short document that records one design decision, its context, and its consequences.
- **CLI** (command-line interface): a program used by typing commands in a terminal, such as the GitHub Copilot CLI (`copilot`).
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
