# Activity 04: Customize Copilot for the Project

[VS Code version](README.md) · **Copilot CLI version**

## Setup

Open this activity's `end` folder in Visual Studio Code ([VS Code](#glossary)) with **File > Open Folder**, and trust it when asked: `$HOME\copilot-class\activities\04-customize-copilot-for-the-project\end` on Windows, or `~/copilot-class/activities/04-customize-copilot-for-the-project/end` on macOS. Open a terminal with **Terminal > New Terminal**, so it starts in that folder, then create the virtual environment and install the packages, one command at a time.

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

Teach Copilot the Case Law Research Service's conventions and show each customization taking effect in the Copilot command-line interface ([CLI](#glossary)).

## Prerequisites

- The setup from [Your Lab Environment](../../docs/module-01-foundations-and-the-editor/14-your-lab-environment.md).
- The Copilot CLI, installed from the Student Machine Setup sheet, and your organization's **Copilot CLI** policy turned on. If either is missing, do the [VS Code version](README.md).
- [Interactive Sessions and Common Commands](../../docs/module-04-cli-customization-and-team-management/02-interactive-sessions-and-commands.md), [Repository and Path-Specific Custom Instructions](../../docs/module-04-cli-customization-and-team-management/05-custom-instructions.md), [Reusable Prompt Files and Skills](../../docs/module-04-cli-customization-and-team-management/06-reusable-prompt-files-and-skills.md), [Custom Agents](../../docs/module-04-cli-customization-and-team-management/07-custom-agents.md), and [Model Context Protocol Servers](../../docs/module-04-cli-customization-and-team-management/08-model-context-protocol-servers.md) (for the optional task).

## Skills Practiced

