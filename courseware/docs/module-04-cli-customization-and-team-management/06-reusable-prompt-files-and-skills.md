# Reusable Prompt Files and Skills

A prompt that a team runs repeatedly can be saved in the repository and shared instead of retyped. Prompt files were the original format. Skills replace them and work in more Copilot features. [Demo 04](../../demos/04-customizing-copilot/README.md) runs a skill, and in [Activity 04](../../activities/04-customize-copilot-for-the-project/README.md) you write one.

---

## Prompt files

A prompt file is `.github/prompts/<name>.prompt.md`. Front matter configures the run, and the body is the prompt, which can reference files and variables.

```markdown
---
description: Draft a docket entry endpoint test
agent: agent
tools: ['read', 'search', 'edit']
---
Write pytest tests for ${input:endpoint:the endpoint path}.

Follow [the entries API tests](../../tests/test_entries_api.py) for fixtures and naming.
Cover the success case, a closed matter (409), and an unknown matter (404).
```

Common front matter fields are `description`, `agent` (ask, agent, plan, or a custom agent), `model`, and `tools`. In the body, `${input:name:placeholder}` asks for a value when the prompt runs, `${selection}` inserts the selected text, and a Markdown link to a workspace file adds it as context.

**Status.** Prompt files are legacy. In VS Code they run only in the Local harness, which is deprecated and will be removed in February 2027. Skills cover the same use, so write new reusable prompts as skills.

For the exam: the exam material presents prompt files as the way to save reusable prompts.

---

## Skills

A skill is a folder holding a `SKILL.md` file and any supporting files. Skills are stored under `.github/skills/<name>/SKILL.md`, and the front matter identifies them.

```markdown
---
name: add-entry-type
description: Add a new docket entry type with its response deadline rule. Use when asked to support a new kind of filing.
argument-hint: <entry type name>
---
# Add a docket entry type

1. Add the type to `src/dockets/domain/entry_types.py`.
2. Add its deadline rule to the rule table described in `docs/adr/0002-deadline-rules-in-configuration.md`.
3. Add a row for the new type to `test_each_entry_type_counts_from_the_service_date` in `tests/test_deadline_rules.py`, with the expected date as a `date(...)` literal.
4. Run `.venv\Scripts\python -m pytest -q`.

Use the checklist in [checklist.md](checklist.md) before finishing.
```

Front matter fields:

| Field | Meaning |
|---|---|
| `name` | Required. Lowercase letters, numbers, and hyphens, matching the folder name, up to 64 characters. |
| `description` | Required. What the skill does and when to use it, up to 1,024 characters. Copilot uses it to decide when the skill fits. |
| `argument-hint` | Optional. Hint shown after `/<name>` in chat. |
| `user-invocable` | Optional. Set to `false` to hide the skill from the `/` menu so only Copilot loads it. |
| `disable-model-invocation` | Optional. Set to `true` so the skill runs only when invoked by name. |

Files beside `SKILL.md` (checklists, templates, scripts, example code) are loaded only when the instructions link to them, which keeps a skill's context small until it is needed.

---

## Invoking a skill

- **By name.** Type `/` in chat and choose the skill, or type `/add-entry-type stipulation`. Text after the name is the argument.
- **Automatically.** Copilot reads each skill's `name` and `description` and loads the body when the request matches. A precise description ("Use when asked to support a new kind of filing") decides how reliably this happens.

Instructions load on every request, and a skill's body loads only when it's invoked or matched, so put procedures and checklists in skills and keep instructions to short rules that always hold.

---

## One skill, several consumers

The same `SKILL.md` serves VS Code, the Copilot CLI, Copilot code review, and the cloud agent. The CLI looks in `.github/skills/`, `.agents/skills/`, and `.claude/skills/` in a repository, and lists what it found with `/skills`.

---

## Personal skills

A skill that belongs to one developer, not the repository, goes in a personal location, such as `~/.copilot/skills/<name>/SKILL.md` or `~/.agents/skills/<name>/SKILL.md` for the CLI. Use them for habits (a preferred commit-message check) and keep anything the team relies on in the repository, where it is reviewed with the code.

---

## Writing a good skill

- Give it one job and a verb-first description.
- Number the steps and name the files, commands, and ADRs involved.
- End with a command that checks the result, such as the test run.
- Review a skill's pull request for the commands it tells an agent to run and the files it lets the agent edit.

---

## Summary

- Prompt files (`.github/prompts/*.prompt.md`) have front matter, a body, and `${input:...}` variables, but run only in the deprecated Local harness.
- Skills live in `.github/skills/<name>/SKILL.md` with `name` and `description`, and optionally `argument-hint`, `user-invocable`, and `disable-model-invocation`.
- Invoke a skill with `/<name>` or let Copilot load it when the description matches.
- Supporting files in the skill folder load only when the skill links to them.
- The same skill works in VS Code, the Copilot CLI, code review, and the cloud agent.
- Personal skills live in the user's home folders, and team skills are committed to the repository.
