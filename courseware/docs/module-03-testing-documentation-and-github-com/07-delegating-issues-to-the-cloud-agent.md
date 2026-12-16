# Delegating Issues to the Copilot Cloud Agent

The Copilot cloud agent works on a task in the background, on GitHub's infrastructure. Given an issue or a prompt, it plans the change, edits code, runs tests, and pushes a branch for a pull request.

![The cloud agent loop: an issue goes to Copilot, which works on a copilot/ branch in a firewalled Actions environment, opens a pull request, and iterates on review comments until a person merges it](../../diagrams/png/03-cloud-agent-loop.png)

*Figure: The cloud agent loop, from issue to a pull request that a person reviews and merges.*

GitHub's earlier documentation called this feature the Copilot coding agent.

---

## Starting a task

Start a task from any of these:

- **Assign the issue to Copilot.** Open the issue, choose **Assignees**, and select Copilot. A dialog lets you add an optional prompt, a base branch, a custom agent, and a model.
- **The Agents tab.** Describe the work, pick the repository, and choose **Start task**.
- **`/task` in chat.** In Copilot chat on GitHub.com, `/task` followed by the description starts a task.

Assignment links the work to the issue, so the issue records who is on it and the pull request references it.

---

## What the agent does

When you assign an issue to Copilot, the agent:

1. Starts an isolated environment, built on GitHub Actions, and checks out the repository.
2. Reads the issue, the repository, and its instructions, and plans the change.
3. Creates **one branch** with a `copilot/` prefix and commits to it.
4. Opens **one pull request** from that branch, as a draft, referencing the issue.
5. Writes a **session log** of the steps it took: files read, commands run, test output, and its reasoning. The log is linked from the pull request and the Agents tab.

An Actions-based session has a maximum length of 59 minutes. A task that needs longer comes back unfinished, so split it into smaller issues.

A task started from the **Agents** tab can run in a cloud sandbox instead, the default where both environments are offered. A sandbox doesn't run `copilot-setup-steps.yml` and has no 59-minute limit. A task started from the **Agents** tab opens a pull request only when the prompt asks for one; `/task` opens one as it works.

---

## Setting up its environment

By default the agent discovers how to build and test the repository by trying. Make that reliable with a `copilot-setup-steps.yml` file in `.github/workflows/`, which runs before the agent starts in an Actions session:

```yaml
name: Copilot Setup Steps

on: workflow_dispatch

jobs:
  copilot-setup-steps:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - uses: actions/checkout@v7.0.1
      - uses: actions/setup-python@v7.1.0
        with:
          python-version: "3.11"
      - run: python -m pip install -r requirements.txt
```

The job name must be `copilot-setup-steps`. The agent then starts with dependencies installed, so it spends its time on the task instead of discovering the setup.

### The firewall

In both environments, a firewall blocks the agent's requests to hosts outside its allowlist. When it blocks one, Copilot adds a warning with the blocked address to the pull request description or a comment. Add a host the project needs under the repository's **Settings → Copilot → Internet access**.

---

## What it reads

The agent follows the repository's customization files, so the same files you write for the IDE steer it:

- `.github/copilot-instructions.md`, path-specific `.github/instructions/*.instructions.md`, and `AGENTS.md`.
- Skills in `.github/skills/`.
- Custom agents in `.github/agents/`, selectable when you start the task.

[Repository and Path-Specific Custom Instructions](../module-04-cli-customization-and-team-management/05-custom-instructions.md) in Module 4 covers writing them. Put the build and test commands and the project's conventions in the instructions, so the agent doesn't have to guess them.

---

## Cost and policy

A task uses **AI Credits** for the model's work, plus **Actions minutes** for a session on GitHub Actions or sandbox compute for a session in a cloud sandbox. AI Credits and Actions minutes come from the organization's allowance.

On Business and Enterprise, the cloud agent is part of the **Copilot in the cloud** policy, which is on by default for licensed members. An administrator can turn it off or limit it to selected repositories. Content exclusion applies to the agent.

---

## Writing an issue the agent can act on

Write the issue as you would for a new colleague. Include:

- **The behavior wanted**, stated so a test can check it.
- **Where to look**: files, modules, or endpoints involved.
- **Acceptance criteria**, as a checklist.
- **Constraints**: the conventions to follow, and what not to touch.

An example for the Court Docket Service:

```markdown
## Add a deadline summary endpoint

`GET /matters/{id}/deadlines/summary` returns, for one matter, the number of deadlines due today or later and the earliest of those due dates.

### Acceptance criteria

- [ ] Returns `{"upcoming": <int>, "next_due": <date or null>}`.
- [ ] Unknown matter returns 404 with the existing `matter_not_found` error shape.
- [ ] The query lives in `repositories/deadlines.py`, and the route stays thin.
- [ ] Tests added in `tests/test_deadlines_api.py`; `pytest` and Ruff pass.

Follow `docs/ARCHITECTURE.md`. Don't change existing response shapes.
```

---

## Summary

- Start a task by assigning an issue to Copilot, from the **Agents** tab, or with `/task` in chat.
- An assigned issue runs in a GitHub Actions environment, commits to one `copilot/` branch, and opens one draft pull request with a session log.
- Actions sessions are capped at 59 minutes, so split large work into smaller issues.
- An **Agents** tab task can run in a cloud sandbox, which skips the setup steps and the 59-minute limit and opens a pull request when asked.
- `.github/workflows/copilot-setup-steps.yml` installs dependencies before an Actions session starts.
- A firewall limits internet access, and a blocked request shows as a warning on the pull request.
- It reads instructions, skills, and custom agents from the repository.
- It uses AI Credits, plus Actions minutes for an Actions session or sandbox compute for a cloud sandbox session.
- On Business and Enterprise, the **Copilot in the cloud** policy covers it and is on by default for licensed members.
- Write the issue with the behavior wanted, where to look, acceptance criteria, and constraints.