- Writing instructions and checking them against the code.
- Showing that a customization is in use.
- Writing a skill that adds an endpoint the team's way.
- Writing a read-only custom agent that reviews code against architecture decision records ([ADRs](#glossary)).

## Instructions

Do this work in this activity's `end` folder, open in Visual Studio Code ([VS Code](#glossary)), with the Copilot command-line interface ([CLI](#glossary)) running in a VS Code terminal. It holds the Case Law Research Service as the team has it. `solution/` shows one good answer: the same folder at the end of this activity. Copilot's output varies, so compare what it covers, not how it's written.

Read each edit or command Copilot proposes, then answer **Yes**, or **No, and tell Copilot what to do differently**; never choose "don't ask again". The CLI reads instruction files, skills, and agents when a session starts, so after Copilot creates one, exit with `/exit` and start `copilot` again.

### Task 1: Repository instructions

1. In the terminal from [Setup](#setup), run the tests:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

2. Open a second terminal with **Terminal > New Terminal**, and start the CLI in the `end` folder:

   ```powershell
   copilot
   ```

   Trust the folder when asked. If it asks you to sign in, run `/login`.
3. In the session, write a prompt that has Copilot create `.github/copilot-instructions.md` of under 60 lines from `README.md`, `docs/ARCHITECTURE.md`, and the `docs/adr` folder only, each mentioned with `@`: what the service is, its Windows commands, the layers, the conventions, and one line per ADR that points at its file. Read the proposed file and answer **Yes**.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Using only @README.md, @docs/ARCHITECTURE.md, and the ADRs in @docs/adr, create .github/copilot-instructions.md. Include: what the service is; the Windows commands to set up, test, lint, check dependencies, and run it; the layers and where business rules live; the conventions every change must follow; and one line per ADR naming the decision and its file, without copying the ADR. Keep it under 60 lines, in Markdown, with no statement those files don't support. Don't change any other file.
   ```

   </details>

4. Check the file's commands, folders, and ADR lines against the code. Correct or delete what's wrong in the editor, and trim it under 60 lines.
5. Exit the session with `/exit` and start it again:

   ```powershell
   copilot
   ```

6. List the instruction files the session loaded:

   ```text
   /instructions
   ```

7. Ask where a new service method gets the current time, how it reports a missing case, and which instruction file the answer follows. Say not to change files.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Where should a new service method get the current time, and how should it report a case that doesn't exist? Name the instruction file your answer follows. Don't change any files.
   ```

   </details>

**Expected:**
- `42 passed`.
- The file is under 60 lines, its commands match the app's `README.md`, and its folders and ADR lines match the code.
- `/instructions` lists `copilot-instructions.md`, and the answer names the injected clock and the problem-details errors and names that file.

<details>
<summary>Hint: the CLI won't start or won't sign in</summary>

If `copilot` isn't recognized, or the CLI reports that your organization turned it off, do the [VS Code version](README.md). If it asks you to sign in, run `/login` and finish in the browser.

</details>

<details>
<summary>Hint: the file isn't listed</summary>

Confirm the path is `.github/copilot-instructions.md` at the root of the `end` folder, exit the session, and start `copilot` again from that folder.

</details>

### Task 2: Path-specific instructions

1. Write a prompt that has Copilot create `.github/instructions/tests.instructions.md` from `tests/conftest.py`, `tests/support.py`, and `tests/test_courts_api.py`, each mentioned with `@`: front matter with a `description` and `applyTo: "tests/**"`, then the conventions these files show, as short rules.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Using only @tests/conftest.py, @tests/support.py, and @tests/test_courts_api.py, create .github/instructions/tests.instructions.md. Start with front matter containing a description and applyTo: "tests/**". Then list the conventions as short rules: where fixtures and helpers live, how time is handled, how endpoints are tested, how errors are asserted, what the test data may contain, and one behavior per test. Don't change any other file.
   ```

   </details>

2. Check each rule against the three test files in the editor. Remove a rule none of them follows.
3. Exit the session, start it again, and list the instruction files:

   ```powershell
   copilot
   ```

   ```text
   /instructions
   ```

4. Ask for one more `GET /courts/{court_id}` test for a court the existing tests don't cover, mentioning `tests/test_courts_api.py`, and for the instruction files it followed. Have it show the test in the answer and not change files; answer **No** to any edit request. Check the test against the rules.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Write one more test for @tests/test_courts_api.py that checks GET /courts/{court_id} for a court the existing tests don't cover. Show it in your answer and don't change any files. Name the instruction files you followed.
   ```

   </details>

**Expected:**
- `/instructions` lists `tests.instructions.md`.
- The new test uses the `client` fixture, has a descriptive name, and asserts specific values.
- The answer names `tests.instructions.md`, and no file changed.

### Task 3: A skill

1. Write a prompt that has Copilot create `.github/skills/new-endpoint/SKILL.md` from `docs/ARCHITECTURE.md`, the `docs/adr` folder, and the `src/caselaw/api` folder, each mentioned with `@`: front matter with `name: new-endpoint`, a `description` that says when to use it, and an `argument-hint`; then the files to read first and the steps to add an endpoint, from the route to the tests, README example, and CHANGELOG line.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Using only @docs/ARCHITECTURE.md, @docs/adr, and @src/caselaw/api, create .github/skills/new-endpoint/SKILL.md for adding an endpoint to this service. Front matter: name new-endpoint, a description saying when to use the skill, and an argument-hint. Body: the files to read first, then numbered steps in layer order covering the route in api/, the service, the repository, the schema, errors that follow the ADRs, tests through the client fixture, an example call under Run the service in README.md, and a line under Unreleased in CHANGELOG.md. Don't change any other file.
   ```

   </details>

2. Check that `name` equals the folder name and each step names a file that exists.
3. Exit the session, start it again, and list the skills:

   ```powershell
   copilot
   ```

   ```text
   /skills
   ```

4. Run the skill for an endpoint the service doesn't have. Answer **No** to any edit request.

   ```text
   /new-endpoint GET /cases/{case_id}/cited-references: the cases that this case treats, newest decision first, 404 case_not_found for an unknown case. Describe the changes in your answer and don't edit files.
   ```

5. Compare the answer with the skill's steps.

**Expected:**
- `/skills` lists `new-endpoint`.
- The answer takes your skill's steps in order, adds the route to `api/cases.py`, answers 404 `case_not_found` for an unknown case, tests through `client`, and adds a README example and a CHANGELOG line.
- No file changed.

<details>
<summary>Hint: the skill isn't listed</summary>

Check that the file is named `SKILL.md` and that its folder name equals `name`, then exit the session and start `copilot` again. If it's still missing, your enterprise may block project skills and agents (the managed setting `strictPluginOnlyCustomization`). Tell your instructor.

</details>

### Task 4: A read-only custom agent

1. Write a prompt that has Copilot create `.github/agents/adr-reviewer.agent.md` from the `docs/adr` folder, mentioned with `@`: front matter with `name`, `description`, and `tools: ['read', 'search']`, then instructions to review named files against each ADR and report violations with file, line, and ADR number, without editing anything.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Using only the ADRs in @docs/adr, create .github/agents/adr-reviewer.agent.md. Front matter: name adr-reviewer, a description, and tools: ['read', 'search']. Instructions: review the files I name against each ADR in docs/adr, report each violation with the file, the line, the ADR number, and what the ADR requires, say when a file complies, and never edit files or run commands. Don't change any other file.
   ```

   </details>

2. Confirm in the editor that the `tools` line lists only read and search.
3. In `src/caselaw/api/cases.py`, break the citations decision where the tests don't check it: in `citing_references`, change `citing_case_citation=citing.citation,` to `citing_case_citation=" ".join(citing.citation.split()),`. Save it, and run the tests in the first terminal:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

4. Exit the session and start the CLI with the agent:

   ```powershell
   copilot --agent adr-reviewer
   ```

5. Ask it to review `cases.py`. Answer **No** to any edit or command request.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Review @src/caselaw/api/cases.py against the ADRs.
   ```

   </details>

6. Undo the change in the editor and save the file.
7. Create `notes/04-customize-copilot-for-the-project.md` in the Explorer and record your corrections to the generated instructions, how each customization showed it was applied, and the reviewer's finding.

**Expected:**
- With the change, the tests still show `42 passed`.
- The report names `src/caselaw/api/cases.py`, the line you changed, and ADR 0001.
- The agent changes nothing; fixes appear in words.

<details>
<summary>Hint: the agent isn't found</summary>

Check the file's path and name, and that your enterprise doesn't block project agents (Task 3's hint). Then start `copilot`, and review in the session: mention `@.github/agents/adr-reviewer.agent.md`, `@src/caselaw/api/cases.py`, and `@docs/adr`, and ask for a review that follows the agent file.

</details>

<details>
<summary>Hint: the review finds nothing</summary>

In the same session, ask whether `cases.py` formats citation text, then check that your agent file lists ADR 0001's rule.

</details>

### Optional Task: A read-only GitHub Model Context Protocol toolset (MCP servers in Copilot)

Do this task if your organization enables Model Context Protocol ([MCP](#glossary)) servers in Copilot. It adds nothing to `solution/`.

1. In a session, list the servers and their tools, and note which tools write to GitHub:

   ```text
   /mcp
   ```

2. Write a prompt that has the built-in GitHub server summarize each open issue in a repository in your organization in one line, and change nothing. Read each tool call before answering **Yes**.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Use the GitHub MCP server to list the open issues in <OWNER>/<REPO> and summarize each one in one line. Don't create, change, or comment on anything.
   ```

   </details>

3. Create `.mcp.json` at the folder's root with the read-only issues server, and exit the session:

   ```json
   {
     "mcpServers": {
       "github-readonly": {
         "type": "http",
         "url": "https://api.githubcopilot.com/mcp/x/issues/readonly"
       }
     }
   }
   ```

4. Start the CLI again:

   ```powershell
   copilot
   ```

   Run `/mcp` and sign in with your company GitHub account if asked. Note the new server's tools, and send the same prompt, naming `github-readonly`.

5. In your notes, record both tool lists and which server you'd commit for this task, and why.

**Expected:** the read-only issues server lists fewer tools and none that writes, and the answer still cites the issues.

When you're done, email your instructor.

## Requirements

- [ ] `.github/copilot-instructions.md` is under 60 lines, with commands, folders, and ADR lines true of the code.
- [ ] `.github/instructions/tests.instructions.md` has `applyTo: "tests/**"`, and `/instructions` lists it.
- [ ] A run of `.github/skills/new-endpoint/SKILL.md` follows its steps.
- [ ] `.github/agents/adr-reviewer.agent.md` has read-only tools and reported the citation change without editing.
- [ ] The citation change is undone.
- [ ] `notes/04-customize-copilot-for-the-project.md` records your corrections and the evidence for each customization.

## Reference

- [Demo 04: Customizing Copilot](../../demos/04-customizing-copilot/)
- [Module 4 chapters](../../docs/module-04-cli-customization-and-team-management/)
- [GitHub Copilot CLI](https://github.com/github/copilot-cli)
- [GitHub Copilot documentation](https://docs.github.com/copilot)

## Glossary

- **ADR** (architecture decision record): a short document that records one design decision, its context, and its consequences.
- **CLI** (command-line interface): a program used by typing commands in a terminal, such as the GitHub Copilot CLI (`copilot`).
- **MCP** (Model Context Protocol): an open protocol that lets an AI tool call external tools and read external data through servers.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
