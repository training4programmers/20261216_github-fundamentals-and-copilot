# Copilot Plans and the Features in Each

Copilot is sold in individual and organizational plans, and a plan determines which features, models, and controls you have.

---

## The plans

| Plan | For |
|---|---|
| **Free** | Individuals trying Copilot with limited use |
| **Student** | Verified students |
| **Pro** | Individual developers |
| **Pro+** | Individuals who want more usage and more models |
| **Max** | Individuals with the heaviest use |
| **Business** | Organizations; $19 per user per month |
| **Enterprise** | Enterprises on GitHub Enterprise Cloud; $39 per user per month |

Prices and allowances change, so confirm them on the GitHub Copilot plans page before quoting them. Individual plans differ in usage allowances and in which models they include. People who sign in with a company account that is an Enterprise Managed User (EMU) get Copilot through an organization or enterprise plan, not an individual one.

Since 2026-10-28, eligible enterprises can also get **Copilot access**, included with GitHub Enterprise Cloud licenses or bought as **Copilot Standalone** at $10 per user per month. It has no included AI Credits, so usage is billed from the first request.

---

## AI Credits

Since 2026-06-01, Copilot bills by usage in **AI Credits**, at $0.01 per credit. Each request consumes credits according to the model and the amount of work, so a long agent session on a larger model costs more than a short chat answer.

For the exam: GH-300 material describes plan allowances in premium requests, the unit AI Credits replaced on 2026-06-01.

For organizations:

- **Business** includes 1,900 AI Credits per user per month, and **Enterprise** includes 3,900.
- The allowance is **pooled** across the organization, so a heavy user draws on credits that lighter users didn't spend.
- Usage beyond the pooled allowance is billed when paid usage is on, which is the default. An administrator can turn the paid-usage policy off to cap spending at the allowance.
- Code review, and cloud agent work started from an issue or a pull request comment, also use GitHub Actions minutes. Cloud agent sessions that run in a cloud sandbox are billed for the sandbox.

Inline suggestions and next edit suggestions aren't billed in AI Credits and stay unlimited on paid plans. Chat, agent work, the CLI, and the cloud agent use credits, and larger models use more. The model picker offers specific models and **Auto**, which picks one model per request. Where the account has a Copilot Fusion tier, **Copilot Fusion** takes Auto's place: it chooses one model or orchestrates several for a task, and uses more credits. Business administrators choose which models their users see. Preview models start disabled, and an administrator enables each one under **Models**.

---

## What Business and Enterprise add

Both organizational plans add controls an individual plan lacks:

- **Policy management.** Administrators enable or disable features and clients, such as Copilot Chat in the IDE, Copilot in the cloud, Copilot code review, the Copilot CLI, the GitHub Copilot app, and Model Context Protocol (MCP) servers. An enterprise setting of enabled or disabled can't be overridden by an organization below it.
- **Content exclusion.** Administrators list files and paths that Copilot must not read, so Copilot offers no inline suggestions in them and doesn't use their content as context for suggestions or chat. It isn't a security boundary.
- **Audit logs.** Copilot administrative and agent activity is recorded, searchable with `action:copilot`. Prompts aren't logged.
- **Public-code filter for every member.** An administrator sets whether suggestions that match public code are blocked, and members can't change it. On an individual plan, each user sets this in their own Copilot settings.
- **IP indemnity.** GitHub defends customers against intellectual property claims over Copilot's unmodified output, subject to the agreement ([Security and Intellectual Property Safeguards](13-security-and-ip-safeguards.md)).
- **No training on your data.** Business and Enterprise prompts and suggestions aren't used to train models.

Enterprise adds the larger credit allowance and priority access to premium models. Enterprise-level policies come from the enterprise account and also govern the Business seats it assigns.

---

## Feature availability

Within a plan, a feature may still be off because a policy disables it. A feature in preview is opt-in. The **Default policy for new features and clients**, generally available since 2026-10-22, lets an administrator decide whether future released features and clients start enabled or disabled. When a feature in this course isn't on your screen, check the policy first. The labs mark the tasks that depend on one.

| Feature | Controlled by |
|---|---|
| Copilot in the IDE (inline suggestions, chat) | Inline suggestions come with the seat; chat needs the **Copilot Chat in the IDE** policy. Required for this course |
| Agent mode in VS Code | The agent mode policy on the organization's **Policies** page (enterprise: **AI controls**). On managed devices, also VS Code's `ChatAgentMode` device policy |
| MCP servers | The **MCP servers in Copilot** policy, off unless an administrator enables it or the enterprise's default policy for new features and clients turns it on |
| Copilot CLI | The **Copilot CLI** policy |
| GitHub Copilot app | The **GitHub Copilot app** policy, on by default |
| Chat on GitHub.com and in GitHub Mobile, and the cloud agent | The **Copilot in the cloud** policy, on by default for licensed members. An administrator can turn it off or limit it to selected repositories |
| Code review and pull request summaries | The **Copilot code review** policy |

---

## Spark

Spark, GitHub's tool for building small apps from natural-language descriptions, has been retired. It accepted no new apps after 2026-08-04.

For the exam: the GH-300 study guide still lists Spark among Copilot's features.

---

## Summary

- Plans are Free, Student, Pro, Pro+, Max, Business ($19 per user per month), and Enterprise ($39 per user per month).
- Billing is usage-based in AI Credits (1 credit is $0.01) since 2026-06-01.
- Business includes 1,900 credits per user and Enterprise 3,900, pooled across the organization.
- Inline suggestions and next edit suggestions use no AI Credits.
- Paid usage beyond the allowance is on by default, and an administrator can turn it off.
- Business and Enterprise add policy management (including an organization-wide public-code filter), content exclusion, audit logs, and IP indemnity.
- Policies decide which features a seat can use, so check them first when a feature is missing.
- Spark is retired, though GH-300 still lists it.
