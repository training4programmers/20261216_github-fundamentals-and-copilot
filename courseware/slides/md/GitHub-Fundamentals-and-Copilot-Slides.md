---
title: GitHub Fundamentals and Copilot
subtitle: Course Slides
author: Modules 1 to 4
---

# Welcome

## Goal and Audience

- One day, four modules, each with a demo and a lab
- Goal: use GitHub Copilot effectively and responsibly in the editor, on GitHub.com, and in the terminal
- Plus the GitHub fundamentals that Copilot work depends on
- Audience: developers, DevOps engineers, and technical leads who write or review code
- You can read Python; the course doesn't teach Python or FastAPI
- No prior Copilot experience is assumed
- Follows the GH-300 (GitHub Copilot) skills, plus GH-900 topics in Module 1

## The Day

1. Welcome and class files
2. Module 1: GitHub essentials, how Copilot works, responsible AI
3. Module 1: Copilot in the editor (Demo 01, Activity 01)
4. Module 2: Prompt Engineering and Context (Demo 02, Activity 02)
5. Module 3: Testing, Documentation, and Copilot on GitHub.com (Demo 03, Activity 03)
6. Module 4: the Copilot CLI, customization, and team management
7. Module 4: Demo 04, Activity 04, and the wrap-up

## How the Labs Work

- Each lab has a VS Code version (`README.md`) and a Copilot CLI version (`README-CLI.md`): choose per lab
- Work in the lab's `end` folder under `$HOME\copilot-class\activities\NN-slug`, one stage folder at a time
- Never open `$HOME\copilot-class` itself or a folder above a stage folder: Copilot would read the solutions
- VS Code version: required tasks use only suggestions, NES, inline chat, and Ask
- CLI version: run `copilot` in a second terminal; it needs the **Copilot CLI** policy
- Optional tasks name the feature they need (agent mode, MCP servers): skip one whose feature is off
- The four labs are independent: each starts from the service as the team has it
- Synthetic data only: never paste real client data, credentials, or personal data

# Module 1: GitHub Copilot Foundations and the Editor

## Repositories, Branches, and Commits

- A repository holds files, history, issues, and pull requests: public, private, or internal
- Copilot answers about a repository only for people who can read it
- Enterprise Managed Users create only private and internal content, and can't fork outside repositories
- A branch points to a commit: one branch per change, and `main` stays releasable
- A commit is one reviewable change; Copilot can draft its message from staged changes
- `README.md` is context Copilot reads; `.gitignore` keeps caches, `*.db`, and `.env` out
- A secret that reaches a commit stays in history after a later delete

## The GitHub Flow

![w:1000](../../diagrams/png/01-github-flow.png)

## Pull Requests and Reviews

- A pull request holds the description, diff, discussion, and checks for a branch
- Reviewers comment, approve, or request changes, and suggest changes the author applies
- Rulesets and branch protection require approvals and passing checks
- Authors can't approve their own pull requests; `CODEOWNERS` requests owners by path
- Merge commit, squash and merge, or rebase and merge, as the repository settings allow
- A draft pull request can't be merged until it's marked **Ready for review**
- A Copilot-authored change follows the same required reviews and checks

## Issues and Linking Work

- An issue has a title, Markdown description, labels, assignees, milestones, and projects
- State observed and expected behavior and the steps to reproduce; templates give a form
- `#123` links within a repository, `owner/repo#123` across them, and `@name` notifies
- A closing keyword in a pull request, such as `Fixes #123`, closes the issue on merge
- Keywords: close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved
- They work only when the pull request targets the default branch
- The **Development** sidebar links branches and pull requests; Projects track work on boards

## Codespaces

- A dev container on a GitHub-hosted virtual machine, with the repository cloned into it
- Opens in a browser or desktop VS Code, with a terminal and forwarded ports
- `.devcontainer/devcontainer.json` gives every contributor the same tools; codespaces run Linux
- Stops after 30 minutes idle by default; deleted after 30 days stopped, unpushed commits included
- The organization pays under organization ownership; managed users use organization repositories only
- Copilot is built into VS Code there, using the seat of the account that created it
- github.dev (press `.`) is a browser editor with no terminal

# How Copilot Works

## What Copilot Does and Where It Runs

| Surface | Use |
|---|---|
| IDEs | Inline suggestions, next edit suggestions, chat, inline chat, agents |
| GitHub.com | Questions, pull request summaries, code review, the cloud agent |
| Copilot CLI | Chat and agent work in the terminal |
| GitHub Mobile | Copilot in the cloud: questions and delegated work |
| GitHub Copilot app | Desktop app for Copilot sessions (GA 2026-06-17) |

