# Repository and Path-Specific Custom Instructions

Custom instructions are Markdown files that Copilot adds to its context, so a team's conventions don't have to be repeated in every prompt. [Demo 04](../../demos/04-customizing-copilot/README.md) shows them taking effect, and in [Activity 04](../../activities/04-customize-copilot-for-the-project/README.md) you write them for a project.

![Where each customization file lives and which Copilot features read it](../../diagrams/png/04-customization-surfaces.png)

*Figure: The customization surfaces (instructions, skills, agents, MCP configuration), the file or setting for each, and the Copilot features that read it.*

---

## Repository instructions

A repository holds one set of always-on instructions in either of two files:

- `.github/copilot-instructions.md`, read by Copilot in VS Code, on GitHub.com, in the CLI, and by code review and the cloud agent.
- `AGENTS.md` in the repository root, an open format other agents read as well. A nested `AGENTS.md` in a subfolder can add rules for that part of the tree.

Both are plain Markdown with no front matter. Copilot adds the file to the context of every request that uses instructions, so everything in it competes for space with the prompt and the code.

```markdown
# Court Docket Service

- Python 3.11, FastAPI, SQLAlchemy 2 (sync). Follow the layers in docs/ARCHITECTURE.md.
- Deadline arithmetic lives only in `services/deadline_rules.py` (ADR 0002 and ADR 0004).
- Never call `datetime.now()` or `date.today()`; use the injected clock (ADR 0003).
- Errors are problem+json from `api/errors.py` (ADR 0001).
- Run `.venv\Scripts\python -m pytest -q` and `.venv\Scripts\python -m ruff check` before proposing a change.
```

---

## Path-specific instructions

Files in `.github/instructions/` named `<topic>.instructions.md` apply only when the files in play match their `applyTo` glob. Front matter holds the glob, and an optional `excludeAgent` keeps the file from one consumer.

```markdown
---
applyTo: "src/dockets/repositories/**/*.py"
excludeAgent: "code-review"
---
- Repositories run queries and inserts only; they never raise `DocketsError` for a business rule.
- Use SQLAlchemy 2 `select()` statements, not the legacy `Query` API.
- Return model instances; the routers in `api/` build the response schemas.
```

`applyTo` takes comma-separated globs (`**/*.py,**/*.pyi`). `excludeAgent` accepts `code-review` or `cloud-agent`. When a request touches files matched by several instruction files, Copilot includes all of them, so rules in different files must not contradict each other.

---

## Personal and organization instructions

- **Personal instructions** apply to your own chats. On GitHub.com they are set from the menu in Copilot Chat; in VS Code they come from user-level instruction files and settings. They hold preferences such as response language or explanation depth, not project rules.
- **Organization instructions** are set by an organization owner for Copilot on GitHub.com chat, code review, and the cloud agent across the organization's repositories.

When levels overlap, Copilot receives all of them. In Copilot Chat on GitHub.com, personal instructions take priority over repository instructions, which take priority over organization instructions. Within a repository, path-specific files come first, then `.github/copilot-instructions.md`, then `AGENTS.md`. Other clients, including VS Code and the CLI, combine the applicable files with no general precedence order. Conflicting levels give inconsistent answers, so put project rules in the repository's files and use personal instructions only for preferences such as response language.

---

## Where instructions apply

| Feature | Reads instructions |
|---|---|
| Chat (Ask, Plan) and agent mode in VS Code | Yes |
| Copilot CLI | Yes (`.github/copilot-instructions.md`, `.github/instructions/`, `AGENTS.md`) |
| Copilot code review | Yes, from the pull request's head branch |
| Cloud agent | Yes |
| Inline suggestions (ghost text) and next edit suggestions | No |

Inline suggestions ignore instructions, so a rule such as "use the injected clock" is enforced in chat and agents but not while typing. Back a rule like that with a check that runs on every change: `tests/test_conventions.py` fails on a `datetime.now()` call outside `clock.py`. In the Copilot harness in VS Code, `applyTo` matching decides which path-specific files load; selection by a file's description is a Local harness behavior.

---

## Draft, then verify every line

Two routes produce a draft from the repository:

- In VS Code, ask chat to write `.github/copilot-instructions.md` from the repository. **Chat: Open Customizations** → **Instructions** → **+** next to **Workspace** creates or opens the file for you to fill in.
- In the CLI, `/init` (or `copilot init`) analyzes the repository and writes or updates `.github/copilot-instructions.md`.

A draft reflects what the model inferred, including guesses. Check each line against the code and the project docs before committing, because Copilot treats every line as a rule, including a command that doesn't exist or a layer that isn't there.

---

## Keep them short and pointed

A rule in a long file is more likely to be missed, so keep each file to the rules below.

- State rules that a developer new to the repository would get wrong, not what the code already shows.
- Point at `docs/ARCHITECTURE.md` and the ADRs instead of copying them. The agent can read the file when the task needs it.
- Use specific, checkable statements ("use the injected clock") over general ones ("write clean code").
- Put rules for one area in a path-specific file so other work doesn't carry them.
- Don't include requests for tone, formatting of replies, or references to external sites.

---

## Seeing that they were used

In VS Code, an instruction file that was applied shows in the response's references: the collapsed **Completed *n* steps** line, which lists the files the response read, or a **References** section where the response shows one. A prompt can also ask Copilot to name the instruction file it followed. In the CLI, `/instructions` lists the instruction files in effect. On GitHub.com, expand the references list at the top of a chat response. If an instruction file doesn't appear, check its path, the `applyTo` glob, and that the feature supports instructions.

To test an instruction, ask for something it governs and check the result against the rule, then remove the file and compare.

---

## Summary

- `.github/copilot-instructions.md` and `AGENTS.md` hold repository-wide rules.
- `.github/instructions/*.instructions.md` files hold rules for the paths their `applyTo` glob matches.
- `excludeAgent` keeps a path-specific file away from code review or the cloud agent.
- All applicable levels are sent, and organization instructions apply only to chat on GitHub.com, code review, and the cloud agent. In chat on GitHub.com, personal takes priority, then repository, then organization.
- Chat, agent mode, the CLI, code review, and the cloud agent read instructions, and inline suggestions don't.
- Draft the file by prompt in chat or with `/init`, then verify every line.
- Keep files short, state non-obvious rules, and link to the architecture docs and ADRs.
- Confirm use from the response's references (the **Completed *n* steps** line or a **References** section), `/instructions` in the CLI, or a test prompt.
