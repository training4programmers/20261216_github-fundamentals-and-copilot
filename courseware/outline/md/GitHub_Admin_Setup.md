---
title: "GitHub Admin Setup: GitHub Fundamentals and Copilot"
subtitle: GitHub Admin Setup
---

# GitHub Admin Setup: GitHub Fundamentals and Copilot

Please confirm the following before class. This list assumes GitHub Copilot Business.

## Licenses

- Assign a GitHub Copilot Business seat to each student's company GitHub account.

## Copilot features to enable

An organization owner sets these under **Settings**, then **Copilot**: the policies on the **Policies** page and the models on the **Models** page. A policy that the enterprise sets to enabled or disabled (under **AI controls**, then **Copilot**) can't be changed by an organization, so an enterprise owner must enable it there.

| Feature | Needed for | Priority |
|---|---|---|
| Copilot in the IDE: inline suggestions come with the seat, and chat needs the Copilot Chat in the IDE policy | All hands-on labs in Visual Studio Code | Required |
| Models: at least one fast model and one reasoning model enabled | Lab 02's model comparison | Required |
| Copilot Agent Mode in IDE Chat (on managed devices, leave VS Code's `ChatAgentMode` device policy unset or true) | Optional lab sections | Strongly Recommended |
| MCP servers in Copilot, which also governs the Copilot CLI's MCP servers (off unless enabled here or by the enterprise's default policy for new features and clients) | Optional lab sections | Strongly Recommended |
| Copilot CLI | The Copilot CLI versions of the labs and demonstrations (students without it do the Visual Studio Code versions) | Required for the CLI versions |

**Not needed for class:** Copilot in the cloud (chat on GitHub.com and the cloud agent), Copilot code review, Copilot Spaces, and GitHub Codespaces. The course presents them in the lectures, and no lab or demonstration uses them.

Leave the enterprise managed setting `strictPluginOnlyCustomization` off, and on managed devices leave VS Code's `ChatStrictPluginOnlyCustomization` device policy unset. Either one blocks skills and custom agents that come from a repository, which Lab 04's required tasks add, and VS Code documents the block as covering a repository's instruction files too.

## Network access

Student computers need to reach github.com, the GitHub Copilot service (`*.githubcopilot.com`), the Visual Studio Code Marketplace, and PyPI. GitHub lists the Copilot hosts in its [Copilot allowlist reference](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference).