- Outside agent mode it doesn't run your code: you review and test what it produces
- VS Code's default harness is **Copilot**; **Local** is deprecated, to be removed in February 2027

## Plans and AI Credits

| Plan | For |
|---|---|
| Free, Student, Pro, Pro+, Max | Individuals |
| Business | Organizations: $19 per user per month, 1,900 AI Credits |
| Enterprise | GitHub Enterprise Cloud: $39, 3,900 AI Credits |

- AI Credits since 2026-06-01, $0.01 each and pooled; paid usage past the allowance is on
- Inline suggestions and NES use none; chat, agents, and the cloud agent use credits
- Business and Enterprise add policies, exclusion, audit logs, and IP indemnity
- For the exam: GH-300 counts premium requests (now AI Credits) and lists Spark, which took no new apps after 2026-08-04

## The Request Pipeline

![w:1000](../../diagrams/png/01-request-lifecycle.png)

## Context, Proxy, Model, and Filters

- Context: the file around the cursor, open and related files, your message and attachments
- Project instructions apply to chat and agents, not to inline suggestions; excluded content isn't sent
- Proxy: GitHub's service blocks prompt manipulation and filters toxic content and personal data
- Model: generates one token at a time by probability, so the same prompt can vary
- Filters: a public-code match is blocked or shown with its reference, per the policy
- Lifecycle: ghost text appears, **Tab** accepts, typing over it or **Esc** discards it
- For the exam: GH-300 ends the lifecycle with a feedback loop; Business and Enterprise IDE data isn't retained or used for training

## Data Handling and the Limits of LLMs

| Surface (Business, Enterprise) | Prompts and suggestions |
|---|---|
| IDE, CLI, Copilot app | Not retained by default |
| GitHub.com and GitHub Mobile | Kept for the life of the account |

- Business and Enterprise data isn't used to train models (Copilot Trust Center)
- For the exam: GH-300 says GitHub.com and Mobile keep prompts up to 28 days
- Limits: hallucination, non-determinism, knowledge cutoff, a finite context window, common-pattern bias
- Copilot knows your business rules only when the prompt states them

# Responsible AI

## Risks and Their Checks

- The model predicts likely text and doesn't check it: output reads fluently whether or not it's right

| Risk | What reduces it |
|---|---|
| Invented APIs and facts | Run the code; check names against documentation |
| Insecure or outdated code | Security review, linters, project standards |
| Bias | Review sample data and generated text |
| Non-determinism | Tests and commits as the record |
| Overreliance, automation bias | Explain every accepted line; read changes that pass |
| Prompt injection | Limit permissions; read actions before approving |
| License questions | Public-code filter, code referencing, review |

## Prompt Injection and Sensitive Data

- Issues, web pages, dependency files, and tool output can carry planted instructions
- In Ask they can only mislead you; an agent can edit files or run commands
- Read proposed actions, and keep permissions at the level the task needs
- Keep secrets, real people's personal data, and customer data out of prompts
- Copilot reads any file in the open folder, `.env` included: keep secrets out of the working tree
- Replace real values with synthetic ones before you ask

```text
Explain why this request fails. The token is shown as <TOKEN>.
```

## Microsoft's Responsible AI Principles

| Principle | In Copilot work |
|---|---|
| Fairness | Check sample data, validation, and text for skew |
| Reliability and safety | Test and review before merging |
| Privacy and security | Keep secrets and personal data out of prompts |
| Inclusiveness | Accessible output and wording |
| Transparency | Say where AI helped, per team rules |
| Accountability | The developer who accepts a change owns it |

- Use the features your organization enables; report unsafe output to `copilot-safety@github.com`

## Validate Before Accepting

![w:1000](../../diagrams/png/01-validate-before-accepting.png)

## The Validation Checklist

- **Read**: you can explain every line, and every name, import, and dependency exists
- **Run**: the linter and formatter pass, and the changed behavior works by hand
- **Test**: existing tests pass, and new tests fail without the change
- **Review**: architecture, ADRs, security, secrets, and personal data
- A weakened assertion, a skipped test, or a broadened `except` is a failed change
- A new dependency needs a reason; models can suggest packages that don't exist
- On a failure, give Copilot the traceback or failing test and ask for the cause first

## Public Code, Ownership, and Indemnity

- Public-code filter: **Block** hides a matching suggestion; **Allow** shows it with its repository and license
- It acts on matches of about 65 lexemes (150 characters) or more, and not on the cloud agent
- On Business and Enterprise, an administrator sets it for every member
- GitHub doesn't claim ownership of suggestions; reproduced licensed code keeps its license
- IP indemnity covers unmodified output, subject to the agreement, without **Block** since 2026-04-03
- For the exam: GH-300 says indemnity applies only when **Suggestions matching public code** is Block

