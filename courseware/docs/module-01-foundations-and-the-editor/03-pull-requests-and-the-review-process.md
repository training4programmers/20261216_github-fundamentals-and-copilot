# Pull Requests and the Review Process

A pull request (PR) is where a change is described, discussed, checked, and approved before it merges.

---

## Anatomy of a pull request

A PR connects a **head** branch (your changes) to a **base** branch (usually `main`). Its page has these parts:

- **Title and description.** The description says what changed, why, and how to verify it. It can link issues.
- **Conversation.** The discussion thread, plus events such as pushes, reviews, and check results.
- **Commits.** The branch's commits, each viewable on its own.
- **Checks.** Results from workflows and other status checks.
- **Files changed.** The diff, where reviewers comment on lines.

A reviewer reads the description first, then the diff, with the tests and checks as evidence.

---

## Drafts and reviewers

Open a **draft pull request** when the work isn't ready for review. A draft can't be merged, and it doesn't request review from code owners. Mark it **Ready for review** when it is complete.

To ask for review, add people or teams under **Reviewers**. A `CODEOWNERS` file in the repository can request owners automatically for the paths a PR touches. GitHub doesn't let a PR's author approve it, so the approving review has to come from another account with write access.

On GitHub.com, Copilot can also be added as a reviewer where the organization's **Copilot code review** policy allows it ([Copilot Code Review and Review Instructions](../module-03-testing-documentation-and-github-com/06-copilot-code-review.md)).

---

## Reviewing a change

On the **Files changed** tab, a reviewer can:

- Comment on a line or a range of lines.
- Start a review, collect several comments, and submit them together.
- Propose a **suggested change**: a code block the author can apply with one click, which becomes a commit on the branch.

A suggested change uses a `suggestion` fence inside a comment:

````markdown
```suggestion
    def list_entries(
        self, matter_id: str, entry_type: EntryType | None = None
    ) -> list[DocketEntry]:
        """The matter's entries in filing order, only those of `entry_type` when it is given."""
```
````

Submitting a review takes one of three forms:

| Review type | Meaning |
|---|---|
| Comment | Feedback with no verdict |
| Approve | The change is acceptable to merge |
| Request changes | The reviewer expects changes; a protected branch can block the merge until they are addressed or dismissed |

Authors reply to each comment, push fixes, and mark conversations resolved. Reviewers re-review after new commits.

---

## Required reviews and checks

A protected branch or ruleset can require a number of approving reviews, review from code owners, and passing status checks before the merge button is enabled. A stale approval can be dismissed automatically when new commits arrive, so the approval covers the code that merges.

Status checks usually come from **GitHub Actions** workflows. A workflow file in `.github/workflows/` runs on events such as `pull_request`:

```yaml
name: ci
on:
  pull_request:
  push:
    branches: [main]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7.0.1
      - uses: actions/setup-python@v7.1.0
        with:
          python-version: "3.11"
      - run: python -m pip install -r requirements.txt
      - run: python -m pytest -q
```

Each job appears as a check on the PR, green, red, or pending. When a repository requires a check, a failing one blocks the merge. A change authored by the Copilot cloud agent waits for a person to select **Approve and run workflows** before its checks run.

---

## The pull request template

A template pre-fills every new PR description so authors answer the same questions. Place it at `.github/pull_request_template.md`:

```markdown
## What changed

## Why

## How to verify

- [ ] Tests added or updated
- [ ] `ruff check` and `pytest` pass
- [ ] Docs and CHANGELOG updated if behavior changed
```

Checklists in the template turn the team's review standards into prompts for the author. Copilot's PR summary starts from a blank description and ignores existing text, so generate the summary first and add the template sections around it, or write the template sections and paste the summary into one of them.

---

## Merging

When the required reviews and checks are satisfied, the PR can merge using one of the options the repository allows. The linked issues close if the PR used a closing keyword and targets the default branch (see [Issues and Linking Work Items](04-issues-and-linking-work-items.md)). Delete the head branch afterwards.

---

## Summary

- A PR joins a head branch to a base branch and carries the description, discussion, diff, and checks.
- Draft PRs signal work in progress and can't be merged until marked ready.
- Reviewers other than the author comment, propose suggested changes, and then approve or request changes.
- Branch protection and rulesets can require approvals, code owner review, and passing status checks.
- GitHub Actions workflows supply the checks.
- `.github/pull_request_template.md` standardizes descriptions.
