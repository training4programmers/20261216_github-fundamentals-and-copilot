# Your Lab Environment

The labs run on your own Windows machine, in Visual Studio Code (VS Code) with GitHub Copilot, or with the Copilot CLI, against a small Python service. Read this chapter before [Activity 01](../../activities/01-explore-and-extend-the-service/), the first lab.

---

## The class files

The instructor shares a zip file. Extract it to `$HOME\copilot-class`. Inside are the docs, slides, demos, and activities. Each activity has three folders:

| Folder | Holds |
|---|---|
| `begin` | The service as the team has it, unchanged |
| `end` | The same code; you work here |
| `solution` | One good answer for comparison after you finish |

Each demo has `start`, `live` (where the instructor works; open it to follow along), and `completed`.

Each activity and demo has two versions of its README: `README.md` for VS Code and `README-CLI.md` for the Copilot command-line interface (CLI). See [Two versions of every lab](#two-versions-of-every-lab).

### Open one stage folder

In VS Code, use **File > Open Folder** and choose `$HOME\copilot-class\activities\01-explore-and-extend-the-service\end` (or the `end` folder of the activity you're doing, or a demo's `live`). Don't open `$HOME\copilot-class` or any folder above a stage folder. Copilot reads the open folder for context, so it would read the `solution` folders and hand you the answers. Close the window and open the next lab's `end` when you move on.

When VS Code asks whether you trust the authors of the folder, choose to trust it. Python tools, tests, and Copilot's agent features need a trusted workspace.

---

## Set up the folder once

Open a terminal in VS Code (**Terminal > New Terminal**) so it starts in the open folder. Create a virtual environment:

```powershell
py -m venv .venv
```

If `py` isn't available on your machine, use `python -m venv .venv`. Then install the packages from the pinned list:

```powershell
.venv\Scripts\python -m pip install -r requirements.txt
```

Each lab folder gets its own environment, so repeat both commands in the next lab's `end` folder. After setup, run the tests:

```powershell
.venv\Scripts\python -m pytest -q
```

Expected: every test passes. Start the service when a task asks you to:

```powershell
.venv\Scripts\python -m fastapi dev src/caselaw/main.py
```

A demo's `live` folder holds the Court Docket Service instead, so the same command there takes `src/dockets/main.py`. Open `http://127.0.0.1:8000/docs` in a browser for the interactive API page, where you can try each endpoint. Stop the server with **Ctrl+C**. Aside from these commands, you work in the editor: create and change files there or through Copilot, and the labs don't use git.

### Select the interpreter

VS Code's Python extension should pick up `.venv` after setup. If the status bar shows a different interpreter, open the Command Palette (**Ctrl+Shift+P**), run **Python: Select Interpreter**, and choose the one in `.venv`.

---

## Check Copilot

Before the first lab, confirm four things:

1. **Signed in.** Copilot is built into VS Code, so there's nothing to install. Sign in with the company GitHub account that has your Copilot seat, and check the **Accounts** menu shows that account. Copilot's item in the status bar shows a policy or seat problem as a message; tell your instructor.
2. **Suggestions on.** Open a `.py` file in `src/caselaw` and start typing a function; ghost text should appear. The status menu lets you enable Copilot for the language.
3. **The Chat view opens.** Open it from the title bar. Its **Session Target** picker chooses the harness, the runtime that handles a chat session and decides which features it offers; it should show **Copilot**, the default harness.
4. **The pickers work.** The agent picker lists **Ask**, and **Agent** appears when your organization allows agent mode. The model picker offers specific models and **Auto**, or **Copilot Fusion** where it takes Auto's place.

Ask and the editor features are enough for the required tasks. When an administrator has turned off agent mode, the agent picker shows Ask and the deprecated Edit mode. Do the required tasks and skip the optional ones that need Agent.

---

## The Case Law Research Service

The labs use a fictional service that stores court decisions from the invented jurisdictions of Westmark and Calder. It searches cases, lists the later cases that cite a decision, and computes a citator signal for how far a decision can still be relied on.

It is laid out in layers:

```
api/            HTTP routes and schemas
services/       business rules and transactions
repositories/   database queries
models.py       database tables
domain/         shared types, such as the citation parser
```

The project documents its own standards, which Copilot can read and you can cite in a prompt:

- `docs/ARCHITECTURE.md` describes the layers, the endpoints, and the rules.
- `docs/adr/` holds four architecture decision records: canonical citations, problem-details error responses, rules as small ordered pure functions, and an injected UTC clock.
- `tests/test_conventions.py` checks what can be checked mechanically, such as that only `clock.py` reads the current time and that rule modules never import the database.

Reviewers check a change against these standards, and send back one that ignores them even when its tests pass.

---

## Two versions of every lab

Each lab has two versions that use the same `end` folder and reach the same `solution`. You choose a version for each lab, and you can choose differently from one lab to the next.

| Version | File | Uses |
|---|---|---|
| VS Code | `README.md` | Copilot in the editor: inline suggestions, next edit suggestions, inline chat, and Ask |
| Copilot CLI | `README-CLI.md` | The Copilot CLI, running in a second VS Code terminal |

The CLI version needs the Copilot CLI installed (Module 4's [Installing and Signing In](../module-04-cli-customization-and-team-management/01-installing-and-signing-in.md)) and your organization's **Copilot CLI** policy. Where either is missing, do the VS Code version.

For the CLI version, set up the `end` folder in the first terminal as above, then open a second terminal with **Terminal > New Terminal** and start the CLI there:

```powershell
copilot
```

Trust the folder when asked, and sign in with `/login` if the CLI asks. The first terminal keeps running the tests and the service; the CLI session stays in the second. The CLI asks before it edits a file or runs a command, so you see each change before you approve it.

---

## Required and optional tasks

Every activity's VS Code version has three or four required tasks that use only Copilot in the editor: inline suggestions, next edit suggestions, inline chat, and Ask. They work under any Copilot Business policy that allows Copilot in the IDE. Optional tasks follow, each opening with "Do this task if your organization enables" a named feature such as agent mode or MCP servers. When the feature is off, skip the optional task. The required tasks of the CLI version need the Copilot CLI.

Copilot's output varies between runs. Each task's **Expected** line says what to look for rather than the exact text, and `solution` shows one answer.

---

## Summary

- Extract the class zip to `$HOME\copilot-class` and open one stage folder at a time: an activity's `end` or a demo's `live`.
- Never open the class root or a folder above a stage folder, because Copilot would read the solutions.
- Trust the folder, create the environment with `py -m venv .venv`, and install with `.venv\Scripts\python -m pip install -r requirements.txt`.
- Run tests with `.venv\Scripts\python -m pytest -q` and the service with `.venv\Scripts\python -m fastapi dev src/caselaw/main.py`. The API page is at `/docs`.
- Copilot is built into VS Code. Confirm it's signed in, suggesting, and available in the Chat view with its pickers.
- The service's layers, `docs/ARCHITECTURE.md`, and ADRs are the standards a change must follow.
- Each lab has a VS Code version and a Copilot CLI version; you choose per lab.
- The CLI version needs the Copilot CLI and its policy, and runs in a second terminal in the `end` folder.
- In the VS Code version, required tasks need only IDE features; optional tasks need the feature they name.
