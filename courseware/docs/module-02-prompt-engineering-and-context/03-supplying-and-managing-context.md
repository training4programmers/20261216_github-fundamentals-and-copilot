# Supplying and Managing Context

Copilot answers from your prompt plus the context it gathers or you attach. [Demo 02](../../demos/02-structured-prompts/) explains code from attached files in a new chat, and [Activity 02](../../activities/02-build-a-feature-with-structured-prompts/) attaches the files and decision records a feature needs.

---

## What Copilot gathers by itself

- **Inline suggestions** use the file you are editing, nearby open files, and the cursor position. Instruction files don't apply to inline suggestions.
- **Ask, Plan, and Agent** include the active file and your selection when relevant, and can search the workspace and read files on their own, so they often find code you didn't name. Only Agent edits files. A response begins with a collapsed **Completed *n* steps** line that lists what it read.

Automatic gathering misses files: a file that is closed, named differently from your prompt's wording, or outside the opened folder may never be read. Open the folder you mean to work in, not a parent folder. In this course, open an activity's `end` folder, because a parent folder would also expose the solution files.

---

## What you add

VS Code runs each chat session in a harness, chosen in the **Session Target** picker; [What GitHub Copilot Is and Where It Runs](../module-01-foundations-and-the-editor/06-what-copilot-is-and-where-it-runs.md#vs-code-and-its-harnesses) in Module 1 describes them. In the default Copilot harness, attach context with:

| Way | Effect |
|---|---|
| `#<file>` or `#<folder>` | Adds that file or folder; type `#` and pick from the list |
| `#selection` | Adds the code selected in the editor |
| **Add Context** (**+**) | Opens a picker for files, folders, issues, pull requests, and screenshots |
| Drag and drop | Drops files or editor tabs into the chat |
| Pasted text or a URL | Adds the text, or an issue or pull request link |

With both files attached, name them in the prompt:

```text
Explain how src/dockets/services/docket_service.py decides when an entry creates a deadline, using the rules in src/dockets/services/deadline_rules.py.
```

Some references belong to the Local harness, which is deprecated and scheduled for removal in February 2027: `@workspace`, `#codebase`, `#fetch`, `#<symbol>`, and the pickers for terminal output, Problems, and Source Control. They appear in older tutorials and in the exam material. Typing `#` or `/` in your Chat view lists what your harness offers.

For the exam: GH-300 material teaches the `@workspace` participant to scope chat, and slash commands such as `/explain`, `/fix`, and `/tests` for common tasks.

Prefer narrow context. An attached file and a selection give Copilot the exact code and leave room in the context window. A whole folder of unrelated files fills the window with code the question doesn't need.

---

## Standing context: instruction files

Instructions are context that Copilot adds to every relevant request without you typing it:

- `.github/copilot-instructions.md` or `AGENTS.md` apply to the whole project.
- `.github/instructions/*.instructions.md` apply when their `applyTo` glob matches the files in play.

Use them for facts that every prompt would otherwise repeat: the layers, the test command, naming rules, the ADRs to follow. [Repository and Path-Specific Custom Instructions](../module-04-cli-customization-and-team-management/05-custom-instructions.md) in Module 4 covers writing them. When a response ignores a project rule, check that the instructions file is where Copilot looks for it and that its `applyTo` glob matches the files in play, then restate the rule in a follow-up.

---

## The context window

Every model reads a fixed amount of text per request: the instructions, your attached context, the conversation so far, and the response being written. This amount is the context window. A long chat, a large attachment, or many tool results consume it.

When the window fills, quality drops before anything fails visibly: the model loses early details, repeats earlier mistakes, or ignores a constraint from the start of the chat. Manage it:

- Start a new chat for an unrelated task, so turns about another feature don't fill the context window.
- Run `/compact` in a long chat to summarize the conversation into less space.
- Run `/clear` to empty the chat, or `/fork` to copy the chat and its history and try a different direction without losing the original. A fork doesn't copy the files, so an Agent run in it edits the same workspace.
- Remove attachments you no longer need.
- Put durable rules in an instruction file so you don't re-paste them.

---

## Seeing what a response used

Expand **Completed *n* steps** on a response to see the files it read and the searches it ran. If a file that matters isn't listed, attach it and ask again. If an unrelated file is listed, remove it.

---

## Content exclusion

On Copilot Business and Enterprise, an administrator can exclude files or paths from Copilot. Content exclusion keeps excluded files out of what Copilot sends, so they don't shape suggestions or chat answers. It applies to agent mode, the Copilot CLI, the GitHub Copilot app, the cloud agent, and code review. Content exclusion is not a security boundary: it reduces what Copilot reads, but it doesn't stop other tools or people from reading the files. [Content Exclusions](../module-04-cli-customization-and-team-management/10-content-exclusions.md) in Module 4 covers how administrators set it up.

If Copilot can't see a file you attached, check with your administrator whether a path is excluded.

---

## Summary

- Copilot gathers the active file, the selection, and open files. Ask, Plan, and Agent also search the workspace and read files.
- Add context explicitly with `#<file>`, `#<folder>`, `#selection`, **Add Context**, drag and drop, or pasted text.
- `@workspace`, `#codebase`, and `/explain`-style commands belong to the deprecated Local harness.
- Instruction files give standing context for chat and agents, and don't apply to inline suggestions.
- Keep the context window clear: start new chats for new tasks, use `/compact`, and attach only what matters.
- Expand **Completed *n* steps** to see what a response read.
- Content exclusion removes files from Copilot's context on Business and Enterprise, but it isn't a security boundary.
