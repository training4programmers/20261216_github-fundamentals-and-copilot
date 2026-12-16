# Teaching Guide: GitHub Fundamentals and Copilot

The course profile, `AGENTS.course.md` at the root of the course repository, holds the design rules;
this guide is the running order and the logistics. The [Deployment Guide](DEPLOYMENT-GUIDE.md) covers
the course repository and the class zip.

---

## How the pieces fit

| Artifact | Role in the room |
|---|---|
| [Slides](../slides/) | One deck: a short welcome section, then Modules 1 to 4. Each module ends with its demo, a *Your Turn* slide for its lab, and a summary. GitHub flow, Codespaces, Copilot on GitHub.com, and the Copilot CLI are presented on the slides, with no demo of their own; the docs cover them, and every lab has a Copilot CLI version |
| [Demos](../demos/) | Four instructor demos on the Court Docket Service, one per module, each in its demo's `live` folder. Each has a VS Code trail (`README.md`) and a Copilot CLI trail (`README-CLI.md`); the instructor performs either, or both |
| [Activities](../activities/) | Four independent labs on the Case Law Research Service, one per module, each in its own `end` folder on the student's machine. Each has a VS Code version (`README.md`) and a Copilot CLI version (`README-CLI.md`), and students choose per lab |
| [Docs](../docs/) | The reference behind each module, one chapter per outline topic, with the GH-300 domain map |

Two to three weeks before class, send the client's coordinator the three handouts from [`outline/pdf/`](../outline/pdf/): the course outline, the Student Machine Setup sheet for every student, and the GitHub Admin Setup sheet for the organization's GitHub administrator ([Deployment Guide](DEPLOYMENT-GUIDE.md)).

---

## The day

| Block | Content |
|---|---|
| 0 | Welcome and class files (welcome slides, then the class zip and the Copilot sign-in, no slides) |
| 1 | Module 1: GitHub essentials, how Copilot works, responsible AI |
| 2 | Module 1: Copilot in the editor (Demo 01, Activity 01) |
| 3 | Module 2: Prompt Engineering and Context (Demo 02, Activity 02) |
| 4 | Module 3: Testing, Documentation, and Copilot on GitHub.com (Demo 03, Activity 03) |
| 5 | Module 4: the Copilot CLI, customization, and team management |
| 6 | Module 4: Demo 04, Activity 04, and the wrap-up |

Class times and breaks are in the [course README](../../README.md), the class zip's Home page.

---

## Block map

| Block | Deck | Demo (VS Code, Copilot CLI, or both) | Activity (the version each student chooses) |
|---|---|---|---|
| 0 | Welcome | n/a | n/a (class files and sign-in) |
| 1 | Module 1: GitHub essentials, How Copilot Works, Responsible AI | n/a | n/a |
| 2 | Module 1: Copilot in the Editor, then Demo & Practice | Demo 01 | Activity 01 |
| 3 | Module 2 | Demo 02 | Activity 02 |
| 4 | Module 3 | Demo 03 | Activity 03 |
| 5 | Module 4: the Copilot CLI, Customizing Copilot, Managing Copilot for Teams | n/a | n/a |
| 6 | Module 4: Demo & Practice with the summary, then the wrap-up | Demo 04 | Activity 04 |

Each demo has a VS Code trail and a Copilot CLI trail that reach the same `completed` folder; the instructor performs one, or both in the same `live` folder after a reset. Each student chooses a lab's version, and can choose differently for each lab. Optional tasks aren't counted in a block. Students who finish the required tasks early do them in class, and the rest can do them afterwards. Every activity's `end` folder starts from the same app, so the labs are independent and a student who doesn't finish one lab starts the next with the class.

---

## Block 0: welcome and class files

1. The deck's welcome section: the goal, the day, and how the labs work.
2. Share the class zip. Students extract it to `$HOME\copilot-class`; in PowerShell, with the zip in their Downloads folder:

   ```powershell
   Expand-Archive -Path $HOME\Downloads\github-fundamentals-and-copilot.zip -DestinationPath $HOME\copilot-class
   ```

3. Students open `$HOME\copilot-class\index.html` in a browser, which holds the course offline, and confirm the Copilot sign-in in VS Code with their company account: the **Accounts** menu shows the account that holds the organization's seat, and the Chat view answers a short question. No slides cover these steps; Module 1's *Your Lab Environment* chapter describes the class folder and the lab setup.

