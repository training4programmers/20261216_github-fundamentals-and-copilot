# What GitHub Copilot Is and Where It Runs

GitHub Copilot is an AI assistant that suggests code, answers questions about code, and carries out multi-step tasks, using large language models (LLMs) and the context it gathers from your project.

---

## What Copilot does

Copilot helps in five ways:

- **Inline suggestions.** As you type, it proposes the next few lines as ghost text. Next edit suggestions (NES) propose the next change elsewhere in the file.
- **Chat.** You ask questions, request explanations, and get code you can apply.
- **Agents.** In agent mode, Copilot reads files, edits several of them, runs commands, and iterates, asking for your approval according to the permission level you choose.
- **Review and summaries.** On GitHub.com it summarizes pull requests and reviews them.
- **Cloud work.** When you assign it an issue, the Copilot cloud agent works on a new branch and opens a pull request.

Copilot generates text that is likely given its input. It doesn't know your intent, and outside agent mode it doesn't run your code, so you review and test what it produces.

---

## Where it runs

| Surface | What you use it for |
|---|---|
| **IDEs** | Suggestions, chat, inline chat, and agents in your editor |
| **GitHub.com** | Questions about repositories, issues, and pull requests; summaries; code review; cloud agent tasks |
| **Copilot CLI** | Chat and agent work in the terminal |
| **GitHub Mobile** | Copilot in the cloud on a phone: questions about your repositories, and work you hand to Copilot |
| **GitHub Copilot app** | A desktop application for working with Copilot sessions |

**IDEs.** Copilot supports Visual Studio Code, Visual Studio, JetBrains IDEs, and several others. The [Copilot feature matrix](https://docs.github.com/en/copilot/reference/copilot-feature-matrix) lists the current set and what each supports, and availability differs by IDE. This course uses VS Code.

**GitHub.com.** On paid plans, Copilot in the cloud opens from github.com/copilot, from the Copilot panel on files, issues, and pull requests, and from the **Agents** tab. Besides answering questions, it can plan a change and open a pull request.

**Copilot CLI.** A terminal program, `copilot`, installed with `npm install -g @github/copilot` (Node.js 22 or later) or `winget install GitHub.Copilot`. It chats, edits files, and runs commands with your approval.

**GitHub Copilot app.** A desktop application, generally available since 2026-06-17 on macOS, Windows, and Linux. `copilot app` opens it from the terminal. On Business and Enterprise plans, the app has its own **GitHub Copilot app** policy, which is on by default and separate from the **Copilot CLI** policy.

---

## VS Code and its harnesses

In VS Code, the chat's **Session Target** picker chooses a **harness**, the runtime that handles the session and decides which features it offers:

- **Copilot** is the default harness.
- **Local** is the older harness. It is deprecated and will be removed in February 2027.

Some features exist only in Local, including `@` chat participants such as `@workspace`, the `#codebase` reference, `#fetch`, and the picker entries for terminal output and the Problems panel. The default harness takes context from files, folders, the selection, drag and drop, and the **Add Context** button. Organizations can restrict which harnesses are allowed.

The chat view has agents in a dropdown: **Ask** (answers questions; it doesn't edit files), **Agent** (edits and runs commands), and **Plan** (writes a plan before changing anything). The labs' required tasks use Ask, inline chat, and suggestions. Agent mode belongs to the optional tasks, because an organization can turn it off with its agent mode policy, and a managed device can turn it off with VS Code's `ChatAgentMode` device policy.

For the exam: GH-300 material describes `@workspace`, `@vscode`, `@terminal`, and slash commands such as `/explain` and `/tests` as the way to use chat in the IDE. They're current in the Local harness, and the slash commands are also current in other IDEs. In the default Copilot harness, typing `/` lists the commands it offers, such as `/plan` and `/compact`.

---

## The surfaces this course uses

| Module | Surface |
|---|---|
| 1 to 4 | Copilot in VS Code, in each module's demo and lab |
| 1 | The GitHub flow and codespaces (no Copilot features), presented by the instructor |
| 3 | Copilot on GitHub.com, presented by the instructor |
| 4 | The Copilot CLI, presented by the instructor |

Which features you can use depends on your organization's policies. Copilot in the IDE is required for the course. Agent mode, Model Context Protocol (MCP) servers, and the CLI depend on administrators, and the labs mark the tasks that need agent mode or MCP servers as optional. Each lab's Copilot CLI version needs the CLI.

---

## Summary

- Copilot suggests code, answers questions, reviews changes, and runs agentic tasks using LLMs and project context.
- It runs in IDEs, on GitHub.com, in the Copilot CLI, in GitHub Mobile, and in the GitHub Copilot app.
- VS Code's default Copilot harness replaces the deprecated Local harness, which will be removed in February 2027.
- Ask answers questions without editing files.
- Agent edits and runs commands, and administrators can turn it off.
- Plan writes a plan before any change.
- The course runs each demo and lab in VS Code or with the CLI, and presents GitHub.com.
