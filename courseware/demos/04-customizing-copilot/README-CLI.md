# Demo 04: Customizing Copilot

[VS Code version](README.md) · **Copilot CLI version**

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

- **Repository instructions.** `.github/copilot-instructions.md` applies to every request.
  Each statement in it is checked against the code, and it points at the architecture decision
  records ([ADRs](#glossary)) instead of copying them.
- **Path-specific instructions.** A `.instructions.md` file with an `applyTo` glob applies only when
  files matching the glob are in play.
- **Skills.** `.github/skills/<name>/SKILL.md` holds a repeatable procedure. A prompt runs it as
  `/<name>`, or Copilot loads it when a request matches its description. The same skills serve
  Visual Studio Code ([VS Code](#glossary)), code review, and the cloud agent.
- **Custom agents.** `.github/agents/<name>.agent.md` fixes a role and its tools. A reviewer limited
  to `read` and `search` can't edit.
- **Model Context Protocol ([MCP](#glossary)) servers.** A workspace-root `.mcp.json` connects
  Copilot to an MCP server, here the remote GitHub server.
- **Evidence.** In the GitHub Copilot command-line interface ([CLI](#glossary)), `/instructions` lists
  the instruction files loaded, `/skills` the skills, and `/agent` the agents. The CLI reads them
  when a session starts.
- Instructions don't apply to inline suggestions.

## Before the demo

VS Code has the `live` folder open, set up for the lab commands, with one terminal for those commands
and a second running `copilot` in `live`, signed in and with the folder trusted.

## Demo trail

1. **Add the repository instructions.** In the Explorer, create `.github/copilot-instructions.md`, paste
   the content of `completed/.github/copilot-instructions.md` into it, and save it.

2. **Interactive mode, Auto (listed as Copilot Fusion) or a balanced-tier model: check the file against
   the code.** In the session, send:

   ```text
   Check every statement in @.github/copilot-instructions.md against the code and tests, and correct each one they contradict. Commands run with the Python in the folder's .venv: .venv\Scripts\python -m pytest and .venv\Scripts\python -m ruff check. Deadlines move past weekends only: see roll_past_weekend in @src/dockets/services/deadline_rules.py, and the service has no holiday calendar. Court dates are dates, not timestamps: see @docs/adr/0004-court-dates-are-calendar-dates.md. List each change with the file and line that justify it.
   ```

   Read each edit and answer **Yes**.

   **Good:**
   - Each change it lists cites a file and line, or it reports that no statement needs one.
   - The commands use `.venv\Scripts\python`.
   - No statement says holidays are handled or that court dates carry a time.
   - **No** to any edit that doesn't cite a file and line.

3. **Add a path-specific instructions file.** In the Explorer, create
   `.github/instructions/rules.instructions.md`, paste the content of
   `completed/.github/instructions/rules.instructions.md` into it, and save it.

4. **Interactive mode, new session, Auto or a balanced-tier model: see which instructions apply.**
   Exit the session with `/exit` and start it again:

   ```powershell
   copilot
   ```

   ```text
   /instructions
   ```

   **Good:**
   - The list includes `copilot-instructions.md` and `rules.instructions.md`.

   Send:

   ```text
   What rules must a change to @src/dockets/services/deadline_rules.py follow? Name the instruction file each rule comes from. Don't change any files.
   ```

   Run `/clear`, then send:

   ```text
   What rules must a change to @src/dockets/api/matters.py follow? Name the instruction file each rule comes from. Don't change any files.
   ```

   **Good:**
   - The first answer names both `copilot-instructions.md` and `rules.instructions.md`.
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

   Exit the session and start it again:

   ```powershell
   copilot
   ```

   ```text
   /skills
   ```

   **Good:**
   - The list includes `add-deadline-rule`.

6. **Interactive mode, new session, Auto or a balanced-tier model: run the skill.**

   ```text
   /add-deadline-rule order compliance_due 30
   ```

   Answer **Yes** to each command and each edit.

   **Good:**
   - A `skill(add-deadline-rule)` line appears before the first edit.
   - The session edits `config.py`, `tests/test_deadline_rules.py`, `README.md`,
     `docs/ARCHITECTURE.md`, and `CHANGELOG.md`, and leaves `deadline_rules.py` unchanged.
   - `order` leaves the list of entry types that create no deadline.
   - If it also renames `test_an_order_creates_no_deadline` in `tests/test_entries_api.py`, keep that.
   - The new rule is `compliance-30d`, and the test expects 2026-05-07 for a service on 2026-04-07.

7. **Run the tests** in the first terminal.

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

   Exit the session and start the CLI with the agent:

   ```powershell
   copilot --agent deadline-reviewer
   ```

   **Interactive mode, the agent chosen, Auto or a balanced-tier model:** send:

   ```text
   Review the new compliance-30d rule in @src/dockets/config.py and @tests/test_deadline_rules.py, and the rows added for it in @README.md and @docs/ARCHITECTURE.md.
   ```

   **Good:**
   - The agent answers as a reviewer and cites ADRs or the rules file by name.
   - It proposes fixes in text; no edit request appears.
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

   Exit the session and start it again:

   ```powershell
   copilot
   ```

   ```text
   /mcp
   ```

   Sign in in the browser with Open Authorization ([OAuth](#glossary)) if asked. In interactive mode
   with Auto or a balanced-tier model, send:

   ```text
   Use the GitHub MCP server to find the latest release of the fastapi/fastapi repository. Compare it with the fastapi version pinned in @requirements.txt, and say whether the pin is behind. Don't change any files.
   ```

   Answer **Yes** to the server's tool call.

   **Good:**
   - `/mcp` lists the `github` server and its tools.
   - A tool call from the GitHub server appears in the session and waits for approval.
   - The answer names the latest release's tag and the pinned version from `requirements.txt`.
   - No file changes.

## If Copilot does something different

- **A customization file isn't listed.** Check the file's path and, for an instructions file, its `applyTo`
  glob. Exit the session, start `copilot` again, and check the list. Paste the same file from `completed/`.
- **`/skills` doesn't list `add-deadline-rule`.** Check that the folder name matches `name` in the front
  matter, then start a new session. Paste `completed/.github/skills/add-deadline-rule/SKILL.md`.
- **The skill run changes more files than step 6 lists.** Answer **No** to the extra edits other than a
  renamed `test_an_order_creates_no_deadline`, or press Esc twice, choose **Conversation + files**, and
  paste the changed files from `completed/`.
- **The MCP server doesn't start or the tool call is blocked.** The organization's **MCP servers in
  Copilot** policy governs it; use the tool call's recorded output from a rehearsal, or skip to the
  activity.
- **`copilot --agent deadline-reviewer` can't find the agent.** Paste the agent file from `completed/`
  and start the session again.

## How it relates to the activity

[Activity 04, Copilot CLI version](../../activities/04-customize-copilot-for-the-project/README-CLI.md)
builds the same four kinds of file for the Case Law Research Service, generating each one in a CLI
session. Students write the prompts: they correct the generated repository instructions themselves,
derive the test conventions from the test files, and generate the skill and the agent from the
architecture docs and ADRs. They check each customization with `/instructions`, `/skills`, and the
agent's report, compare a skill run with the skill's steps, and have the agent find a breach of the
citations decision that the tests don't catch. Its optional task compares the GitHub MCP server's
default tools with a read-only toolset.

## Reference

- [Interactive Sessions and Common Commands](../../docs/module-04-cli-customization-and-team-management/02-interactive-sessions-and-commands.md)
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
