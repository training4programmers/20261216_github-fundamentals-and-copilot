# Demo 02: Structured Prompts

[VS Code version](README.md) · **Copilot CLI version**

## Setup

Open this demo's `live` folder in Visual Studio Code ([VS Code](#glossary)) with **File > Open Folder**, and trust it when asked: `$HOME\copilot-class\demos\02-structured-prompts\live` on Windows, or `~/copilot-class/demos/02-structured-prompts/live` on macOS. Open a terminal with **Terminal > New Terminal**, so it starts in that folder, then create the virtual environment and install the packages, one command at a time.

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

A structured prompt gives Copilot what a developer would put in a ticket: the goal, the files to read, the constraints, examples of the output, and the form of the reply.

- **Zero-shot.** A prompt with no examples gets the model's own idea of the format.
- **Structured.** Goal, context (the files to read first, named with `@` mentions), constraints (the project's architecture decision records ([ADRs](#glossary)) and the files the change may touch), examples, and the output you want back.
- **Few-shot.** Input and output examples define the caption format, including the line breaks and capitals a description would leave open.
- **Iterate.** A follow-up that names what's missing and limits the files it may change adds it without disturbing the rest.
- **Reset.** `/new` starts a conversation that holds none of the earlier messages, so the answer comes from the `@` files and any file the session reads on its own, which the lines it prints list.
- **Compare models.** The same prompt sent to two model tiers shows what each adds.

## Before the demo

Visual Studio Code ([VS Code](#glossary)) has `live` open: the Court Docket Service as the team has it, with its `.venv` set up. One terminal runs the lab commands. A second terminal runs the Copilot command-line interface ([CLI](#glossary)) in `live`:

```powershell
copilot
```

The examples for step 2 are in `assets/caption-examples.md`. Copy that file's content, shown here as it appears in the file:

```markdown
# Caption examples

Each example gives a matter's fields and the caption lines the service returns for it.

## Example 1

Court: Westmark District Court
Caption: Harlow v. Brandt Logistics Co.
Docket number: WM-CV-2026-00412
Status: open

Lines:
- IN THE WESTMARK DISTRICT COURT
- HARLOW v. BRANDT LOGISTICS CO.
- Case No. WM-CV-2026-00412

## Example 2

Court: Westmark Court of Appeal
Caption: Brandt Logistics Co. v. Harlow
Docket number: WM-AP-2026-00071
Status: open

Lines:
- IN THE WESTMARK COURT OF APPEAL
- BRANDT LOGISTICS CO. v. HARLOW
- No. WM-AP-2026-00071

## Example 3

Court: Calder District Court
Caption: Ferris v. Lindqvist Marine Services
Docket number: CD-CV-2025-01102
Status: closed

Lines:
- IN THE CALDER DISTRICT COURT
- FERRIS v. LINDQVIST MARINE SERVICES
- Case No. CD-CV-2025-01102
- (CLOSED)
```

## Demo trail

1. **Zero-shot.** Interactive mode, Auto or a balanced model (`/model`):

   ```text
   Add an endpoint that returns the court caption for a matter. Answer in your reply and don't change any file.
   ```

   **Good:**
   - The caption's wording, capitalization, and number of lines are the model's own choices.
   - The lines the session prints for each file it read show which project files it read, and the answer follows the team's layers only where it read them.

2. **Structured prompt.** Run `/new`. Interactive mode, manual approval, a balanced model. Send this prompt with the content of `assets/caption-examples.md` pasted under it:

   ```text
   Goal: add GET /matters/{matter_id}/caption, which returns {"matter_id": "MAT-1001", "lines": [...]}, the matter's court caption as a list of lines.

   Context: this is the Court Docket Service. A matter has a caption, a docket number, a status, and a court_id, and a court has a name. Read @docs/ARCHITECTURE.md, @src/dockets/api/matters.py, @src/dockets/services/docket_service.py, and @src/dockets/services/deadline_rules.py before you change anything.

   Constraints: follow the layers in docs/ARCHITECTURE.md (router, then service, then repository). The formatting is a pure function in a new src/dockets/services/caption_rules.py with no database access and no clock, like the rule modules in @docs/adr/0002-deadline-rules-in-configuration.md. An unknown matter is a 404 problem+json error through the existing error handling (@docs/adr/0001-problem-details-for-errors.md). Add no dependency. Change only the formatting function and its tests in tests/test_caption_rules.py, a response schema in src/dockets/schemas.py, the service method, and the route; leave API tests, README.md, and CHANGELOG.md for the next prompt.

   Output: change the files directly, then reply with the files you changed and the command you ran to test them.

   Examples: the matter fields and the expected lines are pasted below. Your function must produce exactly these lines.
   ```

   Read each edit request and the test command, and answer **Yes** to each.

   **Good:**
   - It reads `docs/ARCHITECTURE.md` and the three source files before the first edit.
   - `services/caption_rules.py` imports nothing from SQLAlchemy or the repositories, the route is in `api/matters.py`, and the service method loads the court.
   - The only command it asks to run is `.venv\Scripts\python -m pytest` (`.venv/bin/python -m pytest` on macOS).

3. **Check the result.** Run the tests in the first terminal:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

   Open `src/dockets/services/caption_rules.py`.

   **Good:**
   - The tests pass: the reference count is 39.
   - The function reproduces the three examples, with a fourth `(CLOSED)` line for a closed matter and `No.` for the appeal. Note what it keys `No.` on: the court name, the court id, or the docket number.

4. **Iterate.** Same session, interactive mode, manual approval, the same balanced model:

   ```text
   Two gaps remain. Add tests in tests/test_caption_api.py for an open matter (MAT-1001), an appeal (MAT-1004), a closed matter (MAT-1007), and an unknown matter (MAT-9999, a 404 problem+json response). Then add the endpoint to the table in README.md and an entry under Unreleased in CHANGELOG.md. Change no other files.
   ```

   Run the tests.

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

   **Good:**
   - Only `tests/test_caption_api.py`, `README.md`, and `CHANGELOG.md` change.
   - The tests pass: the reference count is 43.

5. **New conversation: context from the files.** Run `/new`. Interactive mode, Auto or a balanced model:

   ```text
   Using @src/dockets/services/caption_rules.py, @src/dockets/services/docket_service.py, @src/dockets/api/matters.py, and @src/dockets/seed.py, explain how the caption lines for matter MAT-1007 are built, in order, and cite the file and line for each step. Don't change any file.
   ```

   **Good:**
   - The new conversation holds none of the earlier messages, and the answer cites the four mentioned files. The lines the session prints list any other file it read.
   - The lines are the court line, the parties line, `Case No. CD-CV-2025-01102`, and `(CLOSED)`, with the condition the function uses to choose `Case No.`

6. **Compare two models.** Run `/new` and `/model` and pick a fast-tier model, send the prompt, and run `/usage`. Run `/new` and `/model` again, pick a reasoning-tier model, send the same prompt, and run `/usage`. Interactive mode:

   ```text
   Review @src/dockets/services/caption_rules.py. List the kinds of captions and court names that the three formats it was written from don't cover, and for each say what the function returns today and what a court would expect instead. Keep each item to two lines. Don't change any file.
   ```

   **Good:**
   - Both answers name at least one input the function handles by accident, such as a caption without `v.`.
   - The answers differ in how many cases they list and in how closely each states what the function returns.

## If Copilot does something different

- **The zero-shot answer in step 1 asks which format to use.** Send `Use whatever format you think fits.` and go on.
- **The session in step 2 puts the formatting in the router or the service.** Send `Move the formatting into services/caption_rules.py as a pure function, the way docs/adr/0002-deadline-rules-in-configuration.md keeps rule modules pure.`
- **The session in step 2 also writes application programming interface ([API](#glossary)) tests, README.md, or CHANGELOG.md.** Answer **Yes**, and send the step 4 prompt with only the parts that are still missing.
- **A line in the result differs from an example.** Send the example's lines and the function's output, and ask for the smallest change that matches.
- **The session asks to run a command that edits or deletes a file.** Answer **No, and tell Copilot what to do differently**, and send `Make that change with your file-editing tools.`
- **An edit changes a file the prompt didn't allow.** Run `/rewind`, pick that turn, choose **Conversation + files**, and send the prompt again with `Change only the files listed.`
- **The answer in step 5 cites a file you didn't mention.** Send `Answer from the four mentioned files only.`
- **`/model` doesn't list a fast and a reasoning tier.** Pick any two models it lists, and compare them the same way.
- **Any other failure.** Open the same file in `completed/` and paste its content into the file in `live/`.

## How it relates to the activity

In [Activity 02](../../activities/02-build-a-feature-with-structured-prompts/README-CLI.md) students write the structured prompt themselves for the Case Law Research Service, review each edit request before answering, and run the tests in the first terminal. They find the constraints in the project's architecture document, ADRs, convention tests, and dependency policy, and build the two citation formatters from eight examples. They compare the zero-shot answer with the structured one, add the endpoint with a follow-up, fix failing examples with follow-ups that quote the test output, and compare a fast and a reasoning model on one formatter, including its cost from `/usage`. The demo formats a court caption, so the lab's citation formats aren't shown here.

## Reference

- Concepts: [Module 2](../../docs/module-02-prompt-engineering-and-context/); especially [Principles of an Effective Prompt](../../docs/module-02-prompt-engineering-and-context/01-principles-of-an-effective-prompt.md), [Zero-Shot and Few-Shot Prompting](../../docs/module-02-prompt-engineering-and-context/02-zero-shot-and-few-shot-prompting.md), [Iterating on a Response](../../docs/module-02-prompt-engineering-and-context/04-iterating-on-a-response.md), and [Choosing a Model for the Task](../../docs/module-02-prompt-engineering-and-context/05-choosing-a-model.md)
- The Copilot CLI: [Interactive Sessions and Common Commands](../../docs/module-04-cli-customization-and-team-management/02-interactive-sessions-and-commands.md)
- Slides: [GitHub Fundamentals and Copilot](../../slides/md/GitHub-Fundamentals-and-Copilot-Slides.md), Module 2
- Activity: [Activity 02](../../activities/02-build-a-feature-with-structured-prompts/README-CLI.md)

## Glossary

- **ADR** (architecture decision record): a short document that records one design decision, its context, and its consequences.
- **API** (application programming interface): the set of operations a service offers to other programs, here its HTTP endpoints.
- **CLI** (command-line interface): a program used by typing commands in a terminal, such as the GitHub Copilot CLI (`copilot`).
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
