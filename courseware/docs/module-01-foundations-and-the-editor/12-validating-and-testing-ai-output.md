# Validating and Testing AI-Generated Output

Accept a change from Copilot, whether a suggestion, a chat answer, or an agent session, only after you've read it, run it, tested it, and reviewed it. [Activity 01](../../activities/01-explore-and-extend-the-service/), [Activity 02](../../activities/02-build-a-feature-with-structured-prompts/), and [Activity 03](../../activities/03-test-the-service-with-pytest/) apply these checks to the Case Law Research Service.

![Flow from Copilot output through read, run, test, and review checks to accept or reject](../../diagrams/png/01-validate-before-accepting.png)

*Figure: Copilot output (a suggestion, a chat answer, or an agent change) passes four checks in order (read, run, test, review) before you accept it. When a check fails, reject the change, or give Copilot the failure and ask for the cause first.*

---

## Read it

Read the change before you run anything.

- Can you explain every line? If not, ask Copilot to explain the unfamiliar part, then verify the explanation against the documentation.
- Does it do what you asked, and only that? Agent sessions and multi-file edits often touch more than the request needed.
- Are the names real? Check each imported module, function, and parameter against the codebase or the library's documentation.

```python
from dockets.services.deadlines import business_days   # no such module in the project
```

---

## Run it

- **It compiles and lints.** Run the project's linter and formatter to catch what reading missed. In the course apps that is Ruff.
- **It starts.** Start the service and call the endpoint you changed.
- **No invented dependencies.** A new entry in `requirements.txt` or an import of a package the project doesn't use needs a reason. Check the package exists, is maintained, and is allowed by the project's dependency policy. Models can suggest package names that don't exist, and a name that does exist may belong to someone else.

```powershell
.venv\Scripts\python -m fastapi dev src/dockets/main.py
```

---

## Test it

The existing tests cover only the behavior they were written for, so new behavior needs new tests.

- **New behavior has new tests.** Write them, or have Copilot draft them and then read them as carefully as the code.
- **A test must fail without the change.** Run the new test against the old code. If it passes there too, it doesn't test the change.
- **Cover the edges.** Empty input, boundaries, error responses, and the cases the prompt didn't mention.
- **Don't let Copilot weaken tests to get green.** A loosened assertion, a skipped test, or a broadened `except` is a failed change.

```powershell
.venv\Scripts\python -m pytest -q
```

For the Docket Service, a new deadline rule gets tests for a weekday result, a Saturday and a Sunday roll-forward, and an entry type with no rule.

---

## Review it

Apply the review you would give a colleague's pull request.

| Question | Where to look |
|---|---|
| Does it follow the project's conventions and layers? | `docs/ARCHITECTURE.md` and the existing code around it |
| Does it respect the recorded decisions? | The architecture decision records in `docs/adr/` |
| Is it secure? | Input validation, authorization, injection, secrets, error messages that leak details |
| Is it maintainable? | Naming, size, duplication, comments that explain why |
| Is it licensed and sourced properly? | Code referencing notices, where matches are allowed; the project's dependency policy |

A project's instructions files tell Copilot about these conventions but don't guarantee it follows them, so check the result against the conventions yourself. [Repository and Path-Specific Custom Instructions](../module-04-cli-customization-and-team-management/05-custom-instructions.md) and [Custom Agents](../module-04-cli-customization-and-team-management/07-custom-agents.md) cover writing the instructions and an agent that reviews a change against the decision records.

You can also ask Copilot to review its own output, in a new request that names what to check.

```text
Review the selected change against docs/ARCHITECTURE.md and the ADRs. List any rule it breaks, with the file and line.
```

Copilot's review can miss problems and can report ones that aren't there, so check each finding before you act on it.

---

## The checklist

1. I can explain every line.
2. Every name, import, and dependency exists and is allowed.
3. Linter and formatter pass.
4. The service starts and the changed behavior works by hand.
5. Existing tests pass; new tests exist and fail without the change.
6. Edge cases and error paths are tested.
7. It follows the architecture and the decision records.
8. I reviewed it for security and for secrets or personal data in code, tests, and sample data.
9. I know what Copilot read and changed (agent sessions list the files).

If a step fails, give Copilot the failure (the traceback, the failing test, or the rule broken) and ask for the cause before the fix. Reject the change when you can't make it pass these checks.

---

## Summary

- Validate in four steps: read, run, test, review.
- Check that every API, import, and dependency exists and is permitted.
- New behavior needs new tests, and each must fail without the change.
- Never accept a change that makes tests pass by weakening them.
- Review against the project's architecture, decision records, and security expectations.
- Feed failures back to Copilot, and reject changes you can't validate.
