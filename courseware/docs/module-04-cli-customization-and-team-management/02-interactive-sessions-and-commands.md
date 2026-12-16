# Interactive Sessions and Common Commands

The Copilot CLI runs either as an interactive session, where you converse and approve actions, or as a single prompt that runs and exits.

---

## Interactive sessions and one-shot prompts

Start a session from the repository root:

```powershell
copilot
```

Type a request at the prompt. Copilot reads what it needs, proposes changes or commands, and by default asks before it edits a file or runs a command that isn't read-only.

To run one prompt and exit, use `-p`:

```powershell
copilot -p "List the endpoints in src/dockets/api and the test file that covers each"
```

Use `-p` in scripts and for quick questions. Nobody is there to answer an approval prompt, so a `-p` run performs only the actions that the startup options in [Approvals](#approvals) allow. `-i "<prompt>"` starts an interactive session and runs that prompt first.

The labs' CLI versions work this way: each [activity](../../activities/) has a `README-CLI.md` that runs a session in a second VS Code terminal in the lab's `end` folder, and each [demo](../../demos/) has a CLI trail that does the same in its `live` folder.

For the exam: the GH-300 learning path calls `copilot -i` the one-shot option and lists `/explain`, `/suggest`, and `/revise` commands, which the current CLI doesn't have.

---

## Modes

Press **Shift+Tab** to cycle through the modes:

- **Interactive**: the default. Copilot acts one step at a time and asks before risky actions.
- **Plan**: Copilot analyzes the request and writes a plan for you to review before any change.
- **Autopilot**: Copilot works through the task on its own across turns, within the permissions you've granted.

Start in plan mode for work that touches several files, and read the plan before letting it proceed. Choose a mode at startup with `--mode interactive|plan|autopilot`.

---

## Approvals

In the default permission mode, manual approval, Copilot asks before it edits a file, runs a command that isn't read-only, or calls an MCP tool. For each request, choose:

- **Yes**: allow this request only.
- **Yes, and don't ask again for `<command>` in this repo**: stop asking for the command it names in this repository (or folder). The CLI saves the choice in `~/.copilot/permissions-config.json`, so it applies in later sessions too. Where there's no location to save, the option lasts for the session instead.
- **No, and tell Copilot what to do differently**: refuse, and type what Copilot should do instead.

Use `/permissions` to see and change the permission mode: **manual approval**, **assisted**, or **allow-all**. In assisted mode, a model reviews each request, approves the ones it judges safe, and asks you about the rest. That review is probabilistic and isn't a security boundary. Allow-all approves every request. A session starts in manual approval unless an eligible organization makes assisted its default. Options at startup narrow or widen the rules:

```powershell
copilot --deny-tool "shell(git push)" --deny-tool "shell(Remove-Item)"
```

`--allow-tool` approves a tool or command pattern without asking, and `--deny-tool` always refuses one. Deny rules win. A PowerShell command matches by the name as typed, so `shell(Remove-Item)` doesn't cover an alias such as `rm`. `--allow-all-tools` approves every tool without asking, and `--allow-all` and `--yolo` also lift the path and URL checks. Deny rules and organization rules still apply. Use these options only in a disposable environment. [Scripts and Files](03-scripts-and-files.md) covers what to approve and what to refuse.

---

## Referencing files and directories

Mention a path with `@` in the prompt to put the file in context:

```text
Explain how @src/dockets/services/deadline_rules.py computes a weekend roll-forward.
```

```text
Compare @tests/test_deadline_rules.py with the rules in @src/dockets/services/deadline_rules.py and list rules with no test.
```

Without a reference, Copilot searches the project itself. A reference is faster and avoids it reading the wrong file. Use `/add-dir` to give a session access to a folder outside the current one.

---

## Common commands

Type these at the prompt. `/help` lists them all.

| Command | What it does |
|---|---|
| `/model` | Choose the model for the session |
| `/context` | Show how much of the context window is used and by what |
| `/usage` | Show usage for the session |
| `/clear` | Close this session and start a fresh one |
| `/new` | Start a new conversation, as `/clear` does; `/new worktree` starts one in a new Git worktree and leaves this one as it is |
| `/review` | Review the changes in your working tree |
| `/diff` | Show the uncommitted changes in the current folder |
| `/instructions` | List the instruction files in effect |
| `/skills` | List and manage skills |
| `/agent` | Choose a custom agent |
| `/mcp` | List and manage MCP servers |

```text
/context
```

When `/context` shows the window mostly full, run `/compact` to summarize the conversation, or `/clear` to start fresh and restate the task.

`/model` lists only the models the organization enables, and `/usage` shows the session's usage, which is billed in AI Credits from the pooled allowance. Start the CLI with `--max-ai-credits` (30 or more) to set a soft cap for the session: the response that crosses it finishes, and the next model call is blocked.

`/instructions` confirms that `.github/copilot-instructions.md`, `.github/instructions/`, and `AGENTS.md` loaded. The CLI also reads skills from `.github/skills/` and custom agents from `.github/agents/`, as covered in [Reusable Prompt Files and Skills](06-reusable-prompt-files-and-skills.md) and [Custom Agents](07-custom-agents.md).

---

## The built-in GitHub MCP server

The CLI includes the GitHub MCP server with a subset of its tools, so it can read issues, pull requests, and repository content on GitHub without extra setup:

```text
List the open issues in this repository and say which ones concern deadline calculation.
```

`/mcp` shows the connected servers and the tools they expose. Add other servers with `copilot mcp` or `/mcp`, and turn the built-in ones off with the `--disable-builtin-mcps` option. Where the organization turns off the **MCP servers in Copilot** policy, neither the built-in server nor the ones you add start.

---

## Summary

- `copilot` starts an interactive session, and `copilot -p "…"` runs one prompt and exits.
- **Shift+Tab** cycles interactive, plan, and autopilot. Use plan for multi-file work.
- In manual approval, the default permission mode, approve once, stop the CLI asking for a command in this repository (saved for later sessions), or refuse.
- `/permissions` switches the permission mode between manual approval, assisted, and allow-all, and an organization can make assisted the default.
- `--allow-tool` and `--deny-tool` set the rules, and deny wins.
- Avoid `--allow-all` and `--yolo` outside a disposable environment.
- Reference files with `@path` so Copilot reads the right ones.
- Common commands: `/model`, `/context`, `/usage`, `/clear`, `/new`, `/review`, `/diff`, `/instructions`, `/skills`, `/agent`, `/mcp`.
- `--max-ai-credits` sets a soft cap on a session's AI Credits.
- The GitHub MCP server is built in with a subset of tools, and the **MCP servers in Copilot** policy can turn it off.
- Each lab and demo has a Copilot CLI version (`README-CLI.md`) that runs a session in a second VS Code terminal.
