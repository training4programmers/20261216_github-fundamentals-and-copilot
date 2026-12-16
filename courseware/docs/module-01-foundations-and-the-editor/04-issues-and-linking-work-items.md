# Issues and Linking Work Items

Issues track bugs, features, and tasks in a repository, and links between issues and pull requests keep work traceable.

---

## Issues

An issue has a title, a description in Markdown, and metadata:

- **Labels** classify it (`bug`, `enhancement`, `documentation`) and can be filtered.
- **Assignees** are the people responsible. Where the organization's **Copilot in the cloud** policy covers the repository, Copilot can also be an assignee, which starts a cloud agent task.
- **Milestones** group issues toward a date or release.
- **Projects** place it on a board or table with other work.

Write an issue so that someone else can act on it: the observed behavior, the expected behavior, and the steps to reproduce.

```markdown
## Problem

`GET /matters/{matter_id}/entries?entry_type=motion` returns every entry in the matter, not only its motions.

## Expected

The response holds only the matter's motions, in filing order.

## Steps

1. Call `GET /matters/MAT-1001/entries?entry_type=motion`.
2. Compare the `entry_type` of each entry in the response.
```

---

## Issue templates

Templates give reporters a form to fill in. Put Markdown templates or YAML issue forms in `.github/ISSUE_TEMPLATE/`:

```yaml
name: Bug report
description: Report incorrect behavior
labels: [bug]
body:
  - type: textarea
    id: observed
    attributes:
      label: What happened
    validations:
      required: true
  - type: textarea
    id: expected
    attributes:
      label: What you expected
```

The cloud agent reads the issue body as its task description, so a consistent template also gives it the observed and expected behavior. In VS Code, the chat's **Add Context** button attaches an issue as context.

---

## Markdown that links work

GitHub Markdown has features for planning and cross-referencing:

````markdown
- [x] Write the failing test
- [ ] Add the `entry_type` filter
- [ ] Update the CHANGELOG

@reviewer-name, can you check the repository query?

Related to #123, and to example-org/dockets#45.
````

- **Task lists** (`- [ ]`) show progress on the issue and in lists.
- **Mentions** (`@name`, `@org/team`) notify people.
- **References** (`#123`) link to an issue or PR in the same repository; `owner/repo#123` links across repositories. GitHub shows the reference on the target as a backlink.

---

## Closing keywords

A PR can close an issue when it merges. Put a keyword and the issue reference in the PR description or a commit message:

```markdown
Fixes #123
```

The keywords are `close`, `closes`, `closed`, `fix`, `fixes`, `fixed`, `resolve`, `resolves`, and `resolved`. The link works only when the PR targets the repository's default branch. A PR against another branch references the issue but doesn't close it on merge. To close several issues, repeat the keyword for each: `Fixes #12, fixes #13`.

---

## Linking from the Development sidebar

Both an issue and a PR have a **Development** section in the sidebar:

- On an issue, it lists linked branches and PRs, and lets you create a branch for the issue.
- On a PR, it lets you link an issue manually without a keyword.

A manual link closes the issue when the PR merges, the same as a keyword. The cloud agent's PR links back to the issue it was assigned from.

---

## GitHub Projects

A project is a table or board that collects issues and PRs across repositories. Each item carries fields such as status, priority, and iteration, and views filter and group them. Workflows can move items automatically, for example to **Done** when a PR merges. Use a project to see a team's work as a whole while the issues remain in their repositories.

---

## Summary

- An issue records a problem or task with labels, assignees, and milestones.
- Issue templates in `.github/ISSUE_TEMPLATE/` standardize reports.
- Task lists, mentions, and `#123` references connect work in Markdown.
- Closing keywords (`close`, `closes`, `closed`, `fix`, `fixes`, `fixed`, `resolve`, `resolves`, `resolved`) close an issue only when the PR targets the default branch.
- The Development sidebar links PRs and branches to issues without keywords.
- GitHub Projects tracks items across repositories on boards and tables.
