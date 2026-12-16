# Demo 01: Up and Running with Copilot

**VS Code version** · [Copilot CLI version](README-CLI.md)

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

Copilot in the editor offers several ways to work, and each fits a different size of change. The trail adds a `days_remaining` field and a `GET /deadlines/overdue` endpoint to the Court Docket Service, with a refactor and a planted bug between them.

- **Check what you're running.** The account, the harness, the agent, the model, and the permission level decide what Copilot can read, which model answers, and what it may do without asking.
- **Ask with context.** Attaching a file puts it in the prompt, and a good answer cites the lines it used.
- **Inline suggestions and next edit suggestions ([NES](#glossary)).** Ghost text completes the line you're typing, and a next edit suggestion carries an edit you just made to the other places that need it.
- **Inline chat.** A focused change to a selection, shown as a diff to **Keep** or **Undo**.
- **Debug from a failing test.** The traceback and the code under test give Ask what it needs to find the cause.
- **Plan, then Agent.** A plan lists the files a change touches before anything is edited. The agent then makes the change. With **Manual permissions**, a terminal command that no rule already allows waits for approval, and file edits wait in the editor for **Keep** or **Undo**.

## Before the demo

Visual Studio Code ([VS Code](#glossary)) has `live` open: the Court Docket Service as the team has it, with its `.venv` set up and a terminal in the folder.

## Demo trail

1. **What you're running.** Open the **Accounts** menu (the account holding the organization seat). In the Chat view, open the **Session Target** picker, the agent picker, the model picker, and the menu that sets the permission level.

   **Good:**
   - The account is the organization's, and the **Copilot** harness is selected.
   - The agent picker lists **Ask**, **Agent**, and **Plan**.
   - The model picker shows **Auto**, or **Copilot Fusion** where it takes Auto's place.
   - The permission level is **Manual permissions**.

2. **Ask: explain a deadline.** Ask, Auto or a balanced model. Attach `src/dockets/services/deadline_rules.py` and `src/dockets/config.py`: type `#` in the chat input and pick each file so it appears as a context chip. Then send:

   ```text
   A motion is served on Saturday 2026-04-11. Using src/dockets/services/deadline_rules.py and src/dockets/config.py, tell me which deadline the service creates, its due date, and the rule that computed it. Explain each step in the order the code applies it, and cite the file and line for each claim.
   ```

   **Good:**
   - The deadline is `opposition_due` on Monday 2026-04-27, from the rule `opposition-14d` in `default_deadline_rules`.
   - The steps are in order: `compute_deadline` finds the rule, `count_days` reaches Saturday 2026-04-25, and `roll_past_weekend` moves it two days.
   - Each claim cites a file and line, and the collapsed **Completed *n* steps** line lists the two files.

3. **Ghost text: add a field.** Open `src/dockets/schemas.py`. In `UpcomingDeadlineOut`, under `caption: str`, type this comment and press **Enter**:

   ```python
       # Calendar days from today to `due_on`: 0 when due today, negative when past due.
   ```

   Ghost text offers the field. Press **Tab** to accept it:

   ```python
       days_remaining: int
   ```

   Open `src/dockets/api/deadlines.py`. In `upcoming_deadlines`, above `return [`, type this line and accept the ghost text that completes it:

   ```python
       today = service.today()
   ```

   In the `UpcomingDeadlineOut(...)` call, under `caption=matter.caption,`, type `days_remaining=` and accept the suggestion with **Tab**, or word by word with **Ctrl+Right**:

   ```python
               days_remaining=(deadline.due_on - today).days,
   ```

   **Good:**
   - The suggestion for the field is `int`, and the one for the call uses the `today` just defined.
   - **Ctrl+Right** takes one word of a suggestion.

4. **Next edit suggestions: update the expected values.** Open `tests/test_upcoming_deadlines.py`. In `test_the_window_includes_today_and_its_last_day`, add the new key to the tuple in the list comprehension:

   ```python
       assert [(d["matter_id"], d["due_on"], d["days_remaining"]) for d in deadlines] == [
   ```

   A suggestion appears at the next tuple. Press **Tab** to go to it and **Tab** again to accept it, then do the same for the last one. Run the tests:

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

5. **Inline chat: refactor.** Open `src/dockets/services/docket_service.py`. Select the two `if` blocks that check the dates in `record_entry` (from `if request.filed_on < matter.opened_on:` through the second `raise`), press **Ctrl+I**, Auto or a balanced model:

   ```text
   Move these two date checks into a private static method named _check_entry_dates(matter, request) on this class, and call it from here. Keep the error codes, titles, and messages exactly as they are. Change nothing else.
   ```

   **Keep** the diff, then run the tests.

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

   **Good:**
   - The diff adds one method with both checks and replaces them here with one call, `self._check_entry_dates(matter, request)`.
   - The messages are unchanged, and 35 tests pass.

6. **Debug from a failing test.** Open `src/dockets/services/deadline_rules.py`. In `roll_past_weekend`, change the Sunday branch to add two days:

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

   Copy the failure and paste it under this prompt. Ask, Auto or a balanced model, with `src/dockets/services/deadline_rules.py` attached:

   ```text
   This test fails after my edit. The traceback is pasted below. Using src/dockets/services/deadline_rules.py, explain the cause and give the smallest fix.
   ```

   Apply the fix from the answer to the file with the code block's apply action, or copy it into the file, then run the tests again.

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

7. **Plan: an overdue endpoint.** Switch the chat to **Plan**, a reasoning model:

   ```text
   Plan a GET /deadlines/overdue endpoint that lists deadlines on open matters that are due before today, the most overdue first. It returns the same fields as GET /deadlines/upcoming, so days_remaining is negative. Follow docs/ARCHITECTURE.md and the ADRs in docs/adr/: the router calls the service, the service calls a repository, and today comes from the injected clock. Reuse the code in api/deadlines.py that builds the response instead of copying it. Include tests in tests/, an entry under Unreleased in CHANGELOG.md, and a row in the endpoint table in README.md. List the files you would change and why. Don't edit anything yet.
   ```

   **Good:**
   - The plan names `api/deadlines.py`, `services/docket_service.py`, `repositories/deadlines.py`, a new test file, `CHANGELOG.md`, and `README.md`.
   - It says "due before today" is a strict comparison with today taken from the service's clock, and that the response-building code becomes a shared helper.
   - Nothing has changed in the editor.

8. **Agent: carry out the plan.** Switch the chat to **Agent**, with **Manual permissions** and Auto or a balanced model:

   ```text
   Implement the plan.
   ```

   When it asks to run a terminal command, read the command before you allow it. When it finishes, review the pending edits and choose **Keep**.

   **Good:**
   - Edits appear in the editor as pending changes with **Keep** and **Undo**, and the only terminal commands it asks to run are `.venv\Scripts\python -m pytest` and `.venv\Scripts\python -m ruff` (`.venv/bin/python` on macOS).
   - The edits match the plan's file list.
   - The tests pass: the reference count is 39.

## If Copilot does something different

- **Step 2 answers without citing lines or misses a file.** Send: `Cite the file and line for each claim, and read src/dockets/services/deadline_rules.py and src/dockets/config.py before you answer.`
- **Ghost text or a next edit suggestion doesn't appear (steps 3 and 4).** Type the line from the block, or edit the remaining tuples by hand, and go on.
- **Inline chat changes more than the two checks (step 5).** **Undo**, then resend the prompt with `Don't touch the rest of the file.` added.
- **The answer in step 6 suggests a different change.** Restore `timedelta(days=1)` by hand; the tests then pass.
- **The plan in step 7 lacks a file the Good bullets list.** Reply `Reuse the response-building code in api/deadlines.py, and compare strictly with today.` and read the plan again.
- **The agent proposes a terminal command that edits or deletes a file (step 8).** Choose the option that skips it, then send `Make that change with your file-editing tools.`
- **Any other failure.** Open the same file in `completed/` and paste its content into the file in `live/`. In steps 4 to 6, paste only the function or block the step changes, because the `completed/` files already hold the overdue endpoint. In step 3, type the lines from the step's blocks, because `upcoming_deadlines` in `completed/` calls a helper that step 8 adds.

## How it relates to the activity

In [Activity 01](../../activities/01-explore-and-extend-the-service/) students use the same tools on the Case Law Research Service. They trace a search request across its layers with Ask and check the lines it cites. They reproduce a bug from a user's report in `/docs`, find its file and line from their trace, and write the failing regression test before the fix. They decide which layer checks the court, then build a court-cases endpoint with ghost text, next edit suggestions, and inline chat. Plan and Agent are an optional task, where students check the plan against the code before they approve it.

## Reference

- Concepts: [Module 1](../../docs/module-01-foundations-and-the-editor/); especially [Inline Suggestions and Next Edit Suggestions](../../docs/module-01-foundations-and-the-editor/15-inline-suggestions-and-next-edit-suggestions.md), [Copilot Chat: Ask, Edit, and Plan](../../docs/module-01-foundations-and-the-editor/16-copilot-chat-ask-edit-and-plan.md), [Agent Mode for Multi-Step Tasks](../../docs/module-01-foundations-and-the-editor/17-agent-mode-for-multi-step-tasks.md), and [Explaining, Refactoring, and Debugging Existing Code](../../docs/module-01-foundations-and-the-editor/19-explaining-refactoring-and-debugging.md)
- Slides: [GitHub Fundamentals and Copilot](../../slides/md/GitHub-Fundamentals-and-Copilot-Slides.md), Module 1
- Activity: [Activity 01](../../activities/01-explore-and-extend-the-service/)

## Glossary

- **NES** (next edit suggestions): Copilot's suggestions for the next edit to make, anywhere in the file, based on the edit you just made.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
