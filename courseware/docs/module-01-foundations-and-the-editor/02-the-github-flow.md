# The GitHub Flow

The GitHub flow is a lightweight, branch-based way to change a codebase with review before every merge.

---

## The six steps

![The GitHub flow: branch, commit, pull request, review, merge, delete the branch, with the main branch running along the bottom and a loop from review back to commit.](../../diagrams/png/01-github-flow.png)

*Figure: The GitHub flow. A branch leaves `main`, collects commits, becomes a pull request, loops through review until approved, merges into `main`, and is deleted.*

1. **Branch.** Create a branch from `main` with a name that describes the work.
2. **Commit.** Make changes in small commits and push them to GitHub.
3. **Pull request.** Open a pull request (PR) to propose merging the branch into `main`. The PR holds the description, the diff, the discussion, and the check results.
4. **Review.** Teammates comment, request changes, or approve. You push more commits to the same branch to address feedback, and the PR updates itself.
5. **Merge.** When the PR is approved and its checks pass, merge it into `main`.
6. **Delete the branch.** Delete it after the PR merges, with the button on the PR or the repository setting that deletes head branches automatically.

The flow has one long-lived branch and many short-lived ones, so the history of `main` reads as a list of reviewed changes. Deployment sits outside the six steps. The merged code ships through the team's pipeline, so `main` must always hold code that can be released, and some teams deploy the branch to a test environment before merging.

---

## Merge options

A PR can merge in three ways, and the repository settings decide which are available:

| Option | Result on `main` |
|---|---|
| Merge commit | All branch commits plus one merge commit |
| Squash and merge | One commit holding the whole change |
| Rebase and merge | The branch commits replayed one by one, with no merge commit |

Squash and merge is the usual choice when branches carry work-in-progress commits, because `main` gets one commit per PR. Use a merge commit when the team wants the branch's commits kept.

---

## Protecting the default branch

GitHub enforces the flow with rules on the branch, so a change can't reach `main` without the reviews and checks the team requires:

- **Branch protection rules** apply to branches matching a pattern such as `main`.
- **Rulesets** are the newer mechanism. They cover branches and tags, and pushes in private and internal repositories. In an organization on GitHub Team or GitHub Enterprise, one ruleset can apply to many repositories, and on GitHub Enterprise a ruleset can run in evaluate mode before it's enforced.

Typical rules:

- Require a pull request before merging, with a minimum number of approvals.
- Require status checks, such as a test workflow, to pass.
- Block force pushes and branch deletion.
- Require conversations to be resolved before merging.

Rulesets can also run Copilot code review automatically on new pull requests and pushes ([Copilot Code Review and Review Instructions](../module-03-testing-documentation-and-github-com/06-copilot-code-review.md)).

---

## Choosing a branch size

Small pull requests are reviewed faster and more carefully than large ones. Aim for one concern per branch: a bug fix, a new endpoint, or a refactor, not all three. If a change grows, split it into a chain of branches, each merged on its own.

---

## Where Copilot fits

Copilot helps from the branch through review:

- In the editor, it suggests code and explains unfamiliar code while you work on the branch.
- In VS Code, it drafts the commit message.
- On GitHub.com, where the organization's **Copilot code review** policy allows it, it drafts the PR summary and reviews the PR. Where the organization's **Copilot in the cloud** policy covers the repository, it can also be assigned an issue, and then it writes the branch and the PR itself.
- In review, you stay responsible: a Copilot-authored change goes through the same required reviews and checks as any other.

The approval of the person who asked the cloud agent for a change doesn't count toward the resulting PR's required reviews.

---

## Summary

- The GitHub flow is branch, commit, pull request, review, merge, and delete the branch, repeated for every change.
- Work lives on short-lived branches, so `main` always holds releasable code.
- Merge commit, squash, and rebase differ in how the branch's commits appear on `main`.
- Branch protection rules and rulesets enforce reviews, status checks, and limits on force pushes.
- Copilot helps from branch to review, and its changes follow the same review and check rules as human ones.
