# Explaining, Refactoring, and Debugging Existing Code

Copilot can explain, refactor, debug, and modernize code you didn't write. Run the tests before you keep any change Copilot makes. [Demo 01](../../demos/01-up-and-running/) refactors and debugs the Court Docket Service, and [Activity 01](../../activities/01-explore-and-extend-the-service/) practices explaining and debugging on the Case Law Research Service.

---

## Explaining unfamiliar code

Ask is the right tool for a first read of a codebase. Attach the code and ask a specific question.

```text
Explain how src/dockets/services/docket_service.py records an entry and where the deadline is computed. List the files involved.
```

A good question names a behavior to trace rather than asking about the whole project. Useful forms include:

- "What calls this function, and what do they pass?"
- "What happens, step by step, when this endpoint receives a request with an unknown court?"
- "Which tests cover this module?"

### Verify the answer

Copilot can cite the wrong file or misread a line, so check an explanation before you rely on it. Expand the **Completed *n* steps** line to see which files Copilot read, then open the files and lines it cites.

1. Check that each cited file and function exists.
2. Read the lines and confirm they do what the answer says.
3. Run the code with a known input, or a test, when the explanation concerns behavior.
4. Compare the answer with `docs/ARCHITECTURE.md` and the decision records; a mismatch means one of them is out of date or the answer is wrong.

---

## Refactoring in small steps

Refactoring changes structure without changing behavior, and tests are what show that behavior held. Work in steps small enough to review.

1. Run the tests and confirm they pass.
2. Select the code to change, press **Ctrl+I**, and describe one refactoring.
3. Review the diff and choose **Keep** or **Undo**.
4. Run the tests again.
5. Repeat.

```text
Extract the weekend check into a helper named is_weekend, and keep the behavior and the public function signature unchanged.
```

Good refactoring prompts state what must stay the same, such as the signature, behavior, and layer boundaries. Avoid asking for "cleanup" without a target, because the result is a large diff that mixes changes.

Watch for these:

- A change that alters behavior, such as a different rounding, a new default, or a changed error code.
- Edits to tests to make them pass.
- Code that moves business rules into the API layer or queries into a service, which violates the project's layering.
- Renames that miss a usage in another file (NES and a test run help catch them).

For work across files, ask Plan for the sequence first, or use Agent with the test command as its check ([Agent Mode for Multi-Step Tasks](17-agent-mode-for-multi-step-tasks.md)).

---

## Debugging

Debugging with Copilot works best when you give it the evidence and ask for a diagnosis before a fix.

1. **Reproduce.** Run the failing test or request and keep the full output.
2. **Give both halves.** Provide the failure (traceback, assertion message, or the unexpected response) and the code under suspicion, as an attached file or `#selection`.
3. **Ask for the cause first.** Request an explanation of why it fails and what to check, not a patch.
4. **Check the diagnosis.** Confirm it against the code or with a print or a breakpoint.
5. **Then ask for the fix**, and ask for a regression test that fails before the fix and passes after it.

```text
This test fails with the assertion shown below. Using src/dockets/services/deadline_rules.py, explain what in the code could produce this result. Don't change anything yet.

AssertionError: assert datetime.date(2027, 1, 1) == datetime.date(2027, 1, 4)
```

A patch applied before you understand the failure can hide it, and Agent builds its change on whatever explanation you give it, right or wrong. In Ask, which edits nothing, you can ask for the cause and the smallest fix together, but check the cause against the code before you apply anything.

If the first answer doesn't fit, add evidence instead of resending the prompt: another failing input, the log line, or the commit where it began to fail.

---

## Legacy modernization

Copilot can upgrade code to a newer API or language version, or translate it to another language. Examples include moving off a deprecated library call, adopting current syntax, or porting a module.

- **Start with tests.** If the legacy code has none, have Copilot help write characterization tests that record what it does now, and review them against what it should do. Then change the code.
- **Go in slices.** Upgrade one module or pattern at a time, running the tests between slices.
- **Check the target version.** Models know older APIs better than newer ones, so confirm each call against the library's documentation for the version you use.
- **Keep to the project's standards.** A translated or upgraded module still follows the layers and decision records.

```text
Update src/legacy/report.py to use pathlib instead of os.path. Keep behavior identical and list every call you changed.
```

---

## Summary

- Use Ask to explain code. Name a behavior to trace, then verify each cited file and line.
- Refactor with inline chat in small steps, running the tests after each, and state what must not change.
- Debug by giving Copilot the failure and the code, and ask for the cause before the fix.
- Ask for a regression test that fails before the fix and passes after it.
- Modernize legacy code in slices, running the tests between slices, and check each call against current documentation.
- Reject changes that edit tests to pass, change behavior, or break the project's layering.
