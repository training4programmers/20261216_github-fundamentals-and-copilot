# Data Handling and the Limits of Large Language Models

Using Copilot sends code and prompts to a GitHub service, and the answers come from large language models (LLMs).

---

## What happens to your data

Retention depends on the surface. These are the defaults on Copilot Business and Enterprise:

| Surface | Prompts and suggestions |
|---|---|
| Code completions and chat in the IDE, the Copilot CLI, the GitHub Copilot app | Not retained by default |
| Copilot on GitHub.com and in GitHub Mobile | Kept for the life of the account |

Where an administrator sets the **Store local sessions in the Cloud** policy to at least "View from cloud", CLI and app sessions also sync to GitHub. Otherwise they stay on your machine.

For the exam: GH-300 material says prompts and suggestions on GitHub.com and in GitHub Mobile are kept for up to 28 days.

Audit logs record administrative and agent activity, not prompts, and are kept for 180 days.

---

## Training

GitHub doesn't use Copilot Business or Enterprise prompts, suggestions, or the code you send as context to train its models. On individual plans, interaction data can be used for training unless the user opts out in their Copilot settings; GitHub's 2026-03-25 announcement names Free, Pro, and Pro+. An organization that must guarantee this for everyone uses an organizational plan.

---

## Reading the commitments

The authoritative statements are in the [GitHub Copilot Trust Center](https://copilot.github.trust.page) and in GitHub's documentation on Copilot privacy and data handling. They cover:

- what is collected on each surface and for how long;
- how prompts and suggestions are used.

Answer compliance questions from those pages and your organization's agreement with GitHub. The current IP indemnity conditions are on Microsoft's [Customer Copyright Commitment Required Mitigations](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/customer-copyright-commitment) page, under GitHub offerings.

Administrators control what Copilot may read. Content exclusion removes files from context, and [organization policies](../module-04-cli-customization-and-team-management/11-policies-and-feature-availability.md) control which features can send data at all. Content exclusion isn't a security boundary, so keep secrets out of the repository regardless.

---

## The limits of LLMs

**Hallucination.** The model can produce a function that doesn't exist, an option a library doesn't have, or a confident but wrong explanation. It doesn't check its claims, and outside agent mode nothing runs the code to test them.

```python
# A plausible but invented call: the Docket service has no such function.
deadline = rules.next_business_day_with_holidays(served_on, court)
```

Verify unfamiliar names against the code or documentation, and run the tests.

**Non-determinism.** The same prompt can give different answers on different attempts. Don't expect a response to repeat, and judge each output against your requirements and tests.

**Knowledge cutoff.** Training data stops at a date, so the model can recommend a deprecated API or not know a recent release. Current information has to come from your project's code, attached documentation, or a tool that reads it.

**Context window.** Each request holds a limited amount of text. In a long conversation or a large repository, earlier or distant content is dropped or summarized, and the model can lose a constraint you stated earlier. Short, focused requests with the right files attached work better than long ones.

For the exam: GH-300 material gives Copilot Chat a context window of 4k tokens.

**Bias toward common patterns.** The model favors common libraries and idioms, which may not match your project's conventions or a domain rule. Instructions files and examples from your own code steer it toward your conventions.

**No understanding of intent.** Unless the prompt states the business rule, the model doesn't know it. A deadline calculation can look right and still encode the wrong court rule.

---

## Working with the limits

- Give specific context: the files, the rule, and an example.
- Run and review generated code before you keep it.
- Ask for the reasoning or an explanation, then verify it.
- Keep generated tests as part of the change and run them.
- When an answer misses a file or a rule, name it in a follow-up. If two or three follow-ups don't move the result, start a new chat with the missing file or rule attached ([Iterating on a Response](../module-02-prompt-engineering-and-context/04-iterating-on-a-response.md)).

---

## Summary

- On Business and Enterprise, the IDE, the CLI, and the Copilot app don't retain prompts and suggestions by default.
- Copilot on GitHub.com and in GitHub Mobile keeps them for the life of the account.
- Business and Enterprise data isn't used to train models, and the Trust Center is the source for details.
- LLMs hallucinate, vary between runs, have a knowledge cutoff, and have a limited context window.
- Models lean toward common patterns and don't know your rules unless you state them.
- Precise context, review, and tests are how you manage these limits.