# Copilot in the Editor

## Inline Suggestions and Next Edit Suggestions

| Key | Effect |
|---|---|
| **Tab** | Accept (NES: go to the edit, then **Tab** again to accept) |
| **Ctrl+Right** | Accept the next word |
| **Esc** | Dismiss the suggestion |
| **Alt+\\** | Request a suggestion at the cursor |

- Steer with a comment, a descriptive name, types, a docstring, or an open sibling file
- NES predicts the next change anywhere in the file, such as a call to update after a signature change
- VS Code's `CopilotNextEditSuggestions` device policy can turn NES off

## Ask, Inline Chat, Plan, and Agent

| Tool | Use |
|---|---|
| **Ask** | Answers and explains code without editing files |
| Inline chat (**Ctrl+I**) | One change to the selection, as a diff to **Keep** or **Undo** |
| **Plan** (`/plan`) | A plan to review before any change |
| **Agent** | Edits files, runs commands, and iterates on the results |

- Agent shows only where the agent mode policy (and `ChatAgentMode` on managed devices) allows it
- With Agent off, Ask and the deprecated Edit mode remain
- In the terminal, **Ctrl+I** suggests a command to **Run** or **Insert**
- For the exam: GH-300 calls multi-file editing "Copilot Edits"; today Agent does that work

## Chat Agents, Permissions, and Checkpoints

![w:1000](../../diagrams/png/01-chat-agents-and-permissions.png)

## Working with Agent

- **Manual permissions** (default): commands wait for approval, and edits for **Keep** or **Undo**
- **Assisted permissions** approve routine low-risk actions; **Allow all** approves everything
- Autopilot is a separate mode that keeps working across turns
- Read each command before approving; deny one that came from file or web content
- Checkpoints restore files and chat, but don't undo a terminal command
- Run the tests and lint, and read the whole diff: no test edited to pass, no dependency added
- Sub-agents investigate in their own context; `/compact` and `/fork` manage long sessions

## Context and Commands

| Reference | Adds |
|---|---|
| `#<file>`, `#<folder>` | A file or folder, picked as you type |
| `#selection` | The code selected in the editor |
| **Add Context** (**+**), drag and drop | Files, folders, issues, pull requests, screenshots |
| Pasted text or URL | A snippet, or an issue or pull request link |

- Copilot harness commands: `/plan`, `/compact`, `/clear`, `/fork`, `/<skill-name>`
- Local harness only: `@workspace`, `#codebase`, `#fetch`, `/explain`, `/fix`, `/tests`, `/doc`
- Expand **Completed *n* steps** to see what a response read
- For the exam: GH-300 teaches the `@` participants and slash commands such as `/explain`

## Explain, Refactor, and Debug

- **Explain**: Ask with the files attached, citing file and line; open each citation and confirm it
- **Refactor**: tests pass, select the code, **Ctrl+I** for one change, review, run the tests, repeat
- State what must stay the same: signature, behavior, layer boundaries
- **Debug**: reproduce the failure, and give Copilot the output and the suspect code
- Ask for the cause first and check it; then ask for the fix and a regression test
- **Modernize**: characterization tests first, then one module at a time with the tests between

# Demo & Practice

## Demo 01: Up and Running with Copilot

- The harness, agent, model, and permission-level pickers
- Ask with attached files, citing the lines used
- Ghost text adds a `days_remaining` field, and NES updates the test's expected values
- Inline chat refactor, then debug from a failing test
- Plan an overdue-deadlines endpoint, then carry it out with Agent under Manual permissions
- The CLI trail does the same work in `copilot`, running in a second terminal in `live`

## Your Turn: Activity 01

Explore and Extend the Service, in `activities\01-explore-and-extend-the-service\end`, with `README.md` (VS Code) or `README-CLI.md` (Copilot CLI).

- Task 1: set up the folder
- Task 2: ask how a search flows and verify the answer
- Task 3: reproduce a reported search bug, find its cause, and fix it with a regression test
- Task 4: add an endpoint for one court's cases with ghost text, NES, and inline chat
- Optional (agent mode): plan and build search filters with Plan and Agent

## Module 1 Summary

- The GitHub flow: branch, commit, pull request, review, merge, delete the branch
- Closing keywords close an issue only from a pull request into the default branch
- A request passes context, prompt, proxy, model, and filters
- The IDE, the CLI, and the Copilot app don't retain prompts by default; GitHub.com keeps them
- Read, run, test, and review; the developer who accepts a change owns it
- Ask explains, inline chat edits a selection, Plan plans, and Agent makes multi-file changes
- Start Agent with Manual permissions, and attach context with `#`