A student whose sign-in fails keeps following the slides; fix it at the first break, before Activity 01, whose Setup section sets up the student's first lab folder. The common failures are under [Watch-outs](#watch-outs).

---

## Running the demos

Each demo runs in its demo's `live` folder from the class zip, set up as in [Before class](#before-class). VS Code shows only that folder. The CLI trail (`README-CLI.md`) runs `copilot` in a second terminal in the same folder, next to the terminal for the lab commands. When a step goes wrong, open the same file in the demo's `completed` folder and paste it into `live`; the trail continues from there. In Demo 01's steps 4 to 6, paste only the function or block the step changes, because the `completed` files already hold the overdue endpoint that steps 7 and 8 add. In step 3, type the lines from the step's blocks, because `upcoming_deadlines` in `completed` calls a helper that step 8 adds.

- **Rehearsal.** Demo 01 ends with a Plan and an Agent run, Demo 02 runs two Agent requests and two models, and Demo 04 runs three Agent requests, a custom-agent review, and an MCP sign-in. Time all four demos in rehearsal.
- **Demo 04** starts steps 1 and 3 by pasting the instructions files from its `completed` folder, the same way as a fallback.

No demo runs on GitHub.com: Modules 1, 3, and 4 present GitHub flow, Codespaces, and Copilot on GitHub.com on the slides, and the docs cover them in full. The Copilot CLI is both presented on the slides and performed in each demo's CLI trail.

---

## Demo preparation

**The demo organization.** A Copilot Business or Enterprise plan, a seat for the instructor's account, and these policies and settings on:

| Policy or setting | Used by |
|---|---|
| Copilot in the IDE: inline suggestions and next edit suggestions (with the seat), and chat (the **Copilot Chat in the IDE** policy) | Demos 01, 02, 03, 04 |
| The agent mode policy | Demos 01, 02, 04 |
| The **Copilot CLI** policy | The CLI trail of each demo |
| MCP servers in Copilot | Demo 04, step 9 |
| The enterprise's managed setting `strictPluginOnlyCustomization` left off, and VS Code's `ChatStrictPluginOnlyCustomization` device policy unset on the instructor machine, so project instructions, skills, and custom agents load | Demo 04 |

**The instructor machine.**

1. Set up the class files as in [Before class](#before-class).
2. In VS Code, sign in with the instructor account. In the chat, set the session target to **Copilot**, the permission level to **Manual permissions**, and the model to the one the demos name (or **Auto**, or **Copilot Fusion** where it replaces Auto). Increase the editor and terminal font sizes.
3. Demo 04, step 9 calls the GitHub MCP server. The server asks for an OAuth sign-in the first time it starts; sign in once during rehearsal, and take a screenshot of step 9's tool call and its result.
4. Install the Copilot CLI (Node.js 22 or later with npm, or WinGet) and sign in: run `copilot`, then `/login` if it asks. The CLI trails and the product checks below use it.
5. For each demo, keep a second terminal open in the demo's `live` folder, ready to run `copilot`, and trust the folder once in rehearsal so the folder trust prompt doesn't appear during the demo. The Copilot CLI policy must be on in the demo organization.

---

## Before class

Run the demos and the activities from the class zip, as the students do. Nothing is staged in git.

1. Extract the class zip, `github-fundamentals-and-copilot.zip`, to `$HOME\copilot-class`, so that folder holds `index.html` and the course's folders (`activities`, `demos`, and the rest). A deeper path can push a stage folder's `.venv` past Windows' path-length limit.
2. Set up each of the four activity `end` folders and the four demos' `live` folders, and run their tests once:

   ```powershell
   $classFiles = "$HOME\copilot-class"
   Get-ChildItem "$classFiles\activities\*\end", "$classFiles\demos\*\live" | ForEach-Object {
       Push-Location $_
       py -m venv .venv
       .venv\Scripts\python -m pip install -q -r requirements.txt
       .venv\Scripts\python -m pytest -q
       Pop-Location
   }
   ```

   **Expected:** `42 passed` four times (the activities), then `35 passed` four times (the demos).
3. Open each demo `live` folder once in VS Code and trust it, so the trust prompt doesn't appear during the demo.
4. To reset a demo or an activity after a rehearsal, delete its `live` or `end` folder, extract the same folder from the zip again, and set it up as in step 2. Rehearse from the class zip, not from a clone of the course repository: a clone also holds the maintainers' files, among them a root `AGENTS.md` that describes the answers and `.claude` agents that VS Code can list.

---

## Watch-outs

### Setup risks

- **The wrong account.** A student signed in to VS Code with a personal GitHub account uses a personal Copilot plan, outside the client's policies. In Block 0, each student checks the account in VS Code's **Accounts** menu.
- **No Copilot seat.** A student without a seat may be asked to sign up, or, on an account eligible for it, get Copilot Free, which answers but runs outside the organization's policies. The student's Copilot settings on GitHub.com (github.com/settings/copilot) name the organization that assigns the seat. The client's administrator assigns a missing seat.
- **Enterprise Managed Users** can't be invited to repositories outside their enterprise, so the class files come as a zip.
- **Python.** Each lab folder's `.venv` comes from the Python that `py` starts (normally the newest installed), which must be 3.11 or later; `py --version` reports it. Without `py`, students run `python -m venv .venv` instead.
- **Proxies and package mirrors.** pip reads a package mirror from `PIP_INDEX_URL`. Behind TLS inspection, pip 24.2 and later trust the Windows certificate store, where the proxy's root certificate usually is. A `.venv` made with Python 3.11, or with 3.12 before 3.12.5, starts with a pip older than 24.2, which uses only its own certificate bundle. There, set `PIP_CERT` to the proxy's root certificate file, or use Python 3.12.5 or later. VS Code needs the hosts on GitHub's Copilot allowlist; the Admin Setup sheet links it.
- **The wrong folder opened.** A student who opens `$HOME\copilot-class`, or any folder above an `end` folder, gives Copilot every solution. They close it and open the activity's `end` folder (or, to follow a demo, that demo's `live` folder).

