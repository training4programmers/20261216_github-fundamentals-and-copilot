# Slash Commands, Chat Participants, and Context References

Copilot answers from the context it is given, and chat has shorthand for adding that context and for running common requests. What is available depends on the harness the session runs in. [Demo 01](../../demos/01-up-and-running/) and [Activity 01](../../activities/01-explore-and-extend-the-service/) attach files to Ask and check what each response read, and [Supplying and Managing Context](../module-02-prompt-engineering-and-context/03-supplying-and-managing-context.md) in Module 2 covers choosing the context.

---

## Context references in the Copilot harness

These work in the default harness:

| Reference | Adds |
|---|---|
| `#<file>` | A file, chosen as you type the name |
| `#<folder>` | A folder |
| `#selection` | The code selected in the editor |
| Drag and drop | A file or folder from the Explorer, or an image, dropped on the chat |
| **Add Context** (the **+** button) | Files and folders, issues, pull requests, and screenshots |
| Pasted text or a URL | A snippet, or a pasted issue or pull request link |

With `src/dockets/services/deadline_rules.py` attached, name it in the prompt:

```text
Using src/dockets/services/deadline_rules.py, explain how the weekend roll-forward is applied to a computed due date.
```

Copilot can pick up the open file and your selection, but that isn't the same as attaching them, so attach every file the answer depends on. Attach only the files the question needs, because extra files take up the context window without helping the answer.

---

## Slash commands in the Copilot harness

Typing `/` in the chat input lists the commands the session offers. The ones this course relies on:

| Command | Effect |
|---|---|
| `/plan` | Start the Plan agent on a task |
| `/compact` | Summarize the conversation so far to free context space |
| `/clear` | Start a fresh conversation |
| `/fork` | Copy the conversation and its history to try another direction (the files aren't copied) |
| `/<skill-name>` | Run a skill from `.github/skills/` ([Reusable Prompt Files and Skills](../module-04-cli-customization-and-team-management/06-reusable-prompt-files-and-skills.md)) |

The list in your session can differ from this table by VS Code version and by the skills your project defines.

---

## Participants and commands in the Local harness and other IDEs

Earlier chat versions and the Local harness have features that the Copilot harness doesn't document:

- **Chat participants**, typed with `@`: `@workspace` (questions about the whole codebase), `@vscode` (editor settings and commands), and `@terminal` (shell and terminal output).
- **References** such as `#codebase` (search the workspace), `#fetch` (read a web page), `#<symbol>`, and pickers for terminal output, Problems, and Source Control.
- **Slash commands** such as `/explain`, `/fix`, `/tests`, and `/doc`.

These remain available in the Local harness until it's removed in February 2027. Visual Studio, JetBrains IDEs, and Xcode offer `/explain`, `/fix`, and `/tests` (Visual Studio and Xcode add `/doc`), but not the `@` participants. If a command from a tutorial doesn't appear in the VS Code session, you are in the Copilot harness, so state the same request in a prompt instead.

```text
Explain what #selection does, step by step, and note any edge cases it doesn't handle.
```

```text
Write pytest tests for #selection that cover a weekday, a Saturday, and a Sunday service date.
```

The labs don't depend on participants or the Local-only commands.

For the exam: GH-300 material teaches chat participants (`@workspace`, `@terminal`, `@vscode`) and the slash commands `/explain`, `/fix`, `/tests`, `/doc`, `/generate`, `/optimize`, and `/new`, and expects you to know what each does.

---

## Seeing what a response used

A response in the Copilot harness opens with a collapsed line such as **Completed 4 steps**. Expand it to see what Copilot searched and which files it read. Use it to answer these questions:

- Did it read the file I meant?
- Did it miss the architecture document or the decision record that applies?
- Did it read something unexpected, such as a file with instructions in it?

If a needed file is missing, attach it and ask again. If a response cites code, open the cited file and check the lines say what the response claims.

---

## Instructions are context too

Instructions files, such as `.github/copilot-instructions.md`, `AGENTS.md`, and `.github/instructions/*.instructions.md`, are added to chat and agent sessions without you naming them. The first two always apply, and a path-specific file applies when its `applyTo` pattern matches the files in play. They don't apply to inline suggestions. [Custom Instructions](../module-04-cli-customization-and-team-management/05-custom-instructions.md) covers writing them.

---

## Summary

- In the Copilot harness, add context with `#<file>`, `#<folder>`, `#selection`, drag and drop, **Add Context**, and pasted text or links.
- Its slash commands include `/plan`, `/compact`, `/clear`, `/fork`, and `/<skill-name>`. Type `/` to see the list.
- `@workspace`, `@vscode`, `@terminal`, `#codebase`, `#fetch`, and `/explain`, `/fix`, `/tests`, `/doc` belong to the Local harness. Other IDEs offer the slash commands but not the participants.
- Expand the **Completed *n* steps** line to see what a response read, and attach what it missed.
- Instructions files add context automatically to chat and agent sessions but not to inline suggestions.
