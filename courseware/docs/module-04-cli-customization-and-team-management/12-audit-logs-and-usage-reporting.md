# Audit Logs and Usage Reporting

The audit log records who changed a Copilot setting or seat, and when. The usage metrics dashboards and API report how much people use Copilot.

---

## The audit log

The organization audit log (**Settings → Logs → Audit log**) records Copilot configuration changes and agent activity. Events are kept for 180 days; export or stream them if you need longer retention.

Filter with the search box or the API:

```text
action:copilot
```

```text
actor:Copilot
```

- `action:copilot` shows events in the Copilot category, such as seats being added or removed, policies changing, and content exclusion changes.
- `actor:Copilot` shows what the cloud agent did on repositories, such as pushing to a `copilot/` branch. The pull requests it opened hold the changes themselves.

Each entry also shows the setting's new value. The log doesn't record prompts, suggestions, or code a developer sent to Copilot.

```powershell
gh api "/orgs/docket-org/audit-log?phrase=action:copilot&per_page=50"
```

The endpoint needs an organization owner's token with the `read:audit_log` scope, and it's available to organizations on GitHub Enterprise Cloud.

---

## Usage metrics

The Copilot usage metrics dashboards (for an enterprise, **Insights → Copilot usage**) report adoption and activity across a time range. They need the **Copilot usage metrics** policy on, and data for a day appears within two full UTC days. Common measures:

- **Active and engaged users:** users with a seat who used Copilot in the period.
- **Suggestions and acceptances:** inline suggestions shown and accepted, by language and editor.
- **Chat and agent activity:** chat requests and agent sessions by surface. Read them by week to see how a feature is adopted.
- **Lines of code suggested and accepted.**

Detailed IDE figures come only from clients with telemetry on. Server-side data still counts active users whose telemetry is off.

---

## The metrics API

The REST API returns report files for scripting. The endpoints are under `/orgs/{org}/copilot/metrics/reports/`:

| Report | Path ending |
|---|---|
| Organization, one day | `organization-1-day` |
| Organization, latest 28 days | `organization-28-day/latest` |
| Per user, one day | `users-1-day` |
| Per user, latest 28 days | `users-28-day/latest` |

The 1-day reports take a `day=YYYY-MM-DD` query parameter. The API version is 2026-03-10, sent in a header:

```powershell
gh api /orgs/docket-org/copilot/metrics/reports/organization-28-day/latest `
  -H "X-GitHub-Api-Version: 2026-03-10"
```

```powershell
$headers = @{
  Authorization          = "Bearer $env:GITHUB_TOKEN"
  Accept                 = "application/vnd.github+json"
  "X-GitHub-Api-Version" = "2026-03-10"
}
Invoke-RestMethod -Headers $headers `
  -Uri "https://api.github.com/orgs/docket-org/copilot/metrics/reports/organization-28-day/latest"
```

The response holds download links for the report files, and the links expire. Like the dashboards, the API needs the **Copilot usage metrics** policy on, and the token needs the `read:org` scope or the **View Organization Copilot Metrics** permission. The older `/orgs/{org}/copilot/metrics` endpoint closed on 2026-04-02.

---

## Seat activity

`GET /orgs/{org}/copilot/billing/seats` returns each seat with its assignee, when it was created, and `last_activity_at` and `last_activity_editor`. It supports finding seats that haven't been used for a period. The seats come 50 to a page. `--slurp` joins the pages into one array, and in PowerShell 7 `ConvertFrom-Json` reads `last_activity_at` as a date:

```powershell
$pages = gh api --paginate --slurp /orgs/docket-org/copilot/billing/seats | ConvertFrom-Json
$pages.seats |
  Where-Object { $_.last_activity_at -lt (Get-Date).AddDays(-60) } |
  Select-Object @{n="user";e={$_.assignee.login}}, last_activity_at
```

Confirm with the team before removing a seat.

---

## Reading adoption numbers

- **Compare a team with its own history.** Acceptance rates differ by language, editor, and task, so another team's rate isn't a baseline.
- **Acceptance rate leaves out some value.** It counts a suggestion that was accepted and then rewritten the same as one that was kept, and a chat answer that replaced a search doesn't show in it.
- **Pair numbers with outcomes** the team already tracks, such as review turnaround or time to merge, and with direct feedback, because the metrics count Copilot activity and don't measure productivity.
- **Check the denominator.** Divide active users by seats to see whether seats are used, and seats by developers to see whether access is the limit.
- **Don't rank individuals.** Per-user reports find unused seats and help with support. Using them to score developers discourages honest use.
- **Expect delay.** Daily reports lag, and a feature enabled this week affects next week's numbers.

---

## Summary

- The audit log keeps events for 180 days and doesn't log prompts.
- Filter the audit log with `action:copilot`, and with `actor:Copilot` for agent activity.
- Usage dashboards show active users, suggestions and acceptances, and chat and agent activity.
- The metrics API serves reports under `/orgs/{org}/copilot/metrics/reports/` with API version 2026-03-10, and its token needs `read:org` or **View Organization Copilot Metrics**.
- The dashboards and the API need the **Copilot usage metrics** policy on.
- The seats endpoint reports last activity per seat, which finds unused seats.
- Read metrics as adoption signals, compare a team with itself over time, and don't use them to rank people.