# Module 2: Prompt Engineering and Context

## The Parts of a Prompt

![w:1000](../../diagrams/png/02-prompt-anatomy.png)

## Be Specific

| Vague | Specific |
|---|---|
| Fix the deadline code | `compute_deadline` returns `None` for a motion with a service date; the rule says it creates an opposition deadline |
| Add validation | Reject a caption with neither `v.` nor `In re` with a 422 `invalid_caption` |
| Write tests | Write pytest tests for `roll_past_weekend` in `tests/test_deadline_rules.py`, in the existing parametrize style |

- Small requests need only a goal; a change across layers benefits from all five parts
- Constraints come from the architecture document, ADRs, convention tests, and dependency policy
- For the exam: GH-300 sums these habits up as the 4 Ss: Single, Specific, Short, Surround

## Steps and a Definition of Done

- Ask for a plan first (**Plan**, or a numbered plan in **Ask**) and review it against `docs/ARCHITECTURE.md` and the ADRs
- Build one step at a time and run the tests after each
- State done as checks you can run or read: behavior and error codes, tests, structure, limits

```text
Done means: the endpoint returns an empty list for a matter with no overdue deadlines, the existing tests pass, and each new function has a test in tests/. Tell me which tests you added.
```

## Zero-Shot, One-Shot, and Few-Shot

| Style | Examples | Use when |
|---|---|---|
| Zero-shot | None | The task is common and the description is enough |
| One-shot | One input and output pair | The format is unusual but one example shows it |
| Few-shot | Several pairs | The rule has variations or edge cases |

```text
Write a Python function roll_forward(day: date) -> date. Examples:

Input: 2026-03-27 (Friday)   Output: 2026-03-27
Input: 2026-03-28 (Saturday) Output: 2026-03-30
Input: 2026-03-29 (Sunday)   Output: 2026-03-30
Input: 2026-03-30 (Monday)   Output: 2026-03-30
```

## Examples, Sample Data, and Prompt Styles

- Show what's easier to show than describe: a log line, a commit message, a JSON shape
- Use examples for boundaries, such as a deadline that rolls past a weekend, and to match existing style
- Make examples differ in the ways that matter, and label a boundary case
- Generate fixtures from one record, with empty, boundary, and invalid cases; synthetic values only
- Role prompting sets a point of view; chain-of-thought asks for steps you can check
- For the exam: GH-300 teaches chain prompting, follow-ups that each build on the previous turn

## Supplying and Managing Context

- Inline suggestions use the current and open files; chat adds the selection and attachments
- Attach with `#<file>`, `#selection`, **Add Context**, or drag and drop; keep it narrow
- Open only the folder you mean to work in: a parent folder exposes unrelated files
- Instructions apply to every chat and agent request, `applyTo` files when they match
- A full context window loses early details before anything visibly fails
- New chat for a new task; `/compact` summarizes, `/clear` empties, `/fork` copies
- For the exam: GH-300 teaches `@workspace` to scope chat, a Local harness participant

## Iterating on a Response

- Read the whole change, and check names, imports, and calls against the project
- A follow-up names the problem, the file or function, the correct behavior, and what to keep
- Weak: "This doesn't work". Specific: "The route returns 200 for an unknown matter; it should return 404 like the other matter routes"
- Paste the failing output and say whether the code or the test is wrong
- Restart in a new chat after two or three stalled follow-ups, carrying forward what you learned
- Undo with **Undo** in inline chat, **Ctrl+Z** for suggestions, **Restore Checkpoint** in Agent

## Choosing a Model

| Model tier | Typical use |
|---|---|
| Fast | Explain a function, rename, small edits, boilerplate |
| Balanced | Most feature work, tests, refactors |
| Reasoning | Subtle bugs, design decisions, multi-file changes, planning |

- **Auto** picks one model per request; **Copilot Fusion** replaces it on Fusion tiers, for more credits
- Higher tiers, long chats, large context, and agent runs use more AI Credits
- Administrators enable models, and preview models start disabled
- Compare with the same prompt, context, and starting code, each in its own new chat

# Demo & Practice

## Demo 02: Structured Prompts

- A zero-shot prompt next to a structured prompt with goal, context, constraints, output, and examples
- Few-shot examples that define the caption format
- A follow-up that names what's missing and limits the files it may change
- A new chat that answers from the attached files
- The same prompt on a fast model and on a reasoning model

## Your Turn: Activity 02

