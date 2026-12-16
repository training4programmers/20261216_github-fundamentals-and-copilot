# Course Documentation: GitHub Fundamentals and Copilot

These chapters are the reference for the course: one folder per module of the [course outline](../outline/md/GitHub_Fundamentals_and_Copilot_Outline.md), and one chapter per outline topic. Chapters that a lab or demo puts into practice link it.

> Product details were checked on 2026-12-12 against VS Code 1.150 and Copilot CLI 1.0.109 (1.0.125, released on 2026-12-11, is the CLI's current release). Labels and defaults change often, so if your screen differs, follow the behavior the chapter describes. Where the GH-300 exam material describes something that has since changed, a chapter adds a line that starts **For the exam:**.

## Modules

### [Module 1: GitHub Copilot Foundations and the Editor](module-01-foundations-and-the-editor/)

#### GitHub essentials

- [01. Repositories, Branches, and Commits](module-01-foundations-and-the-editor/01-repositories-branches-and-commits.md)
- [02. The GitHub Flow](module-01-foundations-and-the-editor/02-the-github-flow.md)
- [03. Pull Requests and the Review Process](module-01-foundations-and-the-editor/03-pull-requests-and-the-review-process.md)
- [04. Issues and Linking Work Items](module-01-foundations-and-the-editor/04-issues-and-linking-work-items.md)
- [05. Developing in GitHub Codespaces](module-01-foundations-and-the-editor/05-developing-in-github-codespaces.md)

#### Introduction to GitHub Copilot

- [06. What GitHub Copilot Is and Where It Runs](module-01-foundations-and-the-editor/06-what-copilot-is-and-where-it-runs.md)
- [07. Copilot Plans and the Features in Each](module-01-foundations-and-the-editor/07-copilot-plans-and-features.md)
- [08. How Copilot Handles a Request: Context, Prompt, Model, and Filters](module-01-foundations-and-the-editor/08-how-copilot-handles-a-request.md)
- [09. Data Handling and the Limits of Large Language Models](module-01-foundations-and-the-editor/09-data-handling-and-the-limits-of-llms.md)

#### Responsible AI

- [10. Risks and Limitations of Generative AI Tools](module-01-foundations-and-the-editor/10-risks-and-limitations-of-generative-ai.md)
- [11. Ethical and Responsible Use](module-01-foundations-and-the-editor/11-ethical-and-responsible-use.md)
- [12. Validating and Testing AI-Generated Output](module-01-foundations-and-the-editor/12-validating-and-testing-ai-output.md)
- [13. Security and Intellectual Property Safeguards](module-01-foundations-and-the-editor/13-security-and-ip-safeguards.md)

#### Copilot in the editor

- [14. Your Lab Environment](module-01-foundations-and-the-editor/14-your-lab-environment.md)
- [15. Inline Suggestions and Next Edit Suggestions](module-01-foundations-and-the-editor/15-inline-suggestions-and-next-edit-suggestions.md)
- [16. Copilot Chat: Ask, Edit, and Plan](module-01-foundations-and-the-editor/16-copilot-chat-ask-edit-and-plan.md)
- [17. Agent Mode for Multi-Step Tasks](module-01-foundations-and-the-editor/17-agent-mode-for-multi-step-tasks.md)
- [18. Slash Commands, Chat Participants, and Context References](module-01-foundations-and-the-editor/18-slash-commands-participants-and-context.md)
- [19. Explaining, Refactoring, and Debugging Existing Code](module-01-foundations-and-the-editor/19-explaining-refactoring-and-debugging.md)

### [Module 2: Prompt Engineering and Context](module-02-prompt-engineering-and-context/)

- [01. Principles of an Effective Prompt](module-02-prompt-engineering-and-context/01-principles-of-an-effective-prompt.md)
- [02. Zero-Shot and Few-Shot Prompting](module-02-prompt-engineering-and-context/02-zero-shot-and-few-shot-prompting.md)
- [03. Supplying and Managing Context](module-02-prompt-engineering-and-context/03-supplying-and-managing-context.md)
- [04. Iterating on a Response](module-02-prompt-engineering-and-context/04-iterating-on-a-response.md)
- [05. Choosing a Model for the Task](module-02-prompt-engineering-and-context/05-choosing-a-model.md)

### [Module 3: Testing, Documentation, and Copilot on GitHub.com](module-03-testing-documentation-and-github-com/)

#### Testing and documentation

- [01. Generating Unit Tests](module-03-testing-documentation-and-github-com/01-generating-unit-tests.md)
- [02. Identifying Edge Cases and Improving Coverage](module-03-testing-documentation-and-github-com/02-edge-cases-and-coverage.md)
- [03. Generating Code Comments and Project Documentation](module-03-testing-documentation-and-github-com/03-code-comments-and-project-documentation.md)

#### Copilot on GitHub.com

- [04. Copilot Chat on GitHub.com](module-03-testing-documentation-and-github-com/04-copilot-chat-on-github-com.md)
- [05. Pull Request Summaries](module-03-testing-documentation-and-github-com/05-pull-request-summaries.md)
- [06. Copilot Code Review and Review Instructions](module-03-testing-documentation-and-github-com/06-copilot-code-review.md)
- [07. Delegating Issues to the Copilot Cloud Agent](module-03-testing-documentation-and-github-com/07-delegating-issues-to-the-cloud-agent.md)
- [08. Reviewing and Iterating on the Agent's Pull Requests](module-03-testing-documentation-and-github-com/08-reviewing-the-agents-pull-requests.md)
- [09. Sharing Context with Copilot Spaces](module-03-testing-documentation-and-github-com/09-copilot-spaces.md)

### [Module 4: The Copilot CLI, Customization, and Team Management](module-04-cli-customization-and-team-management/)

#### Copilot in the terminal

- [01. Installing and Signing In to the Copilot CLI](module-04-cli-customization-and-team-management/01-installing-and-signing-in.md)
- [02. Interactive Sessions and Common Commands](module-04-cli-customization-and-team-management/02-interactive-sessions-and-commands.md)
- [03. Generating Scripts and Managing Files](module-04-cli-customization-and-team-management/03-scripts-and-files.md)
- [04. Handing Work Off to the Cloud Agent](module-04-cli-customization-and-team-management/04-handing-off-to-the-cloud-agent.md)

#### Customizing and extending Copilot

- [05. Repository and Path-Specific Custom Instructions](module-04-cli-customization-and-team-management/05-custom-instructions.md)
- [06. Reusable Prompt Files and Skills](module-04-cli-customization-and-team-management/06-reusable-prompt-files-and-skills.md)
- [07. Custom Agents](module-04-cli-customization-and-team-management/07-custom-agents.md)
- [08. Model Context Protocol Servers](module-04-cli-customization-and-team-management/08-model-context-protocol-servers.md)

#### Managing Copilot for teams

- [09. Privacy Settings and Data Retention](module-04-cli-customization-and-team-management/09-privacy-and-data-retention.md)
- [10. Content Exclusions](module-04-cli-customization-and-team-management/10-content-exclusions.md)
- [11. Organization Policies and Feature Availability](module-04-cli-customization-and-team-management/11-policies-and-feature-availability.md)
- [12. Audit Logs and Usage Reporting](module-04-cli-customization-and-team-management/12-audit-logs-and-usage-reporting.md)

## How to use these chapters

1. Before each lab, read the chapters its *Prerequisites* name. The rest of the module is reference for later.
2. For GH-300 preparation, work through the domains in the table below, then the official study guide.

## Topics folded into chapters

Some GH-300 and GH-900 topics that the outline doesn't name are covered inside the nearest chapter:

- Markdown, issue and pull request templates, github.dev, and Projects: [Repositories, Branches, and Commits](module-01-foundations-and-the-editor/01-repositories-branches-and-commits.md), [Pull Requests and the Review Process](module-01-foundations-and-the-editor/03-pull-requests-and-the-review-process.md), [Issues and Linking Work Items](module-01-foundations-and-the-editor/04-issues-and-linking-work-items.md), and [Developing in GitHub Codespaces](module-01-foundations-and-the-editor/05-developing-in-github-codespaces.md)
- The GitHub Copilot app and the suggestion lifecycle: [What GitHub Copilot Is and Where It Runs](module-01-foundations-and-the-editor/06-what-copilot-is-and-where-it-runs.md) and [How Copilot Handles a Request: Context, Prompt, Model, and Filters](module-01-foundations-and-the-editor/08-how-copilot-handles-a-request.md)
- Output ownership and the public-code filter: [Security and Intellectual Property Safeguards](module-01-foundations-and-the-editor/13-security-and-ip-safeguards.md)
- Copilot Edits, agent sessions and sub-agents, and modernizing legacy code: [Copilot Chat: Ask, Edit, and Plan](module-01-foundations-and-the-editor/16-copilot-chat-ask-edit-and-plan.md), [Agent Mode for Multi-Step Tasks](module-01-foundations-and-the-editor/17-agent-mode-for-multi-step-tasks.md), and [Explaining, Refactoring, and Debugging Existing Code](module-01-foundations-and-the-editor/19-explaining-refactoring-and-debugging.md)
- Sample data: [Zero-Shot and Few-Shot Prompting](module-02-prompt-engineering-and-context/02-zero-shot-and-few-shot-prompting.md)
- Security and performance suggestions: [Identifying Edge Cases and Improving Coverage](module-03-testing-documentation-and-github-com/02-edge-cases-and-coverage.md)
- Spark (retired): [Copilot Plans and the Features in Each](module-01-foundations-and-the-editor/07-copilot-plans-and-features.md) and [Sharing Context with Copilot Spaces](module-03-testing-documentation-and-github-com/09-copilot-spaces.md)
- The GitHub Model Context Protocol server: [Model Context Protocol Servers](module-04-cli-customization-and-team-management/08-model-context-protocol-servers.md)
- Code review policies, and managing subscriptions with the REST API: [Organization Policies and Feature Availability](module-04-cli-customization-and-team-management/11-policies-and-feature-availability.md) and [Audit Logs and Usage Reporting](module-04-cli-customization-and-team-management/12-audit-logs-and-usage-reporting.md)

## GH-300 skill domains and where they're covered

The GH-300 study guide (skills measured as of August 7, 2026) groups the exam into six domains.

| Domain (weight) | Chapters |
|---|---|
| Use GitHub Copilot responsibly (15 to 20%) | [Risks and Limitations of Generative AI Tools](module-01-foundations-and-the-editor/10-risks-and-limitations-of-generative-ai.md); [Ethical and Responsible Use](module-01-foundations-and-the-editor/11-ethical-and-responsible-use.md); [Validating and Testing AI-Generated Output](module-01-foundations-and-the-editor/12-validating-and-testing-ai-output.md); [Security and Intellectual Property Safeguards](module-01-foundations-and-the-editor/13-security-and-ip-safeguards.md) (Module 1, chapters 10 to 13); [Data Handling and the Limits of Large Language Models](module-01-foundations-and-the-editor/09-data-handling-and-the-limits-of-llms.md) |
| Use GitHub Copilot features (25 to 30%) | Module 1, chapters 15 to 19; Module 3, chapters 4 to 9; Module 4, chapters 1 to 8; [What GitHub Copilot Is and Where It Runs](module-01-foundations-and-the-editor/06-what-copilot-is-and-where-it-runs.md); [Copilot Plans and the Features in Each](module-01-foundations-and-the-editor/07-copilot-plans-and-features.md); [Organization Policies and Feature Availability](module-04-cli-customization-and-team-management/11-policies-and-feature-availability.md); [Audit Logs and Usage Reporting](module-04-cli-customization-and-team-management/12-audit-logs-and-usage-reporting.md) |
| Understand GitHub Copilot data and architecture (10 to 15%) | [How Copilot Handles a Request](module-01-foundations-and-the-editor/08-how-copilot-handles-a-request.md); [Data Handling and the Limits of Large Language Models](module-01-foundations-and-the-editor/09-data-handling-and-the-limits-of-llms.md) |
| Apply prompt engineering and context crafting (10 to 15%) | Module 2, all chapters; [Slash Commands, Chat Participants, and Context References](module-01-foundations-and-the-editor/18-slash-commands-participants-and-context.md) |
| Improve developer productivity with GitHub Copilot (10 to 15%) | Module 3, chapters 1 to 3; [Explaining, Refactoring, and Debugging Existing Code](module-01-foundations-and-the-editor/19-explaining-refactoring-and-debugging.md); [Zero-Shot and Few-Shot Prompting](module-02-prompt-engineering-and-context/02-zero-shot-and-few-shot-prompting.md) |
| Configure privacy, content exclusions, and safeguards (10 to 15%) | [Privacy Settings and Data Retention](module-04-cli-customization-and-team-management/09-privacy-and-data-retention.md); [Content Exclusions](module-04-cli-customization-and-team-management/10-content-exclusions.md); [Security and Intellectual Property Safeguards](module-01-foundations-and-the-editor/13-security-and-ip-safeguards.md) |

Module 1's first five chapters cover the GH-900 (GitHub Foundations) topics the Copilot material depends on.

## Related

- [Course outline](../outline/md/GitHub_Fundamentals_and_Copilot_Outline.md)
- [Slides](../slides/), [Demos](../demos/), and [Activities](../activities/)
