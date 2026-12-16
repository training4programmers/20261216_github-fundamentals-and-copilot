# Repositories, Branches, and Commits

A repository holds a project's files and their full history.

---

## Repositories and visibility

A repository on GitHub stores the files, the commit history, and the project's issues, pull requests, and settings. It belongs to a personal account or to an organization, and its visibility decides who can read it:

| Visibility | Who can read it |
|---|---|
| Public | Anyone on the internet |
| Private | Only people the owner grants access to |
| Internal | Members of the enterprise (available to organizations in an enterprise) |

Company repositories are usually private or internal. Copilot's access follows the same rules: it can answer questions about a repository only for people who can read it.

**Enterprise Managed Users (EMU).** When the company issues accounts through an identity provider, each account is a managed user. Managed users can create private and internal repositories in their enterprise, but no public content. They can read public repositories, but they can't be invited to a repository outside the enterprise, and they can't fork, star, comment, or open issues and pull requests there.

---

## Cloning

Cloning copies a repository, with its whole history, to your machine and links the copy to GitHub as a remote named `origin`:

```powershell
git clone https://github.com/example-org/dockets.git
```

```powershell
cd dockets
```

Check the connection and the current state:

```powershell
git remote -v
```

```powershell
git status
```

Cloning a repository you can't write to is fine for reading. To contribute, you push to a branch in the repository itself or to a fork.

---

## Branches

A branch is a movable pointer to a commit. The default branch, usually `main`, holds the code the team treats as the current, working version. Work happens on other branches so that `main` stays releasable:

```powershell
git switch -c filter-entries-by-type
```

```powershell
git branch
```

```text
// * filter-entries-by-type
//   main
```

Branch names describe the work, such as `add-court-holidays` or `add-court-filter`. Creating a branch is instant and costs nothing, so one branch per change is the norm. Copilot code review and the Copilot cloud agent both work from branches: the cloud agent creates its own `copilot/` branch for each task.

---

## Commits and history

A commit is a snapshot of the tracked files with an author, a timestamp, and a message. You stage the changes you want, then commit them:

```powershell
git add src tests
```

```powershell
git commit -m "Filter a matter's entries by type"
```

A good message states what changed and why in one line. Keep each commit to one change, so a reviewer can read it alone and you can revert it without losing other work. Copilot can draft a commit message from your staged changes in VS Code, and you edit it before committing.

Read history with:

```powershell
git log --oneline -5
```

```text
// 3f9c1ab Filter a matter's entries by type
// 8d2e07c Add the upcoming deadlines endpoint
// ...
```

Commits stay on your machine until you share them:

```powershell
git push -u origin filter-entries-by-type
```

---

## The README and Markdown

The `README.md` at a repository's root is shown on its home page. It tells a reader what the project does, how to set it up, and how to run its tests. Copilot reads it as context, so an accurate README improves its answers.

GitHub renders Markdown, a plain-text format, in READMEs, issues, pull requests, and comments:

````markdown
# Court Docket Service

Tracks matters and computes response deadlines.

## Run the tests

```powershell
.venv\Scripts\python -m pytest -q
```

- A bullet list
- A [link](https://docs.github.com)
- `inline code`, **bold**, and *italic*
````

Headings use `#`, lists use `-` or `1.`, fenced blocks use three backticks with a language name, and a table uses pipes. The same syntax works in the chat views of VS Code and on GitHub.com.

---

## .gitignore

A `.gitignore` file lists paths Git doesn't track: virtual environments, caches, local databases, and secrets:

```text
.venv/
__pycache__/
.pytest_cache/
.ruff_cache/
*.db
.env
```

Each line is a pattern, and a file already committed stays tracked until you remove it from the index. Keep `.env` and similar files out of the repository: a secret that reaches a commit remains in history after a later delete.

---

## Summary

- A repository is a project's files plus their history, and its visibility is public, private, or internal.
- Enterprise Managed Users can create only private and internal repositories, and they can read public repositories but not contribute to them.
- `git clone` copies a repository and sets `origin`.
- Branches hold in-progress work away from `main`.
- A commit is a snapshot with a message, and one change per commit keeps history reviewable.
- `README.md` and Markdown document the project and give Copilot context.
- `.gitignore` keeps generated files and secrets out of the repository.
