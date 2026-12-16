# Iterating on a Response

[Demo 02](../../demos/02-structured-prompts/) and [Activity 02](../../activities/02-build-a-feature-with-structured-prompts/) both correct a first response with follow-ups that name what is missing or quote the failing test.

---

## Read before accepting

Review Copilot's output as you would a colleague's pull request. Before you accept a suggestion, keep an edit, or apply a code block:

- Read the whole change, not only the part you asked about. Extra edits in other functions are common.
- Check names, imports, and calls against the project. A confident reference to a function that doesn't exist is a hallucination.
- Compare the behavior with the rule. If the rule is documented (an ADR, a docstring, a requirement), check the code against that text.
- Look for what is missing: error handling, the empty case, the boundary.
- Run the tests before you accept the change, even when Copilot reports that they pass.

Inline suggestions are easy to accept without reading. When only the start of one is right, accept a word at a time with **Ctrl+Right**.

---

## Specific follow-ups

Name the problem, the code, and the expected behavior in a follow-up, because a reply such as "that's wrong" leaves Copilot to guess what to change.

| Weak | Specific |
|---|---|
| This doesn't work | The new route returns 200 for an unknown matter; it should return 404 `matter_not_found` like the other matter routes |
| Make it cleaner | Move the date comparison out of the route into `deadline_rules.py` as a pure function |
| Try again | Keep the structure, but use the injected clock instead of `date.today()` |

```text
list_overdue runs a separate query for each deadline's entry. Keep the function's signature and result, and load the matter's overdue deadlines with their entries in a single query.
```

State what to keep as well as what to change, so a correct part of the answer isn't rewritten.

---

## Feed back failures and errors

Paste the failing output with the instruction, so Copilot works from the evidence:

```text
This test fails after your change. Fix the code, not the test, unless the test contradicts the deadline rules in docs/ARCHITECTURE.md.

FAILED tests/test_deadline_rules.py::test_a_saturday_result_moves_to_monday - assert datetime.date(2026, 4, 18) == datetime.date(2026, 4, 20)
```

Include the assertion line, the traceback frame in your code, and the command that produced it. A stack trace alone invites a fix for the symptom, so also say what the correct behavior is.

Say which side is wrong when you know. Copilot may change a test to match the code if you don't, which turns a real failure into a passing test of the wrong behavior (see [Edge Cases and Coverage](../module-03-testing-documentation-and-github-com/02-edge-cases-and-coverage.md)).

---

## Steer or restart

Steering with follow-ups works when the response is mostly right. Restart when:

- two or three follow-ups haven't moved the result toward what you want;
- the chat now contains conflicting instructions;
- the first response took a design direction you don't want, and the later turns build on it;
- the chat is long enough that earlier constraints are being dropped (see [Supplying and Managing Context](03-supplying-and-managing-context.md)).

To restart, open a new chat and write a prompt that includes what you learned: the constraint the first attempt missed, the approach to avoid, and the files to use. Do not paste the whole previous chat. `/fork` copies the chat and its history so you can try another direction and keep the original conversation. It doesn't copy the files, so an Agent run in the fork edits the same workspace.

```text
Add GET /matters/{matter_id}/overdue. Use DocketService and the deadlines repository; the route holds no logic. Compare against today's date from the injected clock. A previous attempt put the comparison in the route handler, which docs/ARCHITECTURE.md assigns to the services layer.
```

---

## Undo changes

Copilot's file edits can be undone several ways, but commands it ran in the terminal can't. Know the options before running a larger request:

- Inline chat shows a diff with **Keep** and **Undo**. Undo drops the change without touching the file.
- In Agent, edits are saved to the files as pending changes and listed in the chat, where each can be kept or undone. **Restore Checkpoint** on an earlier request returns the files and the chat to that point. It doesn't reverse terminal commands.
- Editor undo (**Ctrl+Z**) reverses accepted suggestions.
- Commit or stash before a large agent run, so version control can discard the whole result.

Labs in this course don't use git, so rely on **Keep** and **Undo**, editor undo, and keeping the original text of anything you can't afford to lose.

---

## Give feedback

The thumbs-up and thumbs-down controls on a chat response send feedback to GitHub. A rating doesn't change the current conversation, so follow it with a corrected prompt. Report offensive or unsafe output, or apparent personal data, to GitHub at copilot-safety@github.com and through your organization's own process (see [Ethical and Responsible Use](../module-01-foundations-and-the-editor/11-ethical-and-responsible-use.md)).

---

## Summary

- Read every change, check names and behavior against the project's rules, and run the tests before accepting.
- Name the problem, the file or function, and the correct behavior in a follow-up, and say what to keep.
- Paste failing output with the instruction, and say whether the code or the test is wrong.
- Steer when the response is mostly right. Restart in a fresh chat, carrying forward what you learned, when follow-ups stall or the chat has grown stale.
- Use **Keep** and **Undo**, editor undo, and Restore Checkpoint to reverse changes, with version control as a backstop where you have it.
- Feedback on a response goes to GitHub and doesn't change the current chat.
