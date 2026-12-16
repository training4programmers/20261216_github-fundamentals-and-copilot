# Generating Scripts and Managing Files

The Copilot CLI writes scripts, edits project files, and runs shell commands on your machine, so read each proposal before you approve it.

---

## Generating a PowerShell script

Describe the script's purpose, inputs, outputs, and safety limits. Name the shell, because Copilot otherwise may choose bash on a Windows machine.

```text
Write a PowerShell 7 script scripts/Export-UpcomingDeadlines.ps1 that calls GET /deadlines/upcoming?within_days=14 on a base URL parameter (default http://127.0.0.1:8000), and writes the results to a CSV file whose path is a parameter. Fail with a clear message if the service isn't reachable. Don't delete or overwrite any existing file without a -Force switch.
```

Copilot proposes the file and asks before it creates it. Before you approve, read the script for:

- **Destructive commands**: `Remove-Item`, `Set-Content` over an existing file, `-Recurse`, `-Force`.
- **Network calls**: which hosts, and whether it sends data you didn't intend.
- **Credentials**: nothing hard-coded, and no secrets written to logs or files.
- **Parameters and defaults**: a default that points at production is a hazard.
- **Error handling**: `$ErrorActionPreference = "Stop"` or equivalent, so a failure stops the script instead of continuing.

Approve the file, then run the script yourself, or ask Copilot to run it with `-WhatIf` first if the script supports it. A script that deletes or moves files should support `-WhatIf` and `-Confirm`.

---

## Editing files with approval

For an edit, Copilot shows the proposed change as a diff and asks before writing it. Allow each edit once while you are still learning what it does.

```text
In @src/dockets/api/matters.py, add a docstring to each route function that states its path and query parameters and its error responses. Don't change any logic.
```

Read the diff for two things: that it changes only what you asked for, and that "don't change logic" held. After the edit, `/diff` shows the folder's uncommitted changes, and the project's own tests confirm behavior:

```powershell
.venv\Scripts\python -m pytest -q
```

After a session, run the project's tests and linters yourself, whatever the CLI reports about the change.

---

## Shell commands Copilot proposes

When Copilot wants to run a command, it shows the command and asks. Read the whole command line, not only the first word, including pipes, redirects, and chained commands.

| Usually safe | Read carefully, or refuse |
|---|---|
| `.venv\Scripts\python -m pytest -q` | `Remove-Item -Recurse`, `rm -rf`, `del /s` |
| `git status`, `git diff`, `git log` | `git push`, `git reset --hard`, `git clean` |
| `Get-ChildItem`, `Get-Content` | `Invoke-WebRequest … \| iex`, `curl … \| sh` |
| A formatter or linter the project already uses | Installing global packages or changing system settings |

Commands the CLI recognizes as read-only, such as `git status` and `Get-ChildItem`, run without a prompt.

When a command isn't clear, ask Copilot to explain it, or refuse and request a safer alternative:

```text
Explain what that command does to each file it touches, and give a version that only prints what it would change.
```

---

## Keeping changes reviewable

Work so that you can see and undo what Copilot did:

- **Start from a clean working tree.** Commit or stash your own work first, so every change in `git diff` belongs to the session.
- **Use a branch.** Create one for the session so the work is separate from `main`.
- **Make small requests.** One purpose per request produces a diff you can read.
- **Check the diff after each step**, with `/diff` in the session or `git diff` outside it.
- **Undo with git**, not with another prompt: `git restore <file>` reverts one file, `git switch` leaves the branch.

If something unexpected changed, ask what and why before you run anything else.

---

## Standing approvals

The **Yes, and don't ask again** option approves every later use of the command, and in a repository the CLI saves it, so it still applies after you exit. Don't grant it for:

- Shell commands in general, or a broad pattern such as any `git` or any `Remove-Item`.
- Any command that deletes, overwrites, pushes, or installs.
- Network commands to hosts you haven't read.

Grant a standing approval only for a narrow command you'll repeat. The option names the command it covers, so read it first: for `.venv\Scripts\python -m pytest -q` it may name only `.venv\Scripts\python`, which would cover every Python command in the repository. `/reset-allowed-tools` removes the approvals you've granted, including the ones saved for the current repository.

Files in a repository you didn't write can hold instructions aimed at the assistant, so approve each action there one at a time.

`/sandbox enable` runs the shell commands the CLI starts inside an operating-system sandbox that limits their file and network access. Sandboxing is off by default, and an organization's managed policy can require it.

---

## Summary

- Describe a script's purpose, parameters, and safety limits, and name PowerShell as the shell.
- Read a generated script for destructive commands, network calls, credentials, risky defaults, and error handling before approving.
- Edits arrive as diffs. Approve them one at a time and verify with `/diff` and the project's tests.
- Read the whole of every proposed shell command, and refuse destructive or piped-to-shell commands.
- Read-only commands run without a prompt.
- Work on a branch from a clean tree, in small steps, and undo with git.
- Grant a standing approval only for a narrow command you repeat, and read which command it covers. In a repository it stays saved until `/reset-allowed-tools`.
- `/sandbox enable` limits the file and network access of the commands the CLI runs.
