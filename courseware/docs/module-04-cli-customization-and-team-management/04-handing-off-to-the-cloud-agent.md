# Handing Work Off to the Cloud Agent

When a task is clear enough to run without you, the CLI can hand it to the Copilot cloud agent, which works on GitHub and opens a pull request while your terminal stays free.

---

## Delegating a session

Work out the task in an interactive session, then send it:

```text
/delegate
```

`/delegate` sends the current session to GitHub. The cloud agent picks it up, works in its own environment, and opens a pull request. Add a prompt after the command to give the agent its instruction directly, and `--base` to choose the branch the pull request targets.

```text
/delegate Add a GET /matters/{id}/deadlines/summary endpoint that returns the number of deadlines due today or later and the next due date. Follow docs/ARCHITECTURE.md and add tests.
```

The CLI reports the new pull request when it is created.

`/delegate` needs the repository on GitHub, with the cloud agent allowed for it. On Business and Enterprise, the cloud agent is part of the **Copilot in the cloud** policy, which is on by default for licensed members. An administrator can turn it off or limit it to selected repositories. See [Delegating Issues to the Copilot Cloud Agent](../module-03-testing-documentation-and-github-com/07-delegating-issues-to-the-cloud-agent.md) for the environment, the firewall, and cost.

The terminal session and the delegated task both use AI Credits. The task also uses Actions minutes on GitHub Actions, or sandbox compute in a cloud sandbox.

GitHub also documents `copilot --cloud`, which starts an interactive CLI session in a cloud sandbox. The CLI accepts it only in experimental mode. The **Copilot in the cloud** policy covers these cloud sandbox sessions too, and they use assisted permissions by default.

For the exam: the GH-300 learning path says an administrator must enable a Cloud Sandbox access policy before members can use `copilot --cloud`.

---

## Returning to a cloud session

A delegated session keeps running on GitHub after your terminal moves on. To open it again from the CLI, start the CLI with its session ID or task ID:

```powershell
copilot --connect <session-id>
```

Inside an interactive session, `/resume` switches to another session from a list, or by its ID or name.

---

## What carries over

The agent works from the task you described and from what is on GitHub:

- **The repository as pushed.** The agent clones the repository fresh, so local commits you haven't pushed aren't in it. If you have unstaged changes, the CLI asks whether to commit them as a checkpoint on a new branch; the pull request targets your current branch unless you pass `--base`.
- **The repository's instructions, skills, and custom agents**, read from the repository like any other cloud agent task.
- **Not your environment.** Local files outside the repository, local environment variables, and the contents of your virtual environment don't carry over. A session on GitHub Actions installs dependencies through `copilot-setup-steps.yml`, which a cloud sandbox doesn't run.

Write the delegation as you would an issue: the behavior wanted, where to look, acceptance criteria, and constraints.

---

## Following the pull request

The agent opens a draft pull request on a `copilot/` branch and writes a session log. Follow it on GitHub.com:

- The pull request lists the commits as they arrive.
- The **Agents** tab shows the running session and its log.
- Review comments that mention `@copilot` direct further changes.

Review it as described in [Reviewing and Iterating on the Agent's Pull Requests](../module-03-testing-documentation-and-github-com/08-reviewing-the-agents-pull-requests.md): read the log, read the diff, approve and run workflows, and have someone other than the requester approve the pull request, because the requester's approval doesn't count toward required reviews. Pull the branch into your clone when you want to run it locally.

---

## Writing project instructions with `/init`

The agent works better when the repository says how to build, test, and follow its conventions. `/init` has the CLI analyze the repository and write or update `.github/copilot-instructions.md`:

```text
/init
```

Review the file it proposes before keeping it. Check its commands against the ones the project uses (for the Court Docket Service, `.venv\Scripts\python -m pytest -q` and the Ruff checks) and its conventions against the architecture documents and decision records, and delete anything it made up. Commit the edited file so the CLI, the IDE, code review, and the cloud agent read it.

[Repository and Path-Specific Custom Instructions](05-custom-instructions.md) covers instructions in depth, including path-specific files.

---

## Summary

- `/delegate` sends the session to the cloud agent, which opens a pull request, and `--base` selects the branch it targets.
- `copilot --connect` returns to a cloud session, and `/resume` switches between sessions.
- The agent works from the pushed repository and its instructions, skills, and agents, without your unpushed commits or local environment.
- Write a delegation like an issue, with acceptance criteria.
- Follow the pull request and the **Agents** tab on GitHub.com, and review it as a colleague's work.
- `/init` drafts `.github/copilot-instructions.md` for you to review and commit.
- On Business and Enterprise, `/delegate` needs the **Copilot in the cloud** policy for the repository.
