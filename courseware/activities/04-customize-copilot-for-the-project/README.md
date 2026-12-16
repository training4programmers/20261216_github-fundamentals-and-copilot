# Activity 04: Customize Copilot for the Project

**VS Code version** · [Copilot CLI version](README-CLI.md)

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

Teach Copilot the Case Law Research Service's conventions and show each customization taking effect.

## Prerequisites

- The setup from [Your Lab Environment](../../docs/module-01-foundations-and-the-editor/14-your-lab-environment.md).
- [Repository and Path-Specific Custom Instructions](../../docs/module-04-cli-customization-and-team-management/05-custom-instructions.md), [Reusable Prompt Files and Skills](../../docs/module-04-cli-customization-and-team-management/06-reusable-prompt-files-and-skills.md), [Custom Agents](../../docs/module-04-cli-customization-and-team-management/07-custom-agents.md), and [Model Context Protocol Servers](../../docs/module-04-cli-customization-and-team-management/08-model-context-protocol-servers.md) (for the optional task).

## Skills Practiced

- Writing instructions and checking them against the code.
- Showing that a customization is in use.
- Writing a skill that adds an endpoint the team's way.
- Writing a read-only custom agent that reviews code against architecture decision records ([ADRs](#glossary)).

## Instructions

Do this work in this activity's `end` folder, open in Visual Studio Code ([VS Code](#glossary)). It holds the Case Law Research Service as the team has it. `solution/` shows one good answer: the same folder at the end of this activity. Copilot's output varies, so compare what it covers, not how it's written.

Create each file in the Explorer with **New File** and its full path; that creates the folders too.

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

2. Open the Chat view in **Ask**. Attach `README.md`, `docs/ARCHITECTURE.md`, and the `docs/adr` folder (type `#` in the chat box and pick each one, or use **Add Context**). Write a prompt for a `.github/copilot-instructions.md` of under 60 lines, from those files only: what the service is, its Windows commands, the layers and where rules live, the conventions every change follows, and one line per ADR that points at its file.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Write the contents of .github/copilot-instructions.md for this service, using only the attached files. Include: what the service is; the Windows commands to set up, test, lint, check dependencies, and run it; the layers and where business rules live; the conventions every change must follow; and one line per ADR naming the decision and its file, without copying the ADR. Keep it under 60 lines, in Markdown, with no statement the attached files don't support.
   ```

   </details>

3. Create `.github/copilot-instructions.md` and paste the answer in.
4. Check the file's commands, folders, and ADR lines against the code. Correct or delete what's wrong, and trim it under 60 lines.
5. In a new Ask chat with no files attached, ask where a new service method gets the current time, how it reports a missing case, and which instruction file the answer follows. Expand **Completed *n* steps** or **References**.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Where should a new service method get the current time, and how should it report a case that doesn't exist? Name the instruction file your answer follows.
   ```

   </details>

**Expected:**
- `42 passed`.
- The file is under 60 lines, its commands match the app's `README.md`, and its folders and ADR lines match the code.
- The answer names the injected clock and the problem-details errors, and its **Completed *n* steps** line or **References** lists `copilot-instructions.md`, or the answer names it.

<details>
<summary>Hint: the file isn't listed</summary>

Confirm the path is `.github/copilot-instructions.md` at the root of the `end` folder, and start a new chat.

</details>

### Task 2: Path-specific instructions

1. In Ask, attach `tests/conftest.py`, `tests/support.py`, and `tests/test_courts_api.py`. Write a prompt for `.github/instructions/tests.instructions.md`: front matter with a `description` and `applyTo: "tests/**"`, then the conventions these files show, as short rules.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Write .github/instructions/tests.instructions.md for the tests in this repository, from the attached files only. Start with front matter containing a description and applyTo: "tests/**". Then list the conventions as short rules: where fixtures and helpers live, how time is handled, how endpoints are tested, how errors are asserted, what the test data may contain, and one behavior per test.
   ```

   </details>

2. Create the file, paste the answer in, and check each rule against the three test files. Remove a rule none of them follows.
3. In a new Ask chat, attach `tests/test_courts_api.py` and ask for one more `GET /courts/{court_id}` test for a court the existing tests don't cover, and for the instruction files it followed. Expand **Completed *n* steps** or **References**. Check the test against the rules; don't add it to the file.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Write one more test for tests/test_courts_api.py that checks GET /courts/{court_id} for a court the existing tests don't cover. Name the instruction files you followed.
   ```

   </details>

**Expected:**
- The new test uses the `client` fixture, has a descriptive name, and asserts specific values.
- The **Completed *n* steps** line or **References** lists `tests.instructions.md`, or the answer names it.

### Task 3: A skill

1. In Ask, attach `docs/ARCHITECTURE.md`, the `docs/adr` folder, and the `src/caselaw/api` folder. Write a prompt for `.github/skills/new-endpoint/SKILL.md`: front matter with `name: new-endpoint`, a `description` that says when to use it, and an `argument-hint`; then the files to read first and the steps to add an endpoint, from the route to tests through `client` and the README example and CHANGELOG line.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Write .github/skills/new-endpoint/SKILL.md for adding an endpoint to this service, from the attached files only. Front matter: name new-endpoint, a description saying when to use the skill, and an argument-hint. Body: the files to read first, then numbered steps in layer order covering the route in api/, the service, the repository, the schema, errors that follow the ADRs, tests through the client fixture, an example call under Run the service in README.md, and a line under Unreleased in CHANGELOG.md.
   ```

   </details>

2. Create the file, paste the answer in, and check that `name` equals the folder name and each step names a file that exists.
3. In a new Ask chat, type `/`, find `new-endpoint`, and run it for an endpoint the service doesn't have:

   ```text
   /new-endpoint GET /cases/{case_id}/cited-references: the cases that this case treats, newest decision first, 404 case_not_found for an unknown case
   ```

4. Compare the answer with the skill's steps. Don't apply it.

**Expected:**
- `/new-endpoint` appears in the list.
- The answer takes your skill's steps in order, adds the route to `api/cases.py`, answers 404 `case_not_found` for an unknown case, tests through `client`, and adds a README example and a CHANGELOG line.

<details>
<summary>Hint: the skill isn't listed</summary>

Check that the file is named `SKILL.md`, and start a new chat. If the skill is still missing, attach `SKILL.md`, paste the endpoint line, and ask Copilot to follow its steps. If **Chat: Open Customizations** doesn't list the skill either, your enterprise may block project skills and agents (the managed setting `strictPluginOnlyCustomization`, or VS Code's `ChatStrictPluginOnlyCustomization` device policy). VS Code's policy can block Task 1's and Task 2's files too. Tell your instructor.

</details>

### Task 4: A read-only custom agent

1. In Ask, attach the `docs/adr` folder. Write a prompt for `.github/agents/adr-reviewer.agent.md`: front matter with `name`, `description`, and `tools: ['read', 'search']`, then instructions to review named files against each ADR and report violations with file, line, and ADR number, without editing anything.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Write .github/agents/adr-reviewer.agent.md, from the attached ADRs only. Front matter: name adr-reviewer, a description, and tools: ['read', 'search']. Instructions: review the files I name against each ADR in docs/adr, report each violation with the file, the line, the ADR number, and what the ADR requires, say when a file complies, and never edit files or run commands.
   ```

   </details>

2. Create the file, paste the answer in, and confirm the `tools` line lists only read and search.
3. In `src/caselaw/api/cases.py`, break the citations decision where the tests don't check it: in `citing_references`, change `citing_case_citation=citing.citation,` to `citing_case_citation=" ".join(citing.citation.split()),`. Save it, and run the tests:

   **Windows** (PowerShell):

   ```powershell
   .venv\Scripts\python -m pytest -q
   ```

   **macOS** (zsh):

   ```bash
   .venv/bin/python -m pytest -q
   ```

4. Choose **adr-reviewer** in the agents dropdown, where you choose Ask, and ask it to review `cases.py`.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Review src/caselaw/api/cases.py against the ADRs.
   ```

   </details>

5. Undo the change and save the file.
6. Create `notes/04-customize-copilot-for-the-project.md` and record your corrections to the generated instructions, how each customization showed it was applied, and the reviewer's finding.

**Expected:**
- With the change, the tests still show `42 passed`.
- The report names `src/caselaw/api/cases.py`, the line you changed, and ADR 0001.
- The agent changes nothing; fixes appear in words.

<details>
<summary>Hint: the agents dropdown has no custom agents</summary>

If agent mode is off or your enterprise blocks project agents (Task 3's hint), review in Ask instead: attach `adr-reviewer.agent.md`, `cases.py`, and the `docs/adr` folder, and ask for a review that follows the agent file.

</details>

<details>
<summary>Hint: the review finds nothing</summary>

In the same chat, ask whether `cases.py` formats citation text, then check that your agent file lists ADR 0001's rule.

</details>

### Optional Task: A read-only GitHub Model Context Protocol toolset (MCP servers in Copilot and agent mode)

Do this task if your organization enables Model Context Protocol ([MCP](#glossary)) servers in Copilot and agent mode. It adds nothing to `solution/`.

1. Create `.mcp.json` at the folder's root with the remote GitHub server:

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

2. Start the server from **Chat: Open Customizations**, under **MCP Servers**, and sign in with your company GitHub account. Note how many tools it lists and which write to GitHub.
3. In a new **Agent** chat, write a prompt that has the server summarize each open issue in a repository in your organization in one line, and change nothing. Read each tool call before allowing it.

   <details>
   <summary>Possible prompt</summary>

   ```text
   Use the GitHub MCP server to list the open issues in <OWNER>/<REPO> and summarize each one in one line. Don't create, change, or comment on anything.
   ```

   </details>

4. Change the uniform resource locator ([URL](#glossary)) in `.mcp.json` to `https://api.githubcopilot.com/mcp/x/issues/readonly`, save the file, and restart the server. Note its tool count, and send the same prompt in a new Agent chat.
5. In your notes, record the two tool counts and which URL you'd commit for this task, and why.

**Expected:** the read-only issues server lists fewer tools and none that writes, and the answer still cites the issues.

When you're done, email your instructor.

## Requirements

- [ ] `.github/copilot-instructions.md` is under 60 lines, with commands, folders, and ADR lines true of the code.
- [ ] `.github/instructions/tests.instructions.md` has `applyTo: "tests/**"`, and a response about tests lists or names it.
- [ ] A run of `.github/skills/new-endpoint/SKILL.md` follows its steps.
- [ ] `.github/agents/adr-reviewer.agent.md` has read-only tools and reported the citation change without editing.
- [ ] The citation change is undone.
- [ ] `notes/04-customize-copilot-for-the-project.md` records your corrections and the evidence for each customization.

## Reference

- [Demo 04: Customizing Copilot](../../demos/04-customizing-copilot/)
- [Module 4 chapters](../../docs/module-04-cli-customization-and-team-management/)
- [Customization in VS Code](https://code.visualstudio.com/docs/agent-customization/overview)
- [GitHub Copilot documentation](https://docs.github.com/copilot)

## Glossary

- **ADR** (architecture decision record): a short document that records one design decision, its context, and its consequences.
- **MCP** (Model Context Protocol): an open protocol that lets an AI tool call external tools and read external data through servers.
- **URL** (uniform resource locator): the address of a resource on the web.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
