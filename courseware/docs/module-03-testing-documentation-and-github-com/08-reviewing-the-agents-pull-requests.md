# Reviewing and Iterating on the Agent's Pull Requests

A person decides whether to merge the cloud agent's pull request after reading it, and the repository's normal review and checks apply.

---

## Read the session log first

The pull request links to the agent's **session log**, which also appears in the Agents tab. It shows what the agent read, the commands it ran, the test output, and the reasoning behind its choices.

In the log, check:

- **Did it understand the issue?** Compare the task as the first steps restate it with the issue.
- **Did it run the tests?** Look for the test command and its result. A change with no test run is unverified, whatever the description says.
- **What did it skip or work around?** A blocked request from the firewall, a failing test it left, or an assumption it states are places to look in the diff.

Use the log to decide which parts of the diff to read closely.

---

## Review the diff as you would a colleague's

- **Scope.** The files changed match the issue. Unrelated edits, reformatting, or a dependency added without discussion are reasons to push back.
- **Conventions.** It follows the project's standards: for the Court Docket Service, rule logic in small pure functions in `deadline_rules.py`, thin routes, errors from the shared error module.
- **Tests.** New behavior has tests that would fail without the change, and no existing test was weakened or deleted to make the suite pass.
- **Correctness.** Check the edge cases the issue implies: an unknown matter, a closed matter, a deadline that rolls past a weekend.
- **Security and secrets.** Nothing sensitive is committed, and inputs are validated.

Copilot's own review can add a second pass:

```text
Review this pull request against docs/ARCHITECTURE.md and list any place it departs from the layering rules.
```

---

## Iterating with `@copilot`

To change the pull request, comment on it and mention `@copilot`. You need write access to the repository. The agent picks up the comment, works, and pushes more commits to the same branch.

```text
@copilot The summary route builds the query inside the endpoint. Move the query into repositories/deadlines.py, call it from DocketService, and keep the endpoint thin. Add a test for a matter with no entries.
```

When you write the comment:

- Make one request per comment where you can; combined requests get partially done.
- Name the file, function, or line, so the agent doesn't search.
- State the expected behavior, not only what is wrong.
- Use a review comment on a specific line for a local fix; use a general comment for a change across files.

Review comments written as part of a formal review with **Request changes** or **Comment** reach the agent when they mention `@copilot`. The agent responds by pushing commits and replying to the thread. Each iteration uses AI Credits and Actions minutes.

If a task is going the wrong way after two rounds, close the pull request, fix the issue, and start again, because each further round is another session of AI Credits and Actions minutes.

---

## Approve and run workflows

By default, workflows on a Copilot-created pull request wait for approval: the pull request shows **Approve and run workflows**, and the checks start after a person with write access chooses it. A repository setting can skip the approval. Read the diff for changes to workflow files, scripts, or test configuration before approving, because the workflows run with the repository's permissions.

When the checks finish, ask the agent to fix any failure. A passing run still needs the diff review above.

---

## Who can approve

The pull request opens as a draft, and when the session ends Copilot requests a review from the person who asked for the work.

The approval of the person who asked, by assigning the issue or starting the task, **doesn't count toward required reviews**. Another member with the required permissions reviews and approves, and branch protection applies as it does to any pull request. Merge only after that review and green required checks.

---

## The audit log

The organization's audit log records the agent's activity under `actor:Copilot` and keeps the entries for 180 days, so an administrator can trace a change back to the agent.

---

## Summary

- Read the session log to see what the agent understood, ran, and worked around.
- Review the diff for scope, conventions, tests that fail without the change, and edge cases.
- Comment with `@copilot` (write access required) to iterate on the same branch, one specific request at a time.
- If a task keeps drifting, fix the issue and start over.
- By default, workflows wait for **Approve and run workflows**. Read workflow and test-config changes first.
- The requester's approval doesn't count toward required reviews, so another reviewer approves.
- Agent activity appears in the audit log as `actor:Copilot`.