Build a Feature with Structured Prompts, in `activities\02-build-a-feature-with-structured-prompts\end`, with `README.md` (VS Code) or `README-CLI.md` (Copilot CLI).

- Task 1: set up the folder and send a zero-shot prompt
- Task 2: find the constraints and write a structured prompt with examples for the formatters
- Task 3: add the endpoint with a follow-up, then iterate until the examples pass
- Task 4: compare two models on the same prompt, including cost
- Optional (agent mode): compare what Agent reads with and without attached files

## Module 2 Summary

- A complete prompt has a goal, context, constraints, examples, and an output format
- Replace vague words with names, rules, and error codes, and state done as checks
- Examples beat description for formats, boundaries, and style
- Attach context explicitly, keep the window clear, and check **Completed *n* steps**
- Follow up with the problem, the evidence, and what to keep; restart when follow-ups stall
- Choose a model by tier, and compare with the same prompt and context

# Module 3: Testing, Documentation, and Copilot on GitHub.com

## Ask for the Tests You Want

- Name the framework and command, the target (`#selection` or an attached file), and the test file
- Name the fixtures and helpers to use, and the cases from the documented rules
- Attach an existing test file as the style to follow
- API tests go through `TestClient` and the `client` fixture: assert the status, error `code`, and body
- For the exam: GH-300 uses `/setupTests` and `/tests`

```text
Write pytest tests for compute_deadline in src/dockets/services/deadline_rules.py. Put them in tests/test_deadline_rules.py and follow the parametrize style already there. Cover a due date that crosses a month end and a service date on a Sunday. Don't change the existing tests or the source file.
```

## Judge Generated Tests

1. Would it fail if the code were wrong? Change the code temporarily and see
2. Are the assertions specific: the exact due date, not `is not None`?
3. Does it compute the expected value with the implementation's own logic?
4. Does it test the code, or a mock of the code?
5. Is it independent of order, the real clock, the network, and shared state?
6. Does it repeat an existing test? If so, delete it

```python
assert result == compute_deadline("motion", date(2026, 4, 7), RULES)  # a tautology
```

- Tell Copilot why you rejected a test: "Assert the exact due date from the rule"

## Edge Cases and Failing Tests

- Attach the specification and ask for a table first: input, expected result, rule
- Boundaries, empty values, calendar effects (weekends, month ends, a leap day), state, ranges
- Turn the table into one `@pytest.mark.parametrize` test, with expected values from the rule
- When a test fails, work the case by hand from the rule
- Code disagrees with the rule: fix the code; test disagrees: correct the expected value
- Rule silent or ambiguous: ask the owner, then settle the test
- Tell Copilot the verdict, or it may edit the test to match the code

## Coverage and Code Checks

- Run pytest with `--cov=caselaw --cov-branch --cov-report=term-missing`
- Branch coverage counts each decision going both ways; `term-missing` lists uncovered lines
- Coverage finds untested code; it can't show a missing case or a weak assertion
- Don't set Copilot a coverage target: it writes tests that run lines without checking a rule
- Ask Copilot to review `#selection` for validation, injection, N+1 queries, and error detail
- Check each finding with a test; Copilot's review doesn't replace code scanning

## Comments and Documentation

- A comment records the rule and the reason for it, not what the code does
- A docstring states the contract: inputs, outputs, rules, and the cases that return nothing or raise
- Copilot drafts README sections from routes, CHANGELOG entries from the diff, and ADRs from your decision
- Verify every name, path, default, and error code against the code, and run each documented example
- Remove invented detail, such as an authentication step the service lacks
- The default harness documents no `/doc`: describe the documentation task in a prompt
- For the exam: GH-300 material lists `/doc`, which adds comments to the selected code

# Copilot on GitHub.com

## Copilot in the Cloud

- On paid plans since 2026-10-28: questions about repositories, files, issues, and pull requests
- It can also create branches, update files, and open issues and pull requests
- Entry points: **github.com/copilot**, the Copilot panel on a page, and the **Agents** tab
- It reads what your account can read, from the default branch unless you attach a branch or PR
- Read the references listed with an answer, and ask for the source of a claim without one
- The **Copilot in the cloud** policy covers it, on by default for licensed members
- GitHub keeps these conversations for the life of the account
- For the exam: GH-300 says GitHub.com keeps prompts up to 28 days

## Pull Request Summaries

- In the description editor, choose the Copilot icon, then **Summary**
- Copilot builds it from the changes and ignores the field: start from a blank description
- Restore the template's sections around it, and regenerate after a significant push
- Check it against the diff, and add the intent, the closing keyword (`Fixes #31`), and the testing
- Copilot runs nothing, so the testing section is yours
- The **Copilot code review** policy governs summaries

