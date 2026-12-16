# Agent Mode for Multi-Step Tasks

Agent mode lets Copilot work through a task on its own: it reads files, edits them, runs commands such as the tests, reads the results, and keeps going until the task is done or it needs you. [Demo 01](../../demos/01-up-and-running/) builds an endpoint with it, and the optional tasks in [Activity 01](../../activities/01-explore-and-extend-the-service/), [Activity 02](../../activities/02-build-a-feature-with-structured-prompts/), and [Activity 03](../../activities/03-test-the-service-with-pytest/) use it.

![The chat agents (Ask, Agent, Plan), the three permission levels, Autopilot, and the checkpoints that let you review and undo changes](../../diagrams/png/01-chat-agents-and-permissions.png)

*Figure: The three chat agents, the permission levels that govern Agent's tool calls, and the Keep, Undo, and checkpoint controls for reviewing its changes.*

---

## What the agent does

Given a goal, Agent loops through four steps:

1. **Gather context.** It searches and reads files in the workspace.
2. **Edit.** It changes one or more files.
3. **Act.** It runs tools, such as terminal commands and the test suite.
4. **Check and repeat.** It reads the output, such as a failing test or a lint error, and fixes it.

```text
Add a GET /matters/{id}/entries/latest endpoint that returns the most recent docket entry, following the layers in docs/ARCHITECTURE.md. Add tests, run them, and fix any failures.
```

The response shows what it did as it goes, and a collapsed summary lists the steps it took and the files it read. Use that list to learn what it relied on.

---

## Permission levels

Every tool call, such as a file edit outside the workspace or a terminal command, is checked against the session's permission level. In the Copilot harness:

| Level | Behavior |
|---|---|
| **Manual permissions** (default) | Asks before any action that the runtime, a rule, or a saved approval hasn't already allowed. Workspace edits are saved and wait for **Keep** or **Undo** |
| **Assisted permissions** | Approves routine, low-risk actions itself and asks about the rest |
| **Allow all** | Approves every action without asking |

**Autopilot** is a separate mode, not a permission level. It keeps the agent working across turns toward the goal without waiting for you to continue, so use it only with a permission level you'd accept for unattended work.

Start with Manual permissions. Move to a looser level for a task you understand, in a folder where a mistake is easy to undo, and return to Manual for anything that touches files or systems you can't easily restore. Administrators can restrict these options.

### Approving tool calls

When the agent wants to run a terminal command that no rule or earlier approval allows, it shows the command and waits. Read it before you approve, and choose the scope: **Allow Once**, **In this Session**, or **Always Allow**. **Skip** declines it.

- Does it run what the task needs, such as `.venv\Scripts\python -m pytest -q`?
- Does it install packages, delete files, or reach the network? Each needs a reason.
- Does it come from instructions found in a file or web page rather than your request? That is a prompt-injection signal; deny it ([Risks and Limitations of Generative AI Tools](10-risks-and-limitations-of-generative-ai.md)).

Approving a command lets it run with your permissions on your machine.

---

## Reviewing and undoing changes

Agent saves its edits as it works, so review them before you keep them:

- **Keep or Undo.** Each edited file shows a diff with controls to **Keep** or **Undo** the change, per hunk, per file, or for the whole session. Pending edits are already on disk, so a test run uses them.
- **Checkpoints.** The session records checkpoints as it works. Restore one to return the files and the chat to an earlier point, then try a different prompt. A checkpoint doesn't undo a terminal command the agent ran, such as a package install.
- **Your own checks.** Run the tests, lint, and read the diff. [Validating and Testing AI-Generated Output](12-validating-and-testing-ai-output.md) applies in full to an agent's change, which tends to be larger and to touch more files than you asked for.

Check that the agent didn't make tests pass by editing the tests, and that it added no dependency the project doesn't allow.

---

## Sessions and sub-agents

A chat conversation with an agent is a **session**. The session keeps its history, context, and checkpoints, and you can start more than one, for example a long refactoring in one and a quick question in another. Slash commands such as `/compact` shrink a long session's history, and `/fork` copies the conversation to try another direction, without copying the files ([Slash Commands, Chat Participants, and Context References](18-slash-commands-participants-and-context.md)).

An agent can delegate part of a task to a **sub-agent**, a separate agent run with its own context that does a focused job, such as researching a part of the codebase, and returns a summary. Sub-agents keep a large investigation from filling the main session's context. You can see them in the steps the response lists.

---

## When to use something smaller

Agent touches more files and runs more commands than the other tools, so its result takes longest to review. Use Ask or inline chat when the change fits them ([Choosing between them](16-copilot-chat-ask-edit-and-plan.md#choosing-between-them)).

---

## When Agent is off

An organization owner can turn agent mode off with the agent mode policy on the organization's **Policies** page (for an enterprise, under **AI controls**). On a managed device, VS Code's `ChatAgentMode` device policy can also turn it off. Agent then disappears, and the Chat view offers Ask and the deprecated Edit. The required lab tasks use only features that remain, and each optional task that needs Agent starts "Do this task if your organization enables agent mode."

---

## Summary

- Agent reads, edits, runs commands, and iterates on results until the task is done.
- Permission levels in the Copilot harness are Manual permissions (default), Assisted permissions, and Allow all. Autopilot is a separate mode that works across turns.
- Under Manual permissions, a command that no rule or saved approval allows waits for you, and edits wait for Keep or Undo.
- Read every terminal command before approving it, and deny actions that come from content rather than your request.
- Review changes with Keep or Undo, restore checkpoints, run the tests, and read the diff.
- Sessions keep history and checkpoints, and sub-agents handle focused work in their own context.
- Prefer Ask or inline chat when they're enough.
- The agent mode policy, or VS Code's `ChatAgentMode` device policy, can turn Agent off. The required lab tasks don't need it.
