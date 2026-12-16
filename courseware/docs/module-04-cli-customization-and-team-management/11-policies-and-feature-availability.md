# Organization Policies and Feature Availability

Administrators decide which Copilot features a developer can use, so a feature that works for one team can be off for another.

![How enterprise policy flows down to organizations, and what an organization can still change](../../diagrams/png/04-policy-inheritance.png)

*Figure: An enterprise policy set to enabled or disabled is final for every organization. Under "Let organizations decide", each organization sets its own value.*

---

## Where policies live

- **Organization:** **Settings → Copilot → Policies** for features and clients, and **Models** for the models developers may choose.
- **Enterprise:** **AI controls → Copilot → Features & clients**, with its own model settings.

Changes apply to members with a Copilot seat from the organization. A developer with seats from more than one organization in the enterprise gets the least restrictive setting for most features. The public-code policy and code review for members without a license follow the most restrictive one. Check every organization that assigned a seat.

---

## How enterprise and organization settings combine

An enterprise policy has three states:

- **Enabled:** the feature is on for every organization, and no organization can turn it off.
- **Disabled:** the feature is off for every organization, and no organization can turn it on.
- **Let organizations decide:** each organization sets the value for itself. A policy the enterprise hasn't configured follows the enterprise's **Default policy for new features and clients**.

When a feature is missing for a developer, check the enterprise first, then the organization.

---

## New features, preview features, and models

The **Default policy for new features and clients** (generally available since 2026-10-22) sets whether a newly released feature or client starts enabled or disabled. Choose disabled to review each addition before developers see it. Preview features stay opt-in: an administrator enables each one explicitly. A separate setting, **Default availability for released models**, controls whether new models appear. Preview models start disabled, and an administrator enables each one under **Models**.

---

## Policies this course depends on

| Feature | Policy or setting | Notes |
|---|---|---|
| Copilot in the IDE (inline suggestions, chat) | Inline suggestions come with the seat; chat needs **Copilot Chat in the IDE** | Required for the labs' required tasks |
| Agent mode | The agent mode policy on the organization's **Policies** page (enterprise: **AI controls**); on managed devices, also VS Code's `ChatAgentMode` device policy, which sets `chat.agent.enabled` | When off, Agent disappears; Ask and the deprecated Edit remain |
| Next edit suggestions | VS Code's `CopilotNextEditSuggestions` device policy | Can be turned off on managed devices |
| MCP servers | **MCP servers in Copilot** | Off unless an administrator enables it, or the enterprise's default policy for new features and clients turns it on. The Copilot CLI applies it too |
| Copilot CLI | **Copilot CLI** | Governs only the CLI |
| GitHub Copilot app | **GitHub Copilot app** | Its own policy since 2026-07-27, on by default |
| Chat on GitHub.com and in GitHub Mobile, and the cloud agent | **Copilot in the cloud** | One policy since 2026-10-28, on by default for licensed members. **Repository access** is under **Settings → Copilot → Cloud** (all repositories by default) |
| Code review and pull request summaries | **Copilot code review** | Automatic review comes from a user's settings (not for managed users) and from rulesets |
| Copilot Spaces | The organization that assigns the seat can turn Spaces off | Shared within the organization |
| Suggestions matching public code | Public-code policy | Set to Block |

Code review has its own policies:

- whether members without a Copilot license can use it;
- whether licensed members' reviews bill to the member or to the organization (the organization from 2026-12-30, unless an owner chose otherwise);
- whether only authorized users can trigger it;
- whether Copilot may approve a pull request (**Copilot approvals**, off by default).

---

## Paid usage

Copilot is billed in AI Credits (1 credit = $0.01). Business includes 1,900 credits per user and Enterprise 3,900, pooled across the organization. Paid usage beyond the allowance is on unless an administrator turns off the paid-usage policy. Code review, and cloud agent work started from an issue or a pull request comment, also use Actions minutes. Cloud agent sessions in a cloud sandbox are billed for the sandbox. Set a budget and review usage before enabling a credit-heavy feature widely. Credit spend appears in the organization's billing usage reports, and [Audit Logs and Usage Reporting](12-audit-logs-and-usage-reporting.md) covers adoption.

---

## Seat assignment

In the organization's **Settings → Copilot → Access**, an owner can give seats to everyone, to selected people, or to selected teams. Assigning by team keeps seats in step with membership.

The REST API does the same, using the endpoints under `/orgs/{org}/copilot/billing`. Listing seats works with the `read:org` scope that `gh` already has. Adding and removing seats need `manage_billing:copilot` (or `admin:org`), so run `gh auth refresh -s manage_billing:copilot` once first:

```powershell
# List seats
gh api /orgs/docket-org/copilot/billing/seats

# Add two users
gh api --method POST /orgs/docket-org/copilot/billing/selected_users `
  -f "selected_usernames[]=avery" -f "selected_usernames[]=jordan"

# Add a team
gh api --method POST /orgs/docket-org/copilot/billing/selected_teams `
  -f "selected_teams[]=litigation-engineering"

# Remove a user
gh api --method DELETE /orgs/docket-org/copilot/billing/selected_users `
  -f "selected_usernames[]=jordan"
```

With `Invoke-RestMethod`, use a classic token with the same scope. Removing a user ends the seat at the end of the billing cycle, not immediately. Seat management through the API suits scripted onboarding from an identity group.

---

## Summary

- Policies are set in organization **Settings → Copilot → Policies** and **Models**, and in the enterprise's **AI controls**.
- An enterprise setting of enabled or disabled can't be overridden by an organization. "Let organizations decide" leaves the choice to each organization.
- The default policy for new features and clients controls what newly released features do and decides policies the enterprise hasn't configured. Preview features stay opt-in.
- **Copilot Chat in the IDE**, the agent mode policy, **MCP servers in Copilot**, **Copilot CLI**, **GitHub Copilot app**, **Copilot in the cloud**, and **Copilot code review** are separate policies.
- Code review has its own policies for unlicensed members, billing, who can trigger it, and Copilot approvals.
- Paid usage beyond the credit allowance is on unless the paid-usage policy is off.
- Seats are assigned in the UI or with `/orgs/{org}/copilot/billing/seats`, `selected_users`, and `selected_teams`.
