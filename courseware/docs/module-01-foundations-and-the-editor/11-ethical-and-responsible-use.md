# Ethical and Responsible Use

Using Copilot responsibly means applying the same professional standards to AI-assisted code that you apply to code you wrote yourself, and keeping sensitive information out of the tools you use.

---

## Microsoft's six principles

Microsoft frames responsible AI around six principles, and GH-300 uses them.

| Principle | In Copilot work |
|---|---|
| Fairness | Check sample data, validation rules, and generated text for assumptions that favor some users over others |
| Reliability and safety | Test and review before merging; don't ship code you haven't run, especially in security-sensitive or regulated paths |
| Privacy and security | Keep secrets, personal data, and customer data out of prompts; follow your organization's data policies |
| Inclusiveness | Prefer accessible output (labels, contrast, keyboard use) and wording that works for the whole audience |
| Transparency | Know and say where AI helped; follow your team's rules on disclosing AI-assisted changes |
| Accountability | The developer who accepts a change owns it, even when Copilot wrote the first draft |

### Fairness in practice

A generated fixture that holds only names from one region, or a validator that rejects valid names with apostrophes or hyphens, is a fairness defect in your product. Ask for varied sample data and review what comes back.

```text
Generate 10 fictional parties for the docket seed data, with names from a range of cultures and including hyphens, apostrophes, and non-ASCII letters.
```

### Transparency in practice

Teams differ on whether AI-assisted changes are labeled. Follow yours. Where a pull request template asks how the change was tested or what AI tools were used, answer it. Your review notes should say what you verified and, where your team asks for it, which parts Copilot drafted.

---

## The developer stays accountable

- You own a suggestion you accept: if it breaks production or violates a license, you answer for it in review and in an incident, the same as for code you typed.
- Reviewers apply the same standard to every change. A pull request that comes from an agent session still needs a human who can explain and defend it.
- Give work with legal, financial, safety, or compliance consequences a closer review than routine changes.

Copilot code review leaves comments. It approves a pull request only where an administrator has turned on Copilot approvals (off by default), and that approval then counts toward the required reviews. The approval of the person who asked the cloud agent for a pull request doesn't count toward that pull request's required reviews.

For the exam: GH-300 material says Copilot's review is advisory, so it never approves or rejects a pull request and doesn't count toward required approvals.

---

## What not to put in a prompt

A prompt and the files Copilot reads for context leave your machine for the service. Business and Enterprise plans have contractual protections and don't use your data to train models, but those protections don't make every kind of content appropriate to send.

Keep these out of prompts, pasted snippets, and files you attach:

- **Secrets:** passwords, API keys, tokens, private keys, connection strings.
- **Personal data:** names, email addresses, identifiers, or health and financial details of real people.
- **Real customer data:** production records, exports, and log lines that contain either of the above.
- **Confidential material** your organization hasn't approved for AI tools, such as unreleased product details or privileged documents.

Replace real values with synthetic ones before you ask.

```text
Explain why this request fails. The token is shown as <TOKEN>.

GET /reports/export  Authorization: Bearer <TOKEN>  -> 401
```

When Copilot reads a file in the open folder, it reads what is in it, including a `.env` file. Keep secrets out of the working tree, and ask an administrator about content exclusion for files that must stay out of Copilot's reach ([Content Exclusions](../module-04-cli-customization-and-team-management/10-content-exclusions.md)).

---

## Organization policy

Your organization decides which Copilot features are available and how. Administrators can turn features such as agent mode, Model Context Protocol (MCP) servers, the CLI, and the cloud agent on or off, set the public-code filter, and exclude files and repositories. An enterprise setting of enabled or disabled can't be overridden by an organization.

- Use the features your organization enables, and ask before working around a disabled one.
- Read your organization's acceptable-use guidance for AI tools, which may be stricter than what Copilot allows technically.
- Report offensive or unsafe output, code vulnerabilities, or apparent personal data to GitHub at `copilot-safety@github.com` and through your organization's own process. The thumbs-up and thumbs-down controls under a response send general feedback.

[Organization Policies and Feature Availability](../module-04-cli-customization-and-team-management/11-policies-and-feature-availability.md) covers the controls administrators have.

---

## Summary

- The six principles are fairness, reliability and safety, privacy and security, inclusiveness, transparency, and accountability.
- Each principle maps to a habit: review sample data and output, test before merging, protect data, write accessibly, disclose per team rules, and own what you accept.
- The developer who accepts a suggestion is accountable for it.
- Keep secrets, personal data, real customer data, and unapproved confidential material out of prompts and context.
- Use synthetic data when you need realistic examples.
- Organization policy sets what is available.
- Report offensive or unsafe output to GitHub at `copilot-safety@github.com` and through your organization's process.
