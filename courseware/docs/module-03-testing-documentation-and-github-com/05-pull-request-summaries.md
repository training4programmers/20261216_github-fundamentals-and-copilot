# Pull Request Summaries

Copilot writes a pull request description from the changes in the branch, so reviewers start from an account of what changed instead of a diff.

---

## Generating a summary

1. Push a branch and start a pull request (**Compare & pull request**).
2. In the header of the description field, choose the **Copilot** icon, then **Summary**.
3. Copilot inserts a description built from the pull request's changes.
4. Edit the text, then create the pull request.

The same icon works in the description editor of a pull request that already exists, so you can regenerate after more commits are pushed.

The summary usually contains a short overview paragraph and a list of changed files or areas with a sentence each. For a change that adds `GET /deadlines/upcoming` to the Court Docket Service, expect it to name the new route, the service and repository functions that find the deadlines, and the test file that covers it.

On Business and Enterprise, the **Copilot code review** policy governs pull request summaries as well as code review.

---

## Start from a blank description

Copilot doesn't read what's already in the description, so generate the summary into a blank field. A repository's pull request template (`.github/pull_request_template.md`) loads into a new description automatically.

Order the work like this:

1. Open the pull request and delete the template text that loads into the description.
2. Generate the summary.
3. Add the template's sections around it, or paste the summary into the template's summary section.

The Court Docket Service template has sections for the linked issue, a summary, tests, AI assistance, and a review checklist. The generated text goes in the summary section, and the author completes the rest.

---

## Reviewing the result

A summary describes the diff Copilot could see. It can't know why the change was made, so the author adds the reason and the linked issue.

Check each of these before creating the pull request:

- **Accuracy.** Every file and behavior the summary names exists in the diff, and nothing important is missing, such as a changed validation rule or a deleted file.
- **Intent.** Add the issue it resolves and why this approach was chosen.
- **Closing keyword.** Add a line such as `Fixes #31` so the issue closes on merge. Closing keywords link only when the pull request targets the default branch.
- **Testing.** State what was run. Copilot didn't run anything.
- **Scope.** Remove detail that restates the diff line by line; a reviewer reads the diff for that.

Example edit to a generated summary:

```markdown
Adds `GET /deadlines/upcoming`, which lists response deadlines due within the next N days.

Fixes #31

- `api/deadlines.py`: new route, `within_days` limited to 1 through 90.
- `services/docket_service.py`: computes the window from today and asks the repository for the deadlines.
- `repositories/deadlines.py`: selects deadlines on open matters in the window, sorted by due date.
- `tests/test_upcoming_deadlines.py`: covers the window edges and closed matters.

Why: paralegals asked for one list instead of opening each matter.

Tested: `.venv\Scripts\python -m pytest -q` passes.
```

---

## Summaries for reviewers

Reviewers on a large change can ask Copilot in the panel for a summary of a specific file or of the whole pull request, which doesn't change the description:

```text
Summarize what changed in services/docket_service.py in this pull request, and list anything that alters existing behavior.
```

The generated description and a panel summary both come from the pull request alone, so read the diff yourself before approving.

---

## When the summary is weak

These make a summary weak:

- **A large, mixed pull request.** The summary lists everything at the same weight. Split the pull request, or reorder the generated text so the main change comes first.
- **Generated files in the diff.** Lock files and formatted output crowd the summary. Mention them in one line and keep the rest of the description on the code a reviewer must read.

Write commit messages that state the purpose, since a message such as `fix stuff` tells a reviewer nothing, and write the purpose into the description yourself.

After a significant push, clear the field, regenerate, and re-apply your edits, because Copilot doesn't read them.

---

## Summary

- The Copilot icon in the description editor, then **Summary**, writes a description from the pull request's changes.
- Generate into a blank description, because Copilot doesn't read the text already there.
- Restore the template's sections around the summary afterward.
- Check accuracy, then add what Copilot can't know: intent, the closing keyword, and what was tested.
- Reviewers can ask for a summary of a file or the whole pull request without changing the description.
- The **Copilot code review** policy governs summaries on Business and Enterprise.