## Copilot Code Review

- Request it under **Reviewers** → **Copilot**, and again after new pushes

| Effort | Use |
|---|---|
| Lite | Quick pass on small changes |
| Balanced | Default for routine pull requests |
| Max (preview) | Risky or large changes |
| Adaptive (preview) | Copilot chooses the depth |

- Automatic: a ruleset with the Copilot review rule, or a user's own setting (not for managed users)
- It comments; it approves only where **Copilot approvals** are on (off by default)
- Cost: AI Credits plus Actions minutes

## What Steers the Review

- Instructions come from the head branch, so a pull request's edits steer its own review
- It reads `.github/copilot-instructions.md`, `.github/instructions/`, root `AGENTS.md`, and skills
- `excludeAgent` keeps a file from `code-review` or `cloud-agent`; write checkable rules

```markdown
---
applyTo: "src/dockets/services/**"
excludeAgent: "cloud-agent"
---
- Each rule is a small pure function with no clock or database access.
```

- For the exam: GH-300 says Copilot only comments and never counts toward required approvals

## The Cloud Agent

- Start a task: assign an issue to Copilot, **Start task** in the **Agents** tab, or `/task` in chat
- An assigned issue gets one `copilot/` branch, a draft pull request, and a session log
- Actions sessions are set up by `copilot-setup-steps.yml`; cloud-sandbox sessions skip it
- A firewall blocks hosts outside the allowlist (**Settings → Copilot → Internet access**)
- It reads the repository's instructions, skills, and custom agents
- Part of **Copilot in the cloud**, which an administrator can limit to selected repositories
- Cost: AI Credits plus Actions minutes or cloud-sandbox compute

## The Cloud Agent Loop

![w:1000](../../diagrams/png/03-cloud-agent-loop.png)

## Briefing and Reviewing the Agent

- Write the issue as the brief: behavior wanted, where to look, acceptance criteria, constraints
- Read the session log first: what it understood, which tests it ran, what it worked around
- Review the diff as a colleague's: scope, conventions, tests that fail without the change
- `@copilot` in a comment pushes more commits to the branch: one specific request per comment
- Workflows wait for **Approve and run workflows**: read workflow and test changes first
- The requester's approval doesn't count toward required reviews; activity shows as `actor:Copilot`

## Copilot Spaces

- github.com/copilot/spaces: repositories, files, issues, pull requests, free text, and uploads
- Any Copilot seat can use Spaces; the organization that assigns the seat can turn them off
- GitHub sources stay current; text and uploads stay as saved
- Instructions set the role and rules, such as citing the file for every claim
- Roles: Admin, Editor, Viewer; an organization-owned Space is shared only with its members
- Answers cite their sources; a claim with no source came from general knowledge
- VS Code reaches a Space through the GitHub MCP server (agent mode and **MCP servers in Copilot**)

# Demo & Practice

## Demo 03: Tests and Docs

- Tests generated with the project's conventions named in the prompt
- Changing the code on purpose to see which tests notice
- An edge-case list with calendar-checked dates, turned into one parametrized test
- Docstrings expanded and each sentence checked against the function
- A README table of worked examples checked against the tests

## Your Turn: Activity 03

Test the Service with pytest, in `activities\03-test-the-service-with-pytest\end`, with `README.md` (VS Code) or `README-CLI.md` (Copilot CLI).

- Task 1: set up the folder and measure coverage
- Task 2: generate parser tests and judge them
- Task 3: find edge cases in the citator rules and decide whether the code or the test is wrong
- Task 4: expand the `parse_citation` docstring, and add a README section and a changelog entry
- Optional (agent mode): raise coverage with Agent

## Module 3 Summary

- Name the framework, target, file, conventions, and cases, and attach a model test file
- Judge each test: would it fail if the code were wrong, and are the assertions specific
- Take edge cases from the rule, and let the rule decide which side of a failure is wrong
- Coverage finds untested code and doesn't prove the tests are good
- Generate a PR summary into a blank description, then add intent and testing
- Code review reads instructions from the head branch and comments only by default
- Review the cloud agent's log and diff, and iterate with `@copilot`

# Module 4: The Copilot CLI, Customization, and Team Management

## Install, Sign In, and Policy

- Install with `npm install -g @github/copilot` (Node.js 22 or later) or `winget install GitHub.Copilot`
- Sign in with `copilot` then `/login`, or `copilot login`; a token in `COPILOT_GITHUB_TOKEN`, `GH_TOKEN`, or `GITHUB_TOKEN` takes precedence
- Trust only folders you control: the CLI reads, edits, and runs commands there
- Needs a seat and the **Copilot CLI** policy; the GitHub Copilot app has its own policy
- With **MCP servers in Copilot** off, no MCP server starts, the built-in GitHub server included
- Prompts aren't retained by default; sessions stay on disk, unencrypted, in `~/.copilot/session-state/`

