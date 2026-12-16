# Activities

Four hands-on labs, each on the **Case Law Research Service**, a Python FastAPI service that a legal research platform's team maintains. Each of the course's four modules has one lab, which practices that module's skill in Visual Studio Code ([VS Code](#glossary)) with GitHub Copilot. The labs are independent: every lab starts from the service as the team has it, so you can do them in any order.

## How each activity is organized

```
NN-slug/
├── README.md     # the VS Code version: objective, prerequisites, inputs, tasks, requirements
├── README-CLI.md # the Copilot CLI version: the same tasks in the terminal
├── begin/        # the Case Law Research Service as the team has it
├── end/          # a copy of begin/: you work here
├── solution/     # one good answer: the service at the end of this activity
└── assets/       # (Activity 02) the examples to paste, shown in full in README.md
```

## Two versions of every lab

Each lab has two versions that use the same folders and reach the same `solution/`: `README.md` works in the editor, and `README-CLI.md` works in the Copilot command-line interface ([CLI](#glossary)), which runs in a second VS Code terminal. You choose a version for each lab, and you can choose differently from one lab to the next. The CLI version needs the Copilot CLI installed (from the Student Machine Setup sheet) and your organization's **Copilot CLI** policy. Where either is missing, do the VS Code version.

## Required and optional tasks

Every lab's required tasks use only Copilot in the editor: inline suggestions, next edit suggestions, inline chat, and Ask in the Chat view. Inline suggestions come with your Copilot Business or Enterprise seat, and chat in the integrated development environment ([IDE](#glossary)) needs only your organization's **Copilot Chat in the IDE** policy. A VS Code device policy can still turn next edit suggestions off. Where a step uses one and none appears, use ghost text or inline chat. Activity 04 also needs your organization to allow customizations from the project's own files, which an enterprise setting or a VS Code device policy can block; Tasks 3 and 4 have hints for a skill or custom agent that doesn't load.

After the required tasks, each lab's VS Code version has **Optional** tasks that use features an organization may turn off: agent mode or Model Context Protocol ([MCP](#glossary)) servers. Each optional task names the feature it needs. If your organization has turned the feature off, skip the task.

## The activities

| # | Activity | Module | Versions | Optional tasks (VS Code) |
|---|---|---|---|---|
| 01 | Explore and Extend the Service | 1 | [VS Code](01-explore-and-extend-the-service/README.md) · [Copilot CLI](01-explore-and-extend-the-service/README-CLI.md) | Agent mode |
| 02 | Build a Feature with Structured Prompts | 2 | [VS Code](02-build-a-feature-with-structured-prompts/README.md) · [Copilot CLI](02-build-a-feature-with-structured-prompts/README-CLI.md) | Agent mode |
| 03 | Test the Service with pytest | 3 | [VS Code](03-test-the-service-with-pytest/README.md) · [Copilot CLI](03-test-the-service-with-pytest/README-CLI.md) | Agent mode |
| 04 | Customize Copilot for the Project | 4 | [VS Code](04-customize-copilot-for-the-project/README.md) · [Copilot CLI](04-customize-copilot-for-the-project/README-CLI.md) | MCP servers and agent mode |

## Working an activity

1. In VS Code, open the activity's `end` folder from the class files in `$HOME\copilot-class`. Open only an `end` folder, never a folder above it: Copilot would read the solutions.
2. Follow the version you chose: `README.md` (VS Code) or `README-CLI.md` (Copilot CLI).
3. Compare your result with `solution/` after you finish, not before.
4. When you're done, **email your instructor**.

No lab runs git. The folders are local, and each lab's `end` folder starts as a fresh copy of the service.

## Related

- [Demos](../demos/): the instructor's demo before each lab, on the Court Docket Service
- [Documentation](../docs/): the concepts behind each activity

## Glossary

- **CLI** (command-line interface): a program used by typing commands in a terminal, such as the GitHub Copilot CLI (`copilot`).
- **IDE** (integrated development environment): an editor with built-in tools for writing, running, and debugging code, such as Visual Studio Code.
- **MCP** (Model Context Protocol): an open protocol that lets an AI tool call external tools and read external data through servers.
- **VS Code** (Visual Studio Code): Microsoft's code editor, where GitHub Copilot runs in this course's labs.
