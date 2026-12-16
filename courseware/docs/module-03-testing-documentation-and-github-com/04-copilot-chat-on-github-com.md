# Copilot Chat on GitHub.com

On GitHub.com, Copilot answers questions about the repositories, files, issues, and pull requests you can already see, and on paid plans it can also act on them.

---

## Copilot in the cloud

Paid plans, including Business and Enterprise, have had the **Copilot in the cloud** experience on GitHub.com since 2026-10-28. It answers questions about code and discussions, and it can also create branches, update files, create issues, search code by meaning, review pull requests, and plan a change, make it, and open a pull request. Copilot Free keeps the earlier Copilot Chat.

It reads only what your account can read, and content exclusion applies.

On Business and Enterprise, the **Copilot in the cloud** policy covers chat on GitHub.com and in GitHub Mobile, and the cloud agent. It's on by default for licensed members. An administrator can turn it off or limit **Repository access** (organization **Settings → Copilot → Cloud**), and an enterprise can block it. [Policies and Feature Availability](../module-04-cli-customization-and-team-management/11-policies-and-feature-availability.md) lists the other Copilot policies.

GitHub keeps your conversations with Copilot on GitHub.com for the life of the account, and Business and Enterprise data isn't used to train models. The [Copilot Trust Center](https://copilot.github.trust.page) has the current terms.

For the exam: GH-300 material says prompts and suggestions on GitHub.com and in GitHub Mobile are kept for up to 28 days.

---

## Entry points

Open it from any of these:

- **github.com/copilot**: a full-page chat that isn't tied to one repository. Add the repositories, files, issues, or pull requests you want it to use.
- **The Copilot panel**: the Copilot button on a repository page, a file, an issue, or a pull request opens a side panel. The page you are on becomes the starting context.
- **The Agents tab**: where you start and follow tasks that Copilot works on in the background (see [Delegating Issues to the Copilot Cloud Agent](07-delegating-issues-to-the-cloud-agent.md)).

Use the panel when your question is about the page in front of you, and github.com/copilot when it spans several repositories.

---

## Asking about repositories, files, issues, and pull requests

Name the material the answer should come from. Without references, Copilot answers from general knowledge.

Ways to attach context:

- Open the panel from the file, issue, or pull request, so that page is attached automatically.
- On github.com/copilot, use the attach control to pick a repository, a file, an issue, or a pull request.
- Paste a link to an issue or pull request into the prompt.

Questions like these work on a repository that holds the Court Docket Service:

```text
Which files compute a response deadline, and what do they depend on?
```

```text
Summarize the open issues and the part of the service each one affects.
```

```text
Explain what the overdue-deadlines branch changes compared with main, and list the tests that cover it.
```

Read the references Copilot lists with its answer. Ask for the source of any claim that cites no file:

```text
Show the file and lines that support the second point.
```

Chat on GitHub.com reads the repository's default branch unless you attach a branch or a pull request. State the branch when the answer depends on it.

---

## Choosing a model

The model picker in the chat input lists the models your plan and organization allow. Choose the model for the task:

- **Auto** lets Copilot choose a model for each request.
- A larger reasoning model suits architecture questions and multi-file analysis, at a higher credit cost.
- A smaller model answers quick lookups faster and costs less.

Business and Enterprise administrators choose which models are enabled, so the list on one account can differ from another's. Usage is billed in AI Credits from the organization's pooled allowance.

---

## Summary

- Copilot in the cloud (paid plans since 2026-10-28) answers questions and can also change repositories, create issues, and open pull requests.
- Entry points: github.com/copilot, the Copilot panel on a page, and the Agents tab.
- Attach repositories, files, issues, and pull requests, or open the panel from the page, so the answer is grounded in them.
- Check the references Copilot lists, and ask for the supporting file when one is missing.
- Auto picks a model per request from the models administrators enable.
- On Business and Enterprise, the **Copilot in the cloud** policy covers chat on GitHub.com and is on by default for licensed members.
- GitHub keeps conversations on GitHub.com for the life of the account.