## Sessions, Modes, and Approvals

- `copilot` starts a session; `-p` runs one prompt and does only what its startup options allow
- **Shift+Tab** cycles the interactive, plan, and autopilot modes
- Read-only commands run without a prompt; manual approval (the default) asks about the rest
- **Yes** (once), **Yes, and don't ask again** (saved for the repository), or **No**
- `/permissions` switches to **assisted** (a model approves what it judges safe; not a security boundary) or **allow-all**
- `--deny-tool` wins over `--allow-tool`; `--yolo` belongs in a disposable environment
- For the exam: GH-300 calls `-i` one-shot and lists `/explain`, `/suggest`, and `/revise`

## Context, Commands, and Scripts

- `@path` puts a file in context; without one, Copilot searches and may read the wrong file
- `/model`, `/context`, `/usage`, `/diff`, `/review`, `/instructions`, `/skills`, `/agent`, `/mcp`
- `/compact` summarizes, `/clear` and `/new` start fresh; `--max-ai-credits` caps a session
- The GitHub MCP server is built in, with a subset of its tools
- For a script, state the purpose, inputs, outputs, limits, and the shell, or it may pick bash
- Read every proposed command in full: pipes, redirects, `Remove-Item -Recurse`, `git push`
- Work on a branch, check `/diff` after each step, and undo with git, not another prompt

## Handing Off with /delegate

- `/delegate` sends the session to the cloud agent, which opens a draft pull request on a `copilot/` branch
- `--base` chooses the target branch; it needs the **Copilot in the cloud** policy
- It carries the pushed repository with its instructions, skills, and agents
- Not carried: unpushed commits, files outside the repository, environment variables, your virtual environment
- Follow it in the **Agents** tab or with `copilot --connect <session-id>`, and review it like any PR
- `/init` writes or updates `.github/copilot-instructions.md`: check it before you commit it

# Customizing Copilot

## Customization Surfaces

![w:1000](../../diagrams/png/04-customization-surfaces.png)

## Custom Instructions

- `.github/copilot-instructions.md` or root `AGENTS.md`: Markdown applied to every chat and agent request
- `.github/instructions/<topic>.instructions.md` applies when the files in play match `applyTo`
- `excludeAgent` keeps a file from `code-review` or `cloud-agent`
- Read by VS Code chat and agents, the CLI, code review (from the head branch), and the cloud agent
- Not read by inline suggestions or next edit suggestions
- Personal instructions hold preferences; organization instructions cover GitHub.com, code review, and the cloud agent

## Writing Instructions That Hold

- Draft by prompt, with **Chat: Open Customizations** → **Instructions**, or with `/init` in the CLI
- Verify every line against the code: Copilot follows a false rule
- State what a new developer would get wrong, and point at the ADRs instead of copying them
- Keep rules specific and checkable; put rules for one area in a path-specific file
- Confirm use in the response's references (**Completed *n* steps** or a **References** section), or `/instructions` in the CLI
- Back a rule with a check, such as `tests/test_conventions.py`

```markdown
- Never call `datetime.now()` or `date.today()`; use the injected clock (ADR 0003).
```

## Skills

- `.github/skills/<name>/SKILL.md`, plus the supporting files it links to
- Front matter: `name` (lowercase letters, numbers, hyphens; matches the folder) and `description`
- Optional: `argument-hint`, `user-invocable`, `disable-model-invocation`
- Invoked as `/<name>`, or loaded when a request matches the `description`
- One skill serves VS Code, the Copilot CLI, code review, and the cloud agent
- Prompt files (`.github/prompts/*.prompt.md`) run only in the deprecated Local harness
- For the exam: the exam material presents prompt files as the way to save reusable prompts

## Custom Agents

- `.github/agents/<name>.agent.md`: `name`, `description`, `tools`, `model`, then instructions
- `tools: ['read', 'search']` is read-only; add `edit` or `execute` only as the role needs
- A "don't edit" line in the body doesn't stop edits that `tools` allows
- Choose one from the agents dropdown, with `/agent` in the CLI, or when assigning the cloud agent

| Use | When |
|---|---|
| Instructions | A short rule true for every request |
| Skill | A procedure for one kind of task |
| Custom agent | A role with its own tool limits |

## Model Context Protocol

