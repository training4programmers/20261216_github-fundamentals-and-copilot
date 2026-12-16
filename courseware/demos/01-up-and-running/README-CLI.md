# Demo 01: Up and Running with Copilot

[VS Code version](README.md) · **Copilot CLI version**

## Setup

Open this demo's `live` folder in Visual Studio Code ([VS Code](#glossary)) with **File > Open Folder**, and trust it when asked: `$HOME\copilot-class\demos\01-up-and-running\live` on Windows, or `~/copilot-class/demos/01-up-and-running/live` on macOS. Open a terminal with **Terminal > New Terminal**, so it starts in that folder, then create the virtual environment and install the packages, one command at a time.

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

The Copilot command-line interface ([CLI](#glossary)) works from a terminal session in the project folder. The trail adds a `days_remaining` field and a `GET /deadlines/overdue` endpoint to the Court Docket Service, with a refactor and a planted bug between them.

- **Check what you're running.** The account, the model, and the permission mode decide which model answers and what Copilot may do without asking.
- **Ask with context.** An `@path` mention puts a file in the prompt, and a good answer cites the lines it used.
- **Edits from a prompt.** Copilot proposes each edit in an approval prompt that shows the change, and the file stays as it is until you choose **Yes** or **No, and tell Copilot what to do differently**.
- **Debug from a failing test.** The traceback and the code under test give Copilot what it needs to find the cause.
- **Plan, then implement.** Plan mode lists the files a change touches before anything is edited. With manual approval, each edit and each command that isn't read-only waits for your answer.

## Before the demo

Visual Studio Code ([VS Code](#glossary)) has `live` open: the Court Docket Service as the team has it, with its `.venv` set up. One terminal is for the lab commands, and a second is running `copilot` in `live`:

```powershell
copilot
```

## Demo trail

1. **What you're running.** In the second terminal, run each command:

   ```text
   /model
   ```

   ```text
   /permissions
   ```

   **Good:**
   - `/model` shows **Auto**, or **Copilot Fusion** where it takes Auto's place, and the organization's models.
   - `/permissions` shows manual approval.

2. **Ask: explain a deadline.** Interactive mode, Auto or a balanced model:

   ```text
   A motion is served on Saturday 2026-04-11. Using @src/dockets/services/deadline_rules.py and @src/dockets/config.py, tell me which deadline the service creates, its due date, and the rule that computed it. Explain each step in the order the code applies it, and cite the file and line for each claim. Don't change any files.
   ```

   **Good:**
   - The deadline is `opposition_due` on Monday 2026-04-27, from the rule `opposition-14d` in `default_deadline_rules`.
   - The steps are in order: `compute_deadline` finds the rule, `count_days` reaches Saturday 2026-04-25, and `roll_past_weekend` moves it two days.
   - Each claim cites a file and line, and the session shows the two files it read.
   - No approval prompt asks to edit a file.

3. **Edit: add a field.** Interactive mode, Auto or a balanced model:

   ```text
   In @src/dockets/schemas.py, add the field days_remaining: int to UpcomingDeadlineOut under caption, with the comment "Calendar days from today to `due_on`: 0 when due today, negative when past due." above it. In @src/dockets/api/deadlines.py, in upcoming_deadlines, add today = service.today() above the return, and pass days_remaining=(deadline.due_on - today).days to UpcomingDeadlineOut. Change nothing else.
   ```

   **Good:**
   - Each approval prompt shows one small diff: the comment and the field, then the `today` line and the new argument. Choose **Yes** for each.
   - The field is `int`, and the argument uses the `today` just defined.

4. **Edit: update the expected values.** Interactive mode, Auto or a balanced model:

   ```text
   In @tests/test_upcoming_deadlines.py, in test_the_window_includes_today_and_its_last_day, add d["days_remaining"] to the tuple in the list comprehension, and update the expected tuples to match. Change nothing else.
   ```

   Choose **Yes** on the diff, then run the tests in the first terminal:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

   **Good:**
   - The tuples become `("MAT-1001", "2026-04-07", 0)` and `("MAT-1002", "2026-04-17", 10)`.
   - 35 tests pass.

5. **Edit: refactor.** Interactive mode, Auto or a balanced model:

   ```text
   In @src/dockets/services/docket_service.py, move the two date checks in record_entry (from `if request.filed_on < matter.opened_on:` through the second `raise`) into a private static method named _check_entry_dates(matter, request) on this class, and call it from record_entry. Keep the error codes, titles, and messages exactly as they are. Change nothing else.
   ```

   Choose **Yes** on the diff, then run the tests.

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

   **Good:**
   - The diff adds one method with both checks and replaces them in `record_entry` with one call, `self._check_entry_dates(matter, request)`.
   - The messages are unchanged, and 35 tests pass.

6. **Debug from a failing test.** In VS Code, open `src/dockets/services/deadline_rules.py`. In `roll_past_weekend`, change the Sunday branch to add two days:

   ```python
           return day + timedelta(days=2)
   ```

   Run the tests:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

   Copy the failure and paste it under this prompt in the session. Interactive mode, Auto or a balanced model:

   ```text
   This test fails after my edit. The traceback is pasted below. Using @src/dockets/services/deadline_rules.py, explain the cause and give the smallest fix. Don't change any files.
   ```

   Then send:

   ```text
   Apply that fix.
   ```

   Choose **Yes** on the diff, then run the tests again.

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

   **Good:**
   - One test fails: `test_a_sunday_result_moves_to_monday`, with `2026-04-21` where `2026-04-20` is expected.
   - The cause named is the Sunday branch adding two days instead of one, and the fix restores `timedelta(days=1)`.
   - After the fix, 35 tests pass.

7. **Plan: an overdue endpoint.** Run `/model` and choose a reasoning model, then press **Shift+Tab** until the session is in plan mode:

   ```text
   Plan a GET /deadlines/overdue endpoint that lists deadlines on open matters that are due before today, the most overdue first. It returns the same fields as GET /deadlines/upcoming, so days_remaining is negative. Follow @docs/ARCHITECTURE.md and the ADRs in @docs/adr/: the router calls the service, the service calls a repository, and today comes from the injected clock. Reuse the code in @src/dockets/api/deadlines.py that builds the response instead of copying it. Include tests in tests/, an entry under Unreleased in @CHANGELOG.md, and a row in the endpoint table in @README.md. List the files you would change and why. Don't edit anything yet.
   ```

   **Good:**
   - The plan names `api/deadlines.py`, `services/docket_service.py`, `repositories/deadlines.py`, a new test file, `CHANGELOG.md`, and `README.md`.
   - It says "due before today" is a strict comparison with today taken from the service's clock, and that the response-building code becomes a shared helper.
   - No file has changed.

8. **Implement the plan.** Press **Shift+Tab** until the session is back in interactive mode, with manual approval and Auto or a balanced model:

   ```text
   Implement the plan.
   ```

   Read each diff and each command before you choose **Yes**.

   **Good:**
   - The approval prompts ask to edit the files in the plan, and the only commands it asks to run are `.venv\Scripts\python -m pytest` and `.venv\Scripts\python -m ruff` (`.venv/bin/python` on macOS).
   - The edits match the plan's file list.
   - The tests pass: the reference count is 39.

## If Copilot does something different

- **Step 2 answers without citing lines or misses a file.** Send: `Cite the file and line for each claim, and read @src/dockets/services/deadline_rules.py and @src/dockets/config.py before you answer.`
- **An edit in steps 3 to 5 changes more than the prompt names.** Choose **No, and tell Copilot what to do differently**, and type `Change only what I named.` Or run `/rewind` and choose **Conversation + files**.
- **The answer in step 6 suggests a different change.** Restore `timedelta(days=1)` by hand; the tests then pass.
- **The plan in step 7 lacks a file the Good bullets list.** Reply `Reuse the response-building code in api/deadlines.py, and compare strictly with today.` and read the plan again.
- **Copilot proposes a command that edits or deletes a file (step 8).** Choose **No, and tell Copilot what to do differently**, and type `Make that change with your file-editing tools.`
- **Any other failure.** Open the same file in `completed/` and paste its content into the file in `live/`. In steps 4 to 6, paste only the function or block the step changes, because the `completed/` files already hold the overdue endpoint. In step 3, type the lines the diff should show, because `upcoming_deadlines` in `completed/` calls a helper that step 8 adds.

## How it relates to the activity

In [Activity 01](../../activities/01-explore-and-extend-the-service/README-CLI.md) students use the same tools on the Case Law Research Service. They trace a search request across its layers with a question that names its files, and check the lines it cites. They reproduce a bug from a user's report in `/docs`, find its file and line from their trace, and write the failing regression test before the fix. They decide which layer checks the court, then build a court-cases endpoint from prompts whose diffs they review in each approval prompt.

## Reference

- Concepts: [Module 1](../../docs/module-01-foundations-and-the-editor/); especially [Inline Suggestions and Next Edit Suggestions](../../docs/module-01-foundations-and-the-editor/15-inline-suggestions-and-next-edit-suggestions.md), [Copilot Chat: Ask, Edit, and Plan](../../docs/module-01-foundations-and-the-editor/16-copilot-chat-ask-edit-and-plan.md), [Agent Mode for Multi-Step Tasks](../../docs/module-01-foundations-and-the-editor/17-agent-mode-for-multi-step-tasks.md), and [Explaining, Refactoring, and Debugging Existing Code](../../docs/module-01-foundations-and-the-editor/19-explaining-refactoring-and-debugging.md)
- CLI: [Interactive Sessions and Common Commands](../../docs/module-04-cli-customization-and-team-management/02-interactive-sessions-and-commands.md)
- Slides: [GitHub Fundamentals and Copilot](../../slides/md/GitHub-Fundamentals-and-Copilot-Slides.md), Module 1
- Activity: [Activity 01 (Copilot CLI)](../../activities/01-explore-and-extend-the-service/README-CLI.md)

## Glossary

- **CLI** (command-line interface): a program used by typing commands in a terminal, such as the GitHub Copilot CLI (`copilot`).
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
