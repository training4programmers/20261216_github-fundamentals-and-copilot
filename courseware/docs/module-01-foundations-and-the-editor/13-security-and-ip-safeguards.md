# Security and Intellectual Property Safeguards

GitHub puts four safeguards around Copilot output: the public-code filter, code referencing, filtering of common insecure patterns, and IP indemnity for Business and Enterprise. None of them replaces the checks in [Validating and Testing AI-Generated Output](12-validating-and-testing-ai-output.md).

---

## The public-code filter

Copilot can generate a suggestion that matches code in public GitHub repositories. The **Suggestions matching public code** setting (also called the duplicate detection filter) controls what happens:

- **Block:** Copilot doesn't return a suggestion that matches public code.
- **Allow:** Copilot returns it, and code referencing shows the match. In VS Code, a matching chat response ends with a notice that links to the matches, and an accepted inline suggestion that matches is logged in the code-references log in the Output panel.

The setting doesn't apply to the cloud agent. When the agent writes code that matches public code, its session log links to the match.

Matching compares a suggestion, together with the code around it, against an index of public code on GitHub, and acts on a match or near match of about 65 lexemes (150 characters on average) or more, so a shorter match can pass. A suggestion the filter lets through can still match code outside the index.

On Copilot Business and Enterprise, an administrator sets the filter for the organization or enterprise, and users can't change it. On individual plans, each user sets it.

### Code referencing

When matches are allowed, **code referencing** shows the repository and license of the matching public code, so you can decide whether to use the suggestion, change it, or reject it. A license that requires attribution, or the release of your own source under the same terms, may not fit your project. When a reference appears, read the license, and ask your legal contact when you can't tell whether it fits.

---

## Who owns the output

GitHub's terms state that GitHub doesn't claim ownership of Copilot's suggestions. Your use of them is governed by your Copilot agreement and by the licenses of any public code they copy:

- The output is yours to use in your project under the terms of your plan.
- That doesn't make it free of third-party rights. A suggestion that reproduces licensed code carries that code's license.
- As with any code you write on the job, your employment or contractor agreement decides whether you or your organization holds the rights, and whether an output can be owned at all depends on local law.

---

## IP indemnity

Copilot Business and Enterprise include intellectual property indemnity: if a third party claims that Copilot's unmodified output infringes their rights, GitHub defends the customer, subject to the agreement. Since April 3, 2026, the conditions don't require the public-code filter to be set to Block, and the filter stays available. Confirm the current conditions in your agreement and on Microsoft's [Customer Copyright Commitment Required Mitigations](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/customer-copyright-commitment) page, under GitHub offerings.

For the exam: GH-300 material says the indemnity applies only when **Suggestions matching public code** is set to Block.

---

## Filtering insecure patterns

Copilot also filters suggestions for common insecure coding patterns, such as hard-coded credentials, SQL built from user input, and path injection. The filter runs automatically, but insecure code still gets through, and a secure-looking suggestion can use a library in an unsafe way.

Pair it with your own tools:

- Linters and static analysis on every change, in the editor and in CI.
- Code scanning and secret scanning on the repository.
- Dependency checks, such as the course apps' `dependency-policy.toml` and its check script.
- Human review for security-sensitive paths.

---

## Secrets and personal data

Copilot suggestions can contain credential-shaped strings. They're usually placeholders, but one can also be reproduced from public code, and a secret in your working tree can be read as context. Never commit a secret that appears in a suggestion, and don't put real credentials where Copilot reads. Use environment variables and the project's configuration module.

```python
# DOCKETS_DATABASE_URL comes from the environment, not a literal in code
settings = Settings()
engine = make_engine(settings.database_url)
```

If a real secret was ever in a prompt, a file Copilot read, or a commit, treat it as exposed and rotate it.

---

## Content exclusion

Administrators can exclude files and repositories so Copilot doesn't read them for context. Content exclusion isn't a security boundary, and it doesn't replace access control. [Content Exclusions](../module-04-cli-customization-and-team-management/10-content-exclusions.md) covers how it is configured and where it applies.

---

## Summary

- The public-code filter blocks or allows suggestions that match public code, and on Business and Enterprise an administrator sets it.
- The filter doesn't apply to the cloud agent, whose session log links to any match.
- Code referencing shows the repository and license of an allowed match so you can decide what to do.
- GitHub doesn't claim ownership of suggestions, but a suggestion that reproduces licensed code carries that license.
- IP indemnity for Business and Enterprise covers unmodified output, subject to the agreement.
- Copilot filters only common insecure patterns, so keep linters, scanning, dependency checks, and review in place.
- Keep secrets out of code and context, and rotate any that were exposed.
- Administrators configure content exclusion, and it isn't a security boundary.
