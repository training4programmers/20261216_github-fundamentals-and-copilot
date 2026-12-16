# Copilot Chat: Ask, Edit, and Plan

Copilot Chat lets you ask questions about code and request changes in natural language, from the Chat view or inline in the editor. [Demo 01](../../demos/01-up-and-running/) shows these in the editor, and [Activity 01](../../activities/01-explore-and-extend-the-service/) practices them on the Case Law Research Service.

---

## The Chat view and its agents

The Chat view holds a conversation with Copilot. A picker in the chat input chooses the agent for the next request:

| Agent | What it does |
|---|---|
| **Ask** | Answers questions and explains code. It doesn't edit your files. |
| **Agent** | Plans and carries out multi-step work: edits files, runs commands, and iterates. See [Agent Mode](17-agent-mode-for-multi-step-tasks.md). |
| **Plan** | Researches the task and produces a step-by-step plan for you to review before any code changes. |

Agent appears when your organization allows agent mode. Ask is always available where Copilot Chat is.

---

## Ask

Ask returns an answer in the chat. When the answer includes code, each code block has actions to **apply** it to the file, **insert** it at the cursor, or **copy** it. Nothing changes until you choose one, so Ask is the safe choice for questions, explanations, and drafts you want to review before they touch a file.

```text
Where does the Docket Service compute the response deadline for a new entry, and which function rolls a weekend date forward?
```

Good Ask prompts name what you want and what it should look at. Attach a file by typing `#` in the chat input and picking it, or with the **Add Context** button ([Slash Commands, Chat Participants, and Context References](18-slash-commands-participants-and-context.md) covers the references). When Copilot proposes code, check it with the steps in [Validating and Testing AI-Generated Output](12-validating-and-testing-ai-output.md).

---

## Inline chat

Select code, or place the cursor, and press **Ctrl+I**. Type an instruction in the box that opens over the editor.

```text
Add a docstring that states what this function returns when the entry type has no rule.
```

Copilot edits the selection and shows the result as a diff in the editor. Choose **Keep** to accept it or **Undo** to discard it. The change stays small and local, which makes it easy to review, and you can follow up in the same box to adjust it.

Use inline chat for a focused change: rename, extract a helper, add a docstring, tighten a type, fix a line.

### In the terminal

**Ctrl+I** also works in the integrated terminal. Describe what you want to do in words, and Copilot suggests a command that you can **Run** or **Insert** at the prompt to edit it first. Read the command before running it.

---

## Plan

Choose **Plan** in the agent picker, or type `/plan` followed by the task, and Copilot investigates the codebase and returns a plan before it changes any code: the steps, the files involved, and open questions. You can answer questions and revise the plan, then hand it to Agent to carry out.

```text
/plan Add an endpoint that lists a matter's entries filed in the last 30 days.
```

Plan fits tasks where the approach matters: a new endpoint, a refactoring across layers, or a change you aren't sure how to structure. Checking the plan against `docs/ARCHITECTURE.md` and the decision records catches a wrong design before any code exists.

---

## Edit mode and Copilot Edits

Earlier versions of Copilot Chat had a separate **Edit** mode for changing several files from one prompt, where you chose the files and reviewed every edit. Edit mode was deprecated and hidden in VS Code 1.110, and its hide setting was removed in 1.126. Agent now covers multi-file edits. Edit still shows next to Ask when agent mode is turned off, by the organization's agent mode policy or by VS Code's `ChatAgentMode` device policy, so an organization that disables agent mode keeps a way to change several files from chat.

For the exam: GH-300 material calls multi-file editing from chat "Copilot Edits" and describes Edit mode as a separate mode. Today that work is done with Agent, or with Edit where the policy has turned Agent off.

---

## Harnesses

The chat's **Session Target** picker chooses the harness that runs the session. The **Copilot** harness is the default, and it's the one this course uses. The **Local** harness, the one used before the Copilot harness arrived, is deprecated and will be removed in February 2027. Administrators can restrict which harnesses are available.

The two harnesses differ in which context references, slash commands, and customization files they support. [Slash Commands, Chat Participants, and Context References](18-slash-commands-participants-and-context.md) lists the differences. If a feature in a guide or on a blog isn't on your screen, check the session target first.

---

## Choosing between them

| You want to | Use |
|---|---|
| Understand code or get an answer | Ask |
| Change a few lines in front of you | Inline chat |
| Decide on an approach before writing code | Plan |
| Make a multi-file change and run tests | Agent |
| Change several files when Agent is off | Edit (where shown) |

---

## Summary

- The Chat view's agent picker offers Ask, Agent, and Plan.
- Ask answers questions and doesn't edit files. You apply, insert, or copy its code blocks.
- Inline chat (**Ctrl+I**) edits a selection and shows a diff to **Keep** or **Undo**. In the terminal it suggests a command to **Run** or **Insert**.
- Plan (`/plan`) produces a reviewable plan before any change.
- Edit mode is deprecated and hidden. It appears with Ask only when agent mode is turned off.
- The Copilot harness is the default, and the Local harness is deprecated.