- A host (VS Code, the CLI) connects to servers whose tools the model calls, with your approval
- Configure servers in `.mcp.json` at the workspace root or `~/.copilot/mcp-config.json`, with no secrets
- The GitHub MCP server is remote (`https://api.githubcopilot.com/mcp/`) and acts with your permissions
- **MCP servers in Copilot** is off unless an administrator or the enterprise default turns it on
- Read each tool call before allowing it; tool output can carry prompt injection
- Trust the source, pin versions, and enable only the toolsets a task needs
- For the exam: GH-300 pairs MCP with agent mode and Copilot Edits (Edit mode is deprecated)

# Managing Copilot for Teams

## Privacy and Data Retention

- The IDE, the CLI, and the Copilot app don't retain prompts by default; GitHub.com keeps them for the account's life
- **Store local sessions in the Cloud** decides whether CLI and app sessions also sync to GitHub
- Business and Enterprise data isn't used for training; individual plans' data can be unless the user opts out
- IDE telemetry covers usage events, not accepted code (`telemetry.telemetryLevel`)
- A secret typed into chat is part of the prompt even where retention is zero
- For the exam: GH-300 says GitHub.com and Mobile keep prompts up to 28 days

## Content Exclusions

- Business and Enterprise, at repository, organization, and enterprise level, combined
- Repository and organization: **Settings → Copilot → Content exclusion**; enterprise: **AI controls**
- YAML path patterns: a leading `/` anchors at the root, and `/<folder>/**` covers a folder
- Excluded files get no suggestions and aren't context for chat, agents, the CLI, the cloud agent, or review
- Not a security boundary: pasted text, command output, and MCP results can still expose content
- Changes reach IDEs within 30 minutes; reloading the VS Code window applies them at once
- For the exam: GH-300 material sets exclusions only for an organization or repository

## Policy Inheritance

![w:1000](../../diagrams/png/04-policy-inheritance.png)

## Policies and Feature Availability

| Feature | Policy or setting |
|---|---|
| Copilot in the IDE | Suggestions with the seat; chat: **Copilot Chat in the IDE** |
| Agent mode | Agent mode policy; `ChatAgentMode` on managed devices |
| MCP servers (IDE and CLI) | **MCP servers in Copilot** |
| Copilot CLI, GitHub Copilot app | **Copilot CLI**, **GitHub Copilot app** |
| GitHub.com chat, the cloud agent | **Copilot in the cloud** |
| Code review and PR summaries | **Copilot code review** |

- An enterprise's **Enabled** or **Disabled** can't be overridden by an organization

## Seats, Usage, and Audit Logs

- Seats: **Settings → Copilot → Access**, or the REST API (`/orgs/{org}/copilot/billing/seats`)
- Set a budget before enabling credit-heavy features widely; paid usage is on unless turned off
- Audit log: `action:copilot` for seats, policies, and exclusions; `actor:Copilot` for agent activity
- It keeps 180 days and never records prompts, suggestions, or code
- Usage metrics: dashboards and `/orgs/{org}/copilot/metrics/reports/` (API version 2026-03-10)
- Compare a team with its own earlier period, and pair the numbers with outcomes
- Don't use per-user reports to rank people

# Demo & Practice

## Demo 04: Customizing Copilot

- Add `.github/copilot-instructions.md`, then have Agent check every statement against the code
- Add a path-specific instructions file and check which instruction files a response read
- Create a skill, see it listed under `/`, and run it
- Create a read-only custom agent and review a change with it
- Connect the GitHub MCP server with `.mcp.json` and approve a tool call

## Your Turn: Activity 04

Customize Copilot for the Project, in `activities\04-customize-copilot-for-the-project\end`, with `README.md` (VS Code) or `README-CLI.md` (Copilot CLI).

- Task 1: set up the folder, then write repository instructions and check them against the code
- Task 2: path-specific instructions for `tests/**`
- Task 3: a `new-endpoint` skill
- Task 4: a read-only `adr-reviewer` agent
- Optional (VS Code version): a read-only GitHub MCP toolset (**MCP servers in Copilot** and agent mode)
- CLI version: the same tasks, with `/instructions`, `/skills`, and `/agent` showing what loaded

## Module 4 Summary

- Install the CLI with npm or WinGet, sign in with `/login`, and trust only folders you control
- Approve once, stop asking for a narrow command, or refuse; `/delegate` hands work to the cloud agent
- Instructions hold rules, skills hold procedures, and custom agents hold roles with tool limits
- Inline suggestions ignore instructions; read each MCP tool call before you allow it
- Content exclusions limit what Copilot reads and aren't a security boundary
- An enterprise's enabled or disabled setting overrides its organizations' settings
- The audit log keeps events for 180 days and never records prompts
- The Docs page maps each GH-300 domain to its chapters
