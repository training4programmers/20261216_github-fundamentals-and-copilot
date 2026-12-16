# Sharing Context with Copilot Spaces

A Copilot Space is a saved collection of context (code, documents, issues, notes) that Copilot uses to answer questions. Instead of re-attaching the same material in every chat, you assemble it once and ask questions against it, alone or with your team.

---

## Creating a Space

Go to github.com/copilot/spaces and choose **Create space**. Give it a name and choose its owner: you, or an organization you belong to.

Add sources:

- **Repositories**, or specific files and folders from them.
- **Issues and pull requests**, for the discussions and decisions behind the code.
- **Free text**, such as the response-deadline rules, a glossary, or a style guide.
- **Uploads**, such as a PDF or an image of a diagram.

Choose sources that answer the questions you expect. A Space for onboarding to the Court Docket Service might hold the repository's `docs/` folder, `services/deadline_rules.py`, the issues labeled `deadline`, and a text note that explains the response periods and the weekend roll. A Space with everything in the repository adds noise, and answers get less focused.

Because GitHub sources update automatically as they change, the Space reflects the repository's current content. Text and uploaded files stay as you saved them, so update them when the facts change.

---

## Instructions for the Space

Each Space has an instructions field. Use it to set the role and the rules for answers:

```text
You answer questions about the Court Docket Service for new team members. Cite the file for every claim about behavior. When rules for computing deadlines are involved, name the rule and the function that applies it. If the sources don't say, answer that they don't.
```

Instructions apply to every question asked in the Space. Keep them short and specific, and revise them after you see how the answers read.

---

## Asking questions

Open the Space and ask:

```text
Why does a deadline that falls on a Saturday move to the following Monday, and where in the code is that done?
```

```text
List the open issues about deadline rules and say which ones touch the same files.
```

Answers cite the sources they used. Check the citations; a claim that points to no source in the Space came from the model's general knowledge.

---

## Sharing in the organization

A Space owned by an organization can be shared with its members, with a role for each person or team:

| Role | Can |
|---|---|
| Admin | Everything an editor can do, plus change sharing and delete the Space |
| Editor | Change the name, description, sources, and instructions |
| Viewer | Ask questions and see the sources and instructions |

An organization-owned Space is shared only with the organization's members, and managed users can't share outside their enterprise. A personal Space can be kept private, shared with specific users, or shared publicly. Any Copilot license can use Spaces. For a Business or Enterprise member, the organization that assigns the seat must have Spaces enabled, and usage draws on the pooled AI Credits.

A Space gives members access to answers drawn from its sources, so add only material the audience may see.

---

## Using a Space from VS Code

The GitHub MCP server exposes Spaces to Copilot in the editor, so you can ask a question against a Space from the Chat view without leaving VS Code. The server is remote (`https://api.githubcopilot.com/mcp/`) and signs in with OAuth. [Model Context Protocol Servers](../module-04-cli-customization-and-team-management/08-model-context-protocol-servers.md) in Module 4 covers adding MCP servers.

A prompt in the editor can name the Space:

```text
Using the "Docket Service Onboarding" Space, explain how a new answer deadline is computed, then point to the test that covers it.
```

Using a Space from the editor needs agent mode and the **MCP servers in Copilot** policy, which is off unless an administrator enables it or the enterprise's default policy for new features and clients turns it on. Without both, use the Space on github.com/copilot.

---

## Spaces and other features

- **Spaces versus instructions files.** `copilot-instructions.md` applies to chat, agent, and code review requests in one repository, but not to inline suggestions. A Space collects reference material for a topic, which can span repositories, and is something you ask questions against.
- **Spaces versus attaching files.** Attached files last for one conversation, so put material you'll ask about again in a Space.

---

## Spark has been retired

GitHub Spark, the feature that built small web apps from a description, no longer accepts new apps: no new apps could be created after 2026-08-04, and exporting existing ones ended 2026-08-31.

For the exam: the GH-300 study guide lists Spark among the Copilot features to know.

---

## Summary

- A Space is a saved set of repositories, files, issues, pull requests, text, and uploads that Copilot answers from.
- Choose sources for the questions you expect, because too much material makes answers vague.
- Space instructions set the role and the rules for answers, including citing sources.
- Share an organization-owned Space with its members by role: admin, editor, or viewer.
- VS Code reaches a Space through the GitHub MCP server, which needs agent mode and the **MCP servers in Copilot** policy.
- Spark is retired: no new apps after 2026-08-04.
