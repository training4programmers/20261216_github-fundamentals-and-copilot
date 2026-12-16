# Privacy Settings and Data Retention

What Copilot does with prompts, code, and suggestions depends on the surface you use it from, the plan, and settings that either the developer or an administrator controls.

---

## What Copilot sends

A request to Copilot carries the prompt plus context gathered by the client: the current file, nearby code, files you reference, instructions, and tool results. The service builds the final prompt, sends it to the model, filters the response, and returns it. Code and prompts travel over encrypted connections to GitHub-hosted or contracted model endpoints.

---

## Retention by surface

| Surface | Prompts and suggestions |
|---|---|
| Inline suggestions and next edit suggestions in the IDE | Not retained by default |
| Copilot Chat in the IDE | Not retained by default |
| The Copilot CLI and the GitHub Copilot app | Not retained by default |
| Copilot on GitHub.com and in GitHub Mobile | Kept for the life of the account |

These are the terms for Business and Enterprise plans in the [Copilot Trust Center](https://copilot.github.trust.page). Check it for the current terms before quoting a retention period in a policy or contract.

Some models fall outside GitHub's data retention agreement, and their provider keeps prompts and outputs for its safety classifiers. On Business and Enterprise, each of those models stays off until an administrator enables it under **Models**.

Where an administrator sets the **Store local sessions in the Cloud** policy to at least "View from cloud", CLI and Copilot app sessions also sync to GitHub. Otherwise they stay on the developer's machine. The CLI keeps each session there, unencrypted, under `~/.copilot/session-state/` until it's deleted.

For the exam: GH-300 material says prompts and suggestions on GitHub.com and in GitHub Mobile are kept for up to 28 days.

Retention is separate from content you create in GitHub. A conversation in a pull request and a Copilot Space follow the access rules of the place they live.

---

## Training

For Copilot Business and Enterprise, GitHub doesn't use prompts, suggestions, or the code in your repositories to train models. This is a contractual commitment for those plans. On individual plans, GitHub can use interaction data to train models unless the user opts out in their Copilot settings; its 2026-03-25 announcement names Free, Pro, and Pro+.

---

## The public-code setting

Copilot's models were trained partly on public code, and a suggestion can match public code. The setting **Suggestions matching public code** takes two values:

- **Block:** Copilot discards a suggestion that matches public code, so code under a license nobody has checked doesn't reach the project. Set it to Block unless your developers check the license of each match.
- **Allow:** matching suggestions can appear.

Administrators set it for an organization or enterprise; for individual accounts, the user sets it. When a suggestion is blocked, the editor shows nothing or a different suggestion. [Security and Intellectual Property Safeguards](../module-01-foundations-and-the-editor/13-security-and-ip-safeguards.md) covers the filter, code referencing, and output ownership.

---

## Telemetry

The IDE extensions send usage telemetry: whether a suggestion was shown, accepted, or dismissed, latency, and errors. VS Code's `telemetry.telemetryLevel` setting governs the editor's telemetry. Turning IDE telemetry off also removes a developer's IDE activity from a seat's `last_activity_at` and from the detailed usage metrics. Telemetry doesn't include the content of the code you accepted, but suggestion acceptance counts feed the usage metrics that administrators see ([Audit Logs and Usage Reporting](12-audit-logs-and-usage-reporting.md)).

---

## Accounts and sign-in

Copilot Business and Enterprise seats belong to an organization or enterprise, and the developer signs in to VS Code with the account that holds the seat. A developer signed in with a personal account on a personal plan is under that plan's data terms, not the organization's. Check the signed-in account in the VS Code Accounts menu when a policy, exclusion, or retention rule doesn't seem to apply.

---

## Who controls what

| Control | Developer | Administrator |
|---|---|---|
| Turn Copilot on or off for a language | `github.copilot.enable` in VS Code | Not centrally; policies cover features, not languages |
| Turn next edit suggestions on | `github.copilot.nextEditSuggestions.enabled` | The `CopilotNextEditSuggestions` VS Code device policy (Group Policy or device management) can disable it |
| Public-code matching | Personal account only | Organization or enterprise policy on Business and Enterprise |
| Which Copilot features are available | No | Organization policies and enterprise AI controls ([Organization Policies and Feature Availability](11-policies-and-feature-availability.md)) |
| Which files Copilot may read | No | Content exclusions ([Content Exclusions](10-content-exclusions.md)) |
| Which models appear | Picks among those enabled | Organization **Models** settings |
| Which MCP servers load | Configures within policy | **MCP servers in Copilot** policy, managed settings |
| Whether CLI and Copilot app sessions are stored on GitHub | No | **Store local sessions in the Cloud** policy (unconfigured keeps sessions local) |

A secret typed into chat is part of the prompt, even where retention is zero, so keep credentials out of prompts and out of files that are open while you work.

---

## Summary

- On Business and Enterprise, the IDE, the Copilot CLI, and the Copilot app don't retain prompts and suggestions by default.
- Copilot on GitHub.com and in GitHub Mobile keeps them for the life of the account.
- The **Store local sessions in the Cloud** policy decides whether CLI and Copilot app sessions also sync to GitHub.
- Business and Enterprise data isn't used to train models.
- Set suggestions matching public code to Block unless developers check the license of each match.
- Telemetry covers usage events; without it, IDE activity is missing from seat activity and from the detailed IDE metrics.
- Developers control editor settings. Administrators control feature policies, exclusions, models, session storage, and the public-code setting.
- The Copilot Trust Center is the reference for current data-handling terms.
