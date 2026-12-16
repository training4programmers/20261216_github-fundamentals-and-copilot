# Activity 01: Explore and Extend the Service

**VS Code version** · [Copilot CLI version](README-CLI.md)

## Setup

Open this activity's `end` folder in Visual Studio Code ([VS Code](#glossary)) with **File > Open Folder**, and trust it when asked: `$HOME\copilot-class\activities\01-explore-and-extend-the-service\end` on Windows, or `~/copilot-class/activities/01-explore-and-extend-the-service/end` on macOS. Open a terminal with **Terminal > New Terminal**, so it starts in that folder, then create the virtual environment and install the packages, one command at a time.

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

Use Copilot in the editor to understand an unfamiliar service, check its answers against the code,
fix a reported bug, and add an endpoint that follows the project's layers.

## Prerequisites

- Visual Studio Code ([VS Code](#glossary)) 1.150 or later with the Python extension, signed in with your company GitHub account.
- Python 3.11 or later, and the class files extracted to `$HOME\copilot-class`.
- Read the editor chapters of [Module 1](../../docs/module-01-foundations-and-the-editor/), starting with [Your Lab Environment](../../docs/module-01-foundations-and-the-editor/14-your-lab-environment.md).

## Skills Practiced

- Asking Copilot about code with the right files attached, and verifying the answer.
- Accepting, editing, and rejecting inline suggestions and next edit suggestions ([NES](#glossary)).
- Making a targeted fix and writing a regression test with inline chat.
- Extending a layered service without breaking its architecture decision records ([ADRs](#glossary)).

## The bug report

> I searched for first-quarter 2024 cases about a data broker: terms `broker`, decided from 2024-01-01 to 2024-03-31. The search returned nothing, but CASE-1009 is a data-broker decision from 31 March 2024. The documentation says the end date is included.

## Instructions

Do this work in this activity's `end` folder, open in Visual Studio Code ([VS Code](#glossary)). It holds the Case Law Research Service as the team has it. `solution/` shows one good answer: the same folder at the end of this activity. Copilot's output varies, so compare what it covers, not how it's written.

### Task 1: Check your tools

1. In the terminal from [Setup](#setup), run the tests:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

2. Check that the **Accounts** menu shows your company account, and the Chat view's **Session Target** is **Copilot**, its agent picker **Ask**, and its model picker **Auto**, **Copilot Fusion**, or an approved model.
3. Create `notes/01-explore-and-extend-the-service.md` with **New File** in the Explorer (it creates the folder) and add headings **Task 2**, **Task 3**, and **Task 4**.
4. Start the service in a second terminal, and open <http://127.0.0.1:8000/docs>:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m fastapi dev src/caselaw/main.py
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m fastapi dev src/caselaw/main.py
   ```

**Expected:**
- `42 passed`.
- The Copilot icon at the right of the status bar shows no sign-in or error state.
- `/docs` lists the courts, cases, and treatments endpoints. The running service reloads on save.

<details>
<summary>Hint: port 8000 is in use</summary>

Stop the other program, or add `--port 8001` to the command and use port 8001 in the URLs.

</details>

### Task 2: Ask how a search flows, and verify

1. In **Ask**, attach these files (type `#` and pick each one, or use **Add Context**): `src/caselaw/api/cases.py`, `src/caselaw/services/search.py`, `src/caselaw/repositories/cases.py`, and `src/caselaw/domain/queries.py`.
2. Ask how `GET /cases` turns its query parameters into a database query, step by step, citing the file and lines for each step.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Explain how GET /cases turns its query parameters into a database query, step by step. For each step name the file, function, and line numbers. Cover where the parameters are validated, where the filters are built, and where paging and the total are applied.
   ```

   </details>

3. Open the lines Copilot cites for two of its claims and confirm them. Expand **Completed *n* steps** to see which files it read.
4. Attach `docs/ARCHITECTURE.md` and `README.md`, and ask what the documentation promises about `decided_from` and `decided_to`, and where.

   <details>
   <summary>Possible prompt</summary>

   ```text
   What does the service's documentation, including docs/ARCHITECTURE.md and README.md, promise about decided_from and decided_to? Name each file and line that says so.
   ```

   </details>

5. Write what you verified, and anything you corrected, under **Task 2** in your notes.

**Expected:**
- **Good:** the answer follows the route in `api/cases.py` to `search_cases` in `services/search.py`, then to `search` and `_conditions` in `repositories/cases.py`.
- Its line numbers can be off by a few, so correct your notes from the file.
- The documentation answer names at least two places, such as the parameter descriptions in `api/cases.py` and `docs/ARCHITECTURE.md`.

<details>
<summary>Hint: Copilot answers from general knowledge and cites no files</summary>

Attach the files again, and ask Copilot to name the files it used.

</details>

### Task 3: Reproduce and fix the reported bug

1. In `/docs`, open `GET /cases`, choose **Try it out**, and search with `terms=broker`, `decided_from=2024-01-01`, and `decided_to=2024-03-31`. Confirm it finds nothing.
2. In a new **Ask** chat, attach `docs/ARCHITECTURE.md` and the files your Task 2 notes say apply the date filters. Give Copilot the bug report and ask which file and line cause it. Check that line.

   <details>
   <summary>Possible prompt</summary>

   ```text
   A search with terms=broker, decided_from=2024-01-01, and decided_to=2024-03-31 returns nothing, but CASE-1009 was decided on 2024-03-31. docs/ARCHITECTURE.md says both dates are inclusive. Which file and line cause this? Explain why, and show the smallest change that matches the documented behavior.
   ```

   </details>

3. Create `tests/test_search_dates.py`, open `tests/test_cases_api.py` and `tests/support.py` in tabs, and use inline chat (**Ctrl+I**) to write two regression tests: the reported search returns CASE-1009, and a search ending the day before returns nothing.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Write pytest tests in the style of tests/test_cases_api.py, using the client fixture from tests/conftest.py and case_ids from tests/support.py. Test 1: a search with terms=broker, decided_from=2024-01-01, and decided_to=2024-03-31 returns only CASE-1009. Test 2: the same search with decided_to=2024-03-30 returns a total of 0.
   ```

   </details>

4. Run the tests and confirm the first new one fails:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

5. Select the line Copilot identified, press **Ctrl+I**, and ask for the change that makes the end date inclusive. Review the diff, then choose **Keep**.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Change this comparison so a case decided on decided_to is included. Change nothing else.
   ```

   </details>

6. Run the tests again, then repeat the search in `/docs`.
7. Write the cause and the fix under **Task 3** in your notes.

**Expected:**
- Before the fix, one new test fails because CASE-1009 is missing. After it, 44 or more tests pass (the `solution` folder has 45), and the `/docs` search returns CASE-1009.
- **Good:** the change is one operator in `repositories/cases.py`, and no other file changes.
- If Copilot changes the application programming interface ([API](#glossary)) description or the documentation to call the end date exclusive, choose **Undo** and ask for the code change: the documentation is the requirement.

<details>
<summary>Hint: Copilot blames the router or the service</summary>

Attach the file your Task 2 notes say applies the date filters, and ask again for the line comparing `decided_to`.

</details>

<details>
<summary>Hint: inline chat writes something unrelated</summary>

Choose **Undo**, name the helpers from `tests/support.py` in your prompt, and ask again.

</details>

### Task 4: Add an endpoint for one court's cases

The team wants `GET /courts/{court_id}/cases`: one court's cases, newest first, paged like `GET /cases` (`items`, `limit`, `offset`, `total`). An unknown court is a 404 with code `court_not_found`.

1. `get_court` in `src/caselaw/api/courts.py` looks up the court in the route, but `docs/ARCHITECTURE.md` says `api/` turns Hypertext Transfer Protocol ([HTTP](#glossary)) into service calls and holds no rules. Decide which layer checks the court, and note why under **Task 4**. Then, below `get_court`, type this decorator, press **Enter**, and pause:

   ```text
   @router.get("/{court_id}/cases", response_model=CasePage)
   ```

   Accept ghost text with **Tab**, or a word at a time with **Ctrl+Right**. A next edit suggestion may offer the `CasePage` import: **Tab** goes to it, and **Tab** again accepts it.
2. In the layer you chose, use inline chat to add the function the route calls: it checks that the court exists, then reuses `search_cases`.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Add search_court_cases(session, settings, court_id, limit, offset) below search_cases. If courts_repo.get returns None, raise CourtNotFound with the message "No court with id <court_id>." Otherwise return search_cases with a CaseQuery that has only court_id, limit, and offset set. Add the imports it needs.
   ```

   </details>

3. With `api/cases.py` open in a tab, select your route and use inline chat to finish it like `search`, calling `search_court_cases` and adding the imports.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Finish this route the way search in src/caselaw/api/cases.py does. Take court_id, the session and settings dependencies (SessionDep, SettingsDep), and limit and offset with the same Query declarations and defaults as search. Call search_court_cases(session, settings, court_id, limit, offset) and return a CasePage built from its result, as search does. Add the imports it needs.
   ```

   </details>

4. In `/docs`, try `/courts/CD-SUP/cases` and an unknown court such as `XX-NONE`.
5. Create `tests/test_court_cases_api.py` and use inline chat to write tests from what you saw in `/docs`: the order and total for `CD-SUP`, and the 404 with its code.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Write pytest tests in the style of tests/test_courts_api.py and tests/test_cases_api.py for GET /courts/{court_id}/cases. Use the client fixture from tests/conftest.py and case_ids from tests/support.py. Cover the cases of CD-SUP in newest-first order with the total, and an unknown court returning 404 with code court_not_found.
   ```

   </details>

6. Run the tests, then note under **Task 4** anything Copilot got wrong.

**Expected:**
- The court check is in `services/search.py`, because `api/` holds no rules.
- The response for `CD-SUP` lists `CASE-1010`, `CASE-1009`, `CASE-1008`, `CASE-1007` with `total` 4, and an unknown court returns 404 with `court_not_found`.
- The tests pass, and the total is 46 or more (the `solution` folder has 51).
- **Keep** or **Undo** by what the diff does: reject ids missing from `/docs` and edits to files the task doesn't name.

<details>
<summary>Hint: no ghost text appears</summary>

Select the Copilot icon in the status bar and check that inline suggestions are on for Python. Then type `def` or press `Alt+\`.

</details>

### Optional Task: Add filters with Plan and Agent (agent mode)

Do this task if your organization enables agent mode. It adds work that `solution/` doesn't contain.

1. Switch the Chat view to **Plan** and ask for a plan to add optional `topic`, `decided_from`, and `decided_to` filters to `GET /courts/{court_id}/cases`. Before you approve it, decide from `domain/queries.py` whether the plan needs to change `repositories/cases.py`.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Plan optional topic, decided_from, and decided_to filters for GET /courts/{court_id}/cases, using the filters of GET /cases in api/cases.py as the model. List the files you would change and why. Don't edit anything yet.
   ```

   </details>

2. Switch to **Agent** with **Manual permissions** and tell it to follow the plan. Read each terminal command before you allow it.
3. Read the whole diff, **Undo** changes to files the plan didn't name, and run the tests it wrote.

**Expected:**
- The diff touches the route, the service, and `tests/test_court_cases_api.py`, and the repository is unchanged, because `CaseQuery` already supports the filters.
- A `decided_from` after `decided_to` is a 422, as it is for `GET /cases`.

When you're done, email your instructor.

## Requirements

- [ ] `pytest` passes, including your regression and endpoint tests.
- [ ] A search with `decided_to=2024-03-31` returns CASE-1009, and the API documentation is unchanged.
- [ ] `GET /courts/CD-SUP/cases` returns four cases, newest first, with `total` 4.
- [ ] An unknown court returns 404 with `court_not_found`.
- [ ] Your notes cover Tasks 2, 3, and 4, including one thing you checked or corrected.

## Reference

- [Demo 01: Up and Running with Copilot](../../demos/01-up-and-running/)
- [Module 1 documentation chapters](../../docs/module-01-foundations-and-the-editor/)
- [GitHub Copilot in VS Code](https://code.visualstudio.com/docs/agents/overview)
- [Inline chat in VS Code](https://code.visualstudio.com/docs/chat/inline-chat)
- [Inline suggestions in VS Code](https://code.visualstudio.com/docs/editing/ai-powered-suggestions)

## Glossary

- **ADR** (architecture decision record): a short document that records one design decision, its context, and its consequences.
- **API** (application programming interface): the set of operations a service offers to other programs, here its HTTP endpoints.
- **HTTP** (Hypertext Transfer Protocol): the request and response protocol of the web.
- **NES** (next edit suggestions): Copilot's suggestions for the next edit to make, anywhere in the file, based on the edit you just made.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
