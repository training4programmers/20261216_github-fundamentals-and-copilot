# Copilot Code Review and Review Instructions

Copilot can review a pull request: it reads the diff and the repository's instructions and leaves comments, with suggested changes where it has a fix.

---

## Requesting a review

Open the pull request, choose **Reviewers**, and select **Copilot**. Copilot reviews the change and posts a comment review with inline comments. Push more commits and re-request the review to get a new pass over the updated diff.

On Business and Enterprise, the **Copilot code review** policy decides whether **Copilot** appears under **Reviewers**. [Policies and Feature Availability](../module-04-cli-customization-and-team-management/11-policies-and-feature-availability.md) lists its other settings.

### Effort levels

When you request a review, you choose an effort level:

| Level | Use |
|---|---|
| Lite | Quick pass on small changes |
| Balanced | The default for routine pull requests |
| Max (preview) | Deeper analysis for risky or large changes |
| Adaptive (preview) | Copilot chooses the depth per change |

Higher effort takes longer and costs more.

---

## Automatic review

A review starts without a request when a ruleset or a user's own setting turns on automatic review:

- **A repository or organization ruleset** with the Copilot review rule turns on automatic review for matching branches. Its options are **Review new pushes** and **Review draft pull requests**.
- **A personal setting** turns it on for pull requests you open. It isn't available to managed users (Enterprise Managed Users), who rely on rulesets.

Use a ruleset for team-wide behavior, because it applies the same way to every author.

For the exam: GH-300 material says automatic review of your own pull requests is available only on Copilot Pro and Pro+.

---

## What steers the review

Copilot reads these files from the **head branch** (the pull request's branch), so changing them in a pull request affects that pull request's own review:

- `.github/copilot-instructions.md`: repository-wide guidance.
- `.github/instructions/*.instructions.md`: guidance for matching paths, set by `applyTo`.
- `AGENTS.md` at the repository root.
- `CLAUDE.md`, `GEMINI.md`, or `REVIEW.md`, where the repository has them.
- `.github/skills/`: skills whose descriptions match the work.

A path-specific file that applies to code review but not to the cloud agent uses `excludeAgent`:

```markdown
---
applyTo: "src/dockets/services/**"
excludeAgent: "cloud-agent"
---

Review rule functions in `deadline_rules.py` for these points:

- Each rule is a small pure function with no clock or database access.
- A change to a court-rule count has a test in `tests/test_deadline_rules.py`.
- New error responses follow ADR 0001.
```

`excludeAgent: "code-review"` does the reverse. Without `excludeAgent`, the file applies to both. Write review instructions as checkable rules, one point per line. Guidance such as "write clean code" gives Copilot nothing to check the diff against.

Copilot reads these files in full, with no character limit. Keep them short enough for a reviewer to read.

---

## Comments and suggested changes

A review contains:

- A summary comment of what Copilot looked at.
- Inline comments on lines or ranges, each with the concern.
- **Suggested changes** where the fix is small, which you apply with **Commit suggestion** or batch into one commit.

A repository administrator can limit the comments Copilot posts by severity in the repository's **Settings → Copilot → Code review**: all comments (the default), medium and high only, or high only.

Treat each comment as input from a reviewer who has read the diff and nothing else about your intent. Accept what is correct, reply to or resolve what isn't, and don't batch-apply suggestions without reading them. A suggestion that passes the tests can still change behavior, such as a count of calendar days where a court rule counts business days.

Copilot misses issues and sometimes flags correct code, so keep the human review that branch protection requires.

---

## Approvals are off by default

Copilot approvals are a setting, off by default, so Copilot only comments. When an administrator enables them, Copilot can approve a pull request that passes its review, and branch protection can count that approval. Leave it off if branch protection should count only a person's approval.

For the exam: GH-300 material says Copilot leaves only comment reviews, never approves a pull request, and doesn't count toward required approvals.

---

## Cost

Code review draws on **AI Credits** from the pooled allowance, and it also runs on GitHub Actions, so it uses **Actions minutes**. Higher effort levels use more of both. Automatic review on every push to every pull request multiplies the cost; scope the ruleset to the branches that need it.

---

## Review in the IDE

In VS Code, Copilot can review changes before the pull request exists. Select code and choose **Review** from the context menu, or start a review of uncommitted changes from the Source Control view. Comments appear inline in the editor. Reviewing uncommitted changes needs access to Copilot code review, so on Business and Enterprise it depends on the **Copilot code review** policy.

---

## Summary

- Request a review from **Reviewers → Copilot** at an effort level: Lite, Balanced (default), Max (preview), or Adaptive (preview).
- Re-request the review for a new pass after more commits.
- Rulesets, and a personal setting for non-managed users, start reviews automatically.
- Copilot reads the repository's instruction files and skills from the head branch, and `excludeAgent` keeps a path-specific file from code review or the cloud agent.
- Comments and suggested changes need a human to read them before applying. A repository setting can limit the comments Copilot posts by severity.
- Approvals are off by default, so Copilot comments only.
- Cost is AI Credits plus Actions minutes.
- The IDE can review selected code before the pull request, and uncommitted changes where the **Copilot code review** policy allows it.
