# Custom Agents

A custom agent is a named configuration of Copilot's agent: its own instructions, the tools it may use, and optionally a model. Teams define agents for roles such as a reviewer that can read the code but not change it. [Demo 04](../../demos/04-customizing-copilot/README.md) and [Activity 04](../../activities/04-customize-copilot-for-the-project/README.md) include a custom agent.

---

## The agent file

A custom agent is a Markdown file at `.github/agents/<name>.agent.md`. Front matter configures it, and the body is its instructions.

```markdown
---
name: deadline-reviewer
description: Reviews changes to deadline calculations against the docket service's ADRs. Read-only.
tools: ['read', 'search']
---
You review changes to deadline rules in the Court Docket Service.

For each change:

1. Read `docs/adr/0002-deadline-rules-in-configuration.md` and `docs/adr/0004-court-dates-are-calendar-dates.md`.
2. Check that day counting and weekend roll-forward stay in `services/deadline_rules.py`.
3. Check that tests in `tests/test_deadline_rules.py` cover a Saturday and a Sunday result, with expected dates written as `date(...)` literals.

Report findings as a list with the file and line for each. Do not propose edits you have not tied to an ADR.
```

| Field | Meaning |
|---|---|
| `name` | Name shown in pickers. Defaults to the file name. |
| `description` | What the agent is for. Shown in the picker and used to choose it. |
| `tools` | The tools the agent may use. List them: omitting the field doesn't make an agent read-only. |
| `model` | Model the agent runs on. Omit it to use the picker's current model. |
| `handoffs` | Buttons that pass the conversation to another agent. Local harness only. |

---

## Restricting tools

The `tools` list is the main control on what an agent can do. Names refer to tool sets:

- `['read', 'search']` gives a read-only agent: it can open files and search the code, but cannot edit files or run terminal commands.
- Adding `edit` lets it change files; adding `execute` lets it run commands.
- MCP server tools can be listed by server and tool name when the agent needs them.

A reviewer, an architecture explainer, and a planner should all be read-only. An agent told only "don't edit files" in its body can still edit if its tools allow it. Tool approvals and the organization's policies still apply on top.

---

## Choosing an agent

**VS Code.** Open the Chat view and use the agents dropdown, which lists the built-in agents (Ask, Agent, Plan) and the custom agents from `.github/agents/` and from user-level locations. The chosen agent applies to the session's next requests.

**Copilot CLI.** Run `/agent` in a session to pick from the available agents, or start with `copilot --agent <name>`. The CLI lists agents from the repository's `.github/agents/` folder and personal ones.

```powershell
copilot --agent deadline-reviewer
```

**Cloud agent.** When assigning an issue to Copilot, or starting a task from the Agents tab on GitHub.com, you can choose a custom agent that the repository defines. The task then runs with that agent's instructions and tools. Agent files must be on the repository's default branch to be offered, so merge them before a cloud task can use them.

---

## Agents, skills, and instructions

| Use | When |
|---|---|
| Instructions | A short rule that is true for every request. |
| Skill | A procedure for one kind of task, loaded when needed. |
| Custom agent | A role with its own tool limits, working across many tasks. |

An agent's body can name skills to follow and docs to read. Keep the body short: it is the agent's whole brief, and as with instructions, the agent can read the ADRs when it needs them.

---

## Reviewing an agent definition

An agent file sets what an automated tool may do. When a pull request adds or changes one, check:

- Does `tools` give the least access the role needs?
- Does the body point at the sources of truth (ADRs, architecture docs) instead of restating them?
- Is the `description` specific enough that people and Copilot pick it for the right tasks?
- Does it name a model that every user and the organization have enabled? Omit `model` when it does not matter.

---

## Summary

- A custom agent is `.github/agents/<name>.agent.md` with `name`, `description`, `tools`, and `model` in front matter and its instructions in the body.
- `handoffs` works only in the deprecated Local harness.
- `tools: ['read', 'search']` makes a read-only agent, and only the `tools` list limits what it can do.
- Pick an agent from the agents dropdown in VS Code, with `/agent` or `--agent` in the CLI, or when starting a cloud agent task.
- Use instructions for always-true rules, skills for procedures, and agents for roles with tool limits.
