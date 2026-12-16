# Demo 04: Customizing Copilot

**VS Code version** · [Copilot CLI version](README-CLI.md)

## Setup

Open this demo's `live` folder in Visual Studio Code ([VS Code](#glossary)) with **File > Open Folder**, and trust it when asked: `$HOME\copilot-class\demos\04-customizing-copilot\live` on Windows, or `~/copilot-class/demos/04-customizing-copilot/live` on macOS. Open a terminal with **Terminal > New Terminal**, so it starts in that folder, then create the virtual environment and install the packages, one command at a time.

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

Customization files put the project's rules where Copilot reads them, in the repository.

- **Repository instructions.** `.github/copilot-instructions.md` applies to every chat request.
  Each statement in it is checked against the code, and it points at the architecture decision
  records ([ADRs](#glossary)) instead of copying them.
- **Path-specific instructions.** A `.instructions.md` file with an `applyTo` glob applies only when
  files matching the glob are in play.
- **Skills.** `.github/skills/<name>/SKILL.md` holds a repeatable procedure. It runs as
  `/<name>`, or loads when a request matches its description. The same skills serve the GitHub Copilot
  command-line interface ([CLI](#glossary)), code review, and the cloud agent.
- **Custom agents.** `.github/agents/<name>.agent.md` fixes a role and its tools. A reviewer limited
  to `read` and `search` can't edit.
- **Model Context Protocol ([MCP](#glossary)) servers.** A workspace-root `.mcp.json` connects
  Copilot to an MCP server, here the remote GitHub server.
- **Evidence.** A response lists the files it read, including the instruction files and skills it
  applied.
- Instructions don't apply to inline suggestions. Prompt files (`.github/prompts/*.prompt.md`) are the
  Local harness's legacy format; skills replace them.

For the exam: GH-300 teaches reusable prompt files as the way to package a prompt.

## Before the demo

Visual Studio Code ([VS Code](#glossary)) has the `live` folder open, set up for the lab commands, with
the chat in the Copilot harness.

## Demo trail

1. **Add the repository instructions.** In the Explorer, create `.github/copilot-instructions.md`, paste
   the content of `completed/.github/copilot-instructions.md` into it, and save it.

2. **Agent, new chat, Manual permissions, Auto or a balanced-tier model: check the file against the
   code.** Open `.github/copilot-instructions.md` and send:

   ```text
   Check every statement in .github/copilot-instructions.md against the code and tests, and correct each one they contradict. Commands run with the Python in the folder's .venv: .venv\Scripts\python -m pytest and .venv\Scripts\python -m ruff check. Deadlines move past weekends only: see roll_past_weekend in src/dockets/services/deadline_rules.py, and the service has no holiday calendar. Court dates are dates, not timestamps: see docs/adr/0004-court-dates-are-calendar-dates.md. List each change with the file and line that justify it.
   ```

   **Good:**
   - Each change it lists cites a file and line, or it reports that no statement needs one.
   - The commands use `.venv\Scripts\python`.
   - No statement says holidays are handled or that court dates carry a time.
   - **Keep** any change that cites a file and line.

3. **Add a path-specific instructions file.** In the Explorer, create
   `.github/instructions/rules.instructions.md`, paste the content of
   `completed/.github/instructions/rules.instructions.md` into it, and save it.

4. **Ask, new chat, Auto or a balanced-tier model: see which instructions apply.** Open
   `src/dockets/services/deadline_rules.py`, attach it (type `#` in the chat box and pick it), and
   send:

   ```text
   What rules must a change to src/dockets/services/deadline_rules.py follow? Name the instruction file each rule comes from.
   ```

   Expand the response's **Completed *n* steps** line, or its **References** if shown. Then open
   `src/dockets/api/matters.py`, start a new Ask chat, attach that file, and send:

   ```text
   What rules must a change to src/dockets/api/matters.py follow? Name the instruction file each rule comes from.
   ```

   **Good:**
   - The first response lists or names both `copilot-instructions.md` and `rules.instructions.md`.
   - The second takes its rules from `copilot-instructions.md`; if it opened `rules.instructions.md`,
     it says that file doesn't apply to `api/matters.py`.

5. **Create a skill.** In the Explorer, create `.github/skills/add-deadline-rule/SKILL.md` with this
   content, and save it:

   ```markdown
   ---
   name: add-deadline-rule
   description: Adds a deadline rule for a docket entry type the service doesn't yet give a deadline. Use when asked to add, create, or configure a response deadline for an entry type.
   argument-hint: <entry_type> <deadline_kind> <days_after_service>
   ---

   # Add a deadline rule

   Arguments: the entry type, the deadline kind, and the calendar days after service. Ask for any
   that are missing. The entry type must be a member of `EntryType` in `src/dockets/domain/entry_types.py`.

   1. Read `docs/adr/0002-deadline-rules-in-configuration.md`. A new rule is a table entry, so don't
      edit `services/deadline_rules.py`.
   2. Add the entry to `default_deadline_rules()` in `src/dockets/config.py`. Name the rule
      `<stem>-<days>d`, where the stem is the deadline kind without `_due`, as the existing rules do.
   3. In `tests/test_deadline_rules.py`, add a row for the new rule to
      `test_each_entry_type_counts_from_the_service_date`, with the expected date as a `date(...)`
      literal. If the entry type is in `test_other_entry_types_create_no_deadline`, remove it there.
   4. Add a row for the rule to the tables in `README.md` and `docs/ARCHITECTURE.md`.
   5. Add an entry under `[Unreleased]` in `CHANGELOG.md`.
   6. Run `.venv\Scripts\python -m pytest`, `.venv\Scripts\python -m ruff check`, and
      `.venv\Scripts\python -m ruff format --check`, and fix what fails.
   7. Report each file changed and the due date the new test expects.
   ```

   In a chat input, type `/`.

   **Good:**
   - The list includes `/add-deadline-rule`.

6. **Agent, new chat, Manual permissions, Auto or a balanced-tier model: run the skill.**

   ```text
   /add-deadline-rule order compliance_due 30
   ```

   Approve each command the agent asks to run, then **Keep** the changes.

   **Good:**
   - The **Completed *n* steps** line (or **References**) lists `SKILL.md` and `copilot-instructions.md`,
     and `rules.instructions.md` if the agent read `deadline_rules.py`.
   - The agent edits `config.py`, `tests/test_deadline_rules.py`, `README.md`,
     `docs/ARCHITECTURE.md`, and `CHANGELOG.md`, and leaves `deadline_rules.py` unchanged.
   - `order` leaves the list of entry types that create no deadline.
   - If it also renames `test_an_order_creates_no_deadline` in `tests/test_entries_api.py`, keep that.
   - The new rule is `compliance-30d`, and the test expects 2026-05-07 for a service on 2026-04-07.

7. **Run the tests.**

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest
   ```

   **Good:**
   - All tests pass.

8. **Create a custom agent and use it.** Create `.github/agents/deadline-reviewer.agent.md` with this
   content, and save it:

   ```markdown
   ---
   name: deadline-reviewer
   description: Reviews a change to the deadline rules against the ADRs and the rule conventions. Reads and searches only; never edits.
   tools: ['read', 'search']
   ---

   You review changes to the Court Docket Service's deadline rules. You don't edit files.

   Check the change against `docs/adr/` and `.github/instructions/rules.instructions.md`:

   - Periods live in configuration, not in rule modules (ADR 0002).
   - Rule modules stay pure: no SQLAlchemy, repositories, or clock (ADR 0002, ADR 0003).
   - Court dates stay `date` values (ADR 0004).
   - Tests use literal expected dates and cover the new behavior.
   - `README.md`, `docs/ARCHITECTURE.md`, and `CHANGELOG.md` agree with the code.

   Report each finding as the file and line, the rule it breaks, and a suggested fix. Say plainly
   when a check passes. Don't report style that Ruff already enforces.
   ```

   In a new chat, choose **deadline-reviewer** from the agents dropdown and Auto or a balanced-tier
   model, attach `src/dockets/config.py`, `tests/test_deadline_rules.py`, `README.md`, and
   `docs/ARCHITECTURE.md`, and send:

   ```text
   Review the new compliance-30d rule in src/dockets/config.py and tests/test_deadline_rules.py, and the rows added for it in README.md and docs/ARCHITECTURE.md.
   ```

   **Good:**
   - The agent answers as a reviewer and cites ADRs or the rules file by name.
   - It proposes fixes in text; no edit appears in the chat.
   - Each of the five checks is reported as passed or as a finding with a file and line.

9. **Connect the GitHub MCP server.** Create `.mcp.json` at the folder's root with this content, and
   save it:

   ```json
   {
     "mcpServers": {
       "github": {
         "type": "http",
         "url": "https://api.githubcopilot.com/mcp/"
       }
     }
   }
   ```

   Start the server from **Chat: Open Customizations**, under **MCP Servers**, and sign in in the
   browser with Open Authorization ([OAuth](#glossary)). In a new Agent chat with Manual
   permissions and Auto or a balanced-tier model, send:

   ```text
   Use the GitHub MCP server to find the latest release of the fastapi/fastapi repository. Compare it with the fastapi version pinned in requirements.txt, and say whether the pin is behind. Don't change any files.
   ```

   Allow the server's tool call.

   **Good:**
   - A tool call from the `github` server appears in the chat and waits for approval.
   - The answer names the latest release's tag and the pinned version from `requirements.txt`.
   - No file changes.

## If Copilot does something different

- **A customization file isn't among the files the response read.** Check the file's path and, for
  an instructions file, that its `applyTo` glob matches a file in play. Paste the same file from
  `completed/`.
- **`/add-deadline-rule` isn't listed.** Check that the folder name matches `name` in the front matter,
  then reload the window. Paste `completed/.github/skills/add-deadline-rule/SKILL.md`.
- **The skill run changes more files than step 6 lists.** **Undo** the extras other than a renamed
  `test_an_order_creates_no_deadline`, or paste the changed files from `completed/`.
- **The MCP server doesn't start or the tool call is blocked.** The organization's **MCP servers in
  Copilot** policy governs it; use the tool call's recorded output from a rehearsal, or skip to the
  activity.
- **Copilot Chat offers no custom agents.** Paste the agent file from `completed/` and reload the
  window.

## How it relates to the activity

[Activity 04](../../activities/04-customize-copilot-for-the-project/README.md) builds the same four kinds
of file for the Case Law Research Service, generating each one in Ask. Students write the prompts:
they correct the generated repository instructions themselves, derive the test conventions from the
test files, and generate the skill and the agent from the architecture docs and ADRs. They check the
instructions in the files a response read, compare a skill run with the skill's steps, and have the
agent find a breach of the citations decision that the tests don't catch. Its optional task compares
the GitHub MCP server's default tools with a read-only toolset.

## Reference

- [Repository and Path-Specific Custom Instructions](../../docs/module-04-cli-customization-and-team-management/05-custom-instructions.md)
- [Reusable Prompt Files and Skills](../../docs/module-04-cli-customization-and-team-management/06-reusable-prompt-files-and-skills.md)
- [Custom Agents](../../docs/module-04-cli-customization-and-team-management/07-custom-agents.md)
- [Model Context Protocol Servers](../../docs/module-04-cli-customization-and-team-management/08-model-context-protocol-servers.md)

## Glossary

- **ADR** (architecture decision record): a short document that records one design decision, its context, and its consequences.
- **CLI** (command-line interface): a program used by typing commands in a terminal, such as the GitHub Copilot CLI (`copilot`).
- **MCP** (Model Context Protocol): an open protocol that lets an AI tool call external tools and read external data through servers.
- **OAuth** (Open Authorization): a standard sign-in flow in which a service gets permission to act for you without receiving your password.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