### Features an organization may have off

Every lab's VS Code version has required tasks that use only inline suggestions, next edit suggestions, inline chat, and Ask. Its optional tasks name the feature they need. Every lab's Copilot CLI version needs the Copilot CLI installed and the **Copilot CLI** policy on.

| Feature off | What the student sees | What the student does |
|---|---|---|
| **Copilot Chat in the IDE**, or no seat | Chat doesn't answer, or says the account has no access | Tells the instructor: every lab needs chat. The client's administrator enables the policy or assigns the seat ([Setup risks](#setup-risks)) |
| Agent mode (the agent mode policy, or VS Code's `ChatAgentMode` device policy) | No **Agent** in the agents picker; Ask and the deprecated Edit remain | The required tasks as written, except Lab 04 Task 4, where the student uses its hint and reviews in Ask with the agent file attached; skip the optional Agent tasks in Labs 01, 02, and 03, and Lab 04's optional MCP task |
| MCP servers in Copilot | Servers in `.mcp.json` don't start, and neither does the Copilot CLI's built-in GitHub MCP server | Skip Lab 04's optional MCP task |
| Copilot CLI (not installed, or the **Copilot CLI** policy is off) | `copilot` isn't found, or reports that the policy doesn't allow it | The VS Code version of each lab; the instructor performs the VS Code trail of each demo |
| Next edit suggestions (VS Code's `CopilotNextEditSuggestions` device policy) | Ghost text only, no suggestions away from the cursor | Use ghost text and inline chat where a step names NES |
| Project customizations (the enterprise's managed setting `strictPluginOnlyCustomization`, or VS Code's `ChatStrictPluginOnlyCustomization` device policy, is on) | The skill and the custom agent that Lab 04 Tasks 3 and 4 add don't load. VS Code documents the block as covering workspace instructions too, so the instruction files from Tasks 1 and 2 may not apply either | Tasks 1 and 2 as written; for Tasks 3 and 4, the hints that attach `SKILL.md` or the `.agent.md` file in Ask |
| A model a step names | The model picker doesn't list it | Use a model the picker lists; Lab 02 compares any two |
| Copilot in the cloud, code review, Spaces, Codespaces | Nothing in the labs or demos | Nothing: Modules 1 and 3 present them on the slides |

### Product checks before each delivery

A week before each delivery (Copilot ships weekly), check these on a Business seat with every feature on, and again with agent mode, MCP, and the CLI off. Update the course if anything changed, and record the date in the profile's Currency section.

- [ ] VS Code: the current version, Copilot built in with nothing to install, the **Session Target** picker defaulting to **Copilot**, the agents (Ask, Agent, Plan), the permission levels, and the model picker (whether a Business seat sees **Auto** or **Copilot Fusion** in its place, Auto's efficiency, balance, and intelligence tiers, and how cost is shown), and switching the completions model from the Chat menu in the title bar (**Configure Inline Suggestions**, then **Change Completions Model**).
- [ ] Copilot seat: what github.com/settings/copilot shows for a seat from an organization, and for an account enrolled in Copilot Free (Block 0's sign-in check and the no-seat watch-out).
- [ ] Ask: the actions on a code block (apply to the file, insert at the cursor, insert into a new file, copy). Where a step relies on one, its fallback is copying the block into the file.
- [ ] Context: attaching a file by typing `#` and picking it, in Ask and in inline chat; whether a typed `#file:<path>` also attaches the file; and the collapsed **Completed *n* steps** line that lists what a response read.
- [ ] Inline chat: **Keep** and **Undo**, and whether it uses open tabs as context.
- [ ] Inline suggestions: ghost text, **Alt+\\** to request one, **Ctrl+Right** to accept a word, and next edit suggestions (**Tab**, then **Tab**). Demo 01's NES step across the tuples.
- [ ] Test Explorer (Module 3): which harness the Copilot fix on a failing test opens, and whether its proposal can change the test, the code, or both; and which harnesses offer `/setupTests`, `/fixTestFailure`, and `/doc` in the Chat view.
- [ ] Plan, then Agent: the hand-off after a plan is approved ("Implement the plan."), and whether Plan stays in the agents picker when agent mode is off.
- [ ] Instructions: what **+** next to **Workspace** under **Chat: Open Customizations** → **Instructions** creates for the Copilot harness, and whether a response shows the path-specific instructions file it used, under **Completed *n* steps** or in a **References** section (Lab 04, Demo 04 step 4).
- [ ] Skills: whether typing `/` lists the repository's skills in Ask and in Agent (where Ask doesn't, Lab 04 Task 3's hint attaches `SKILL.md`); `/new-endpoint` in Lab 04; whether `/add-deadline-rule order compliance_due 30` passes its arguments in Demo 04.
- [ ] Custom agents: whether a new `.agent.md` appears in the agents dropdown without a reload, and whether custom agents appear when agent mode is off.
- [ ] Project customizations: with the enterprise's managed setting `strictPluginOnlyCustomization` on, and again with VS Code's `ChatStrictPluginOnlyCustomization` device policy on: whether the instruction files from Lab 04's Tasks 1 and 2 load, what a student sees for Lab 04's skill and custom agent, whether the Task 3 and Task 4 hints still work, and whether the Copilot CLI's `/skills` and `/agent` still list the project's skill and agent (Lab 04's CLI version).
- [ ] MCP: `.mcp.json` with `"type": "http"` for the GitHub MCP server, its OAuth prompt, starting it from **MCP Servers** in **Chat: Open Customizations** and its browser sign-in, the tool-approval prompt, the read-only issues toolset (`https://api.githubcopilot.com/mcp/x/issues/readonly`) listing fewer tools and none that writes (Lab 04's optional MCP task), and, with the MCP policy off, that the Copilot CLI's built-in GitHub MCP server doesn't start either.
- [ ] Copilot CLI (Module 4): `copilot --version`, the `/model` picker (Auto is listed as Copilot Fusion), `/instructions`, `/skills`, `/agent`, `/delegate`, `/diff`, `/context`, `/usage`, whether `/new` starts a new conversation as `/clear` does (Module 4's commands table follows GitHub's reference), and whether `/new worktree` leaves the current session as it is. The mode a new session starts in, as `/permissions` shows it (manual approval, unless the organization makes assisted the starting mode), the approval prompt's options (the second saves the approval for the repository), and `/reset-allowed-tools` clearing saved approvals.
- [ ] Copilot CLI versions of the labs and demos, in a folder that isn't a Git repository (a stage folder from the class zip): the folder trust prompt on first run; `/login`; `@path` mentions attaching a file or folder; an edit approval prompt that shows the change; `/rewind` with **Conversation + files** undoing a turn's edits; `/model` (Auto is listed as Copilot Fusion); `/usage`; `/instructions` listing `.github/copilot-instructions.md` and the path-specific `tests.instructions.md`; `/skills` listing the `new-endpoint` skill and `/new-endpoint` running it; and `/agent` listing `adr-reviewer`, which reads the ADRs and changes nothing.
- [ ] Copilot CLI behavior the CLI versions assume: a prompt ending "Don't change any files" gets an answer with no edit request, and **No** to one leaves the file as it was; a multi-line prompt (Lab 02's pasted examples, Demo 01's traceback) arrives as one prompt in a VS Code terminal on Windows; the session prints a line for each file it reads; `/new` and `/clear` keep the `/model` choice, and whether they load an instruction file, skill, or agent added during the session (the labs exit and restart instead); what `/usage` shows after one response; `/permissions` showing the current mode; **Shift+Tab** into plan mode and back, and "Implement the plan." after it (Demo 01); a path-specific instruction file applying only to matching files (Demo 04); a workspace-root `.mcp.json` server starting beside the built-in GitHub server, and `/mcp` listing both servers' tools (Lab 04's optional task, Demo 04); a new VS Code terminal finding `copilot` right after it's installed.
- [ ] Copilot CLI, open questions: on a clean Windows machine with VS Code 1.150 and no npm package, which `copilot` a new terminal's `copilot --version` finds (check whether VS Code provides its own `copilot` command, and record the setting or the `CopilotCliCommand` device policy that controls it); which commands now ask for approval (1.0.125 sends heredocs, `case` statements, and some PowerShell method calls through review); and, with the CLI policy off, what `copilot` shows after sign-in (Module 4 and the policy-off table above).
- [ ] GitHub.com (Module 3): where the Copilot panel opens on a repository page, whether it makes that repository the chat's context, and whether chat reads the default branch unless you attach a branch or a pull request; the Copilot icon's **Summary** action in a pull request description, code review's effort levels under **Reviewers**, the severity filter under the repository's **Settings → Copilot → Code review** (all comments by default, medium and high, or high only), assigning an issue to Copilot, the **Agents** tab, **Approve and run workflows**, whether the agent's pull request stays a draft and Copilot requests your review when the session ends, and creating a Space.
- [ ] Public code (Module 1): where VS Code shows a code reference (the notice under a chat response, the code-references log in the Output panel), and the IP indemnity conditions on Microsoft's [Customer Copyright Commitment Required Mitigations](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/customer-copyright-commitment) page, under GitHub offerings (the Copilot Trust Center FAQ still shows the conditions from before April 2026).
- [ ] Policy pages, as an organization and an enterprise owner (Module 4): the names of the **Copilot Chat in the IDE**, agent mode, **Copilot in the cloud**, **Copilot CLI**, **GitHub Copilot app**, **Copilot code review**, and **MCP servers in Copilot** policies; **Repository access** under **Settings → Copilot → Cloud**; whether a separate Copilot in GitHub.com row remains for preview features; where Spaces is enabled; the enterprise options (Enabled, Disabled, Let organizations decide); the default policy for new features and clients, and the MCP policy's effective default under it; **Default availability for released models**, and whether a preview model needs **Editor preview features** or only its own row under **Models**; the code review policies; **Store local sessions in the Cloud**; the paid-usage policy; **Settings → Copilot → Access**; and the content exclusion pages for a repository, an organization, and an enterprise, with what Ask shows when an excluded file is attached.
- [ ] Reporting, as an owner (Module 4): the retention terms in the Copilot Trust Center, the **Copilot usage metrics** policy and the dashboards (enterprise: **Insights → Copilot usage**), the audit log path and its `action:copilot` and `actor:Copilot` filters, and the metrics report endpoints.
- [ ] Demo 01 step 6's edit makes exactly one test fail, and Demo 03 step 1 produces tests with literal dates (the fallbacks in `completed` cover both).
- [ ] The external links in the activity and demo READMEs, starting with `code.visualstudio.com/docs/agents/overview`, `/docs/chat/inline-chat`, and `/docs/editing/ai-powered-suggestions`.
- [ ] Lab 02: run Tasks 2 and 3 in rehearsal, in Ask with a balanced model and every follow-up the task needs, and note which step to drop if the class runs short.
- [ ] Run the validations (`courseware/validations`), and rehearse the four labs (both versions) in their `end` folders and the four demos (both trails) in their `live` folders, from the class zip.

### Known issues

- Copilot's output varies from run to run. The activity READMEs judge outcomes (**Expected:**), not exact text, and the reference test counts are for the `solution` folders.
- The illustrative notes in each activity's `solution/notes/` show what a student might record; they aren't measured results.
- Where an organization turns agent mode off, the agents dropdown can leave out custom agents. Lab 04's Task 4 hint *the agents dropdown has no custom agents* does the review in Ask with the agent file attached, and the custom agents product check records what the dropdown shows.

---

## Related

- [Deployment Guide](DEPLOYMENT-GUIDE.md)
- [Your Lab Environment](../docs/module-01-foundations-and-the-editor/14-your-lab-environment.md)
- [Documentation](../docs/) and its GH-300 domain map
