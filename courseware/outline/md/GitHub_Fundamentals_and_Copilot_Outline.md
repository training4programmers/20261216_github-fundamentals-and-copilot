---
title: GitHub Fundamentals and Copilot
subtitle: Course Outline
---

# GitHub Fundamentals and Copilot

**Duration:** 1 day

**Format:** Instructor-led, in four modules, each with an instructor demonstration and a hands-on exercise in Visual Studio Code on each student's own machine. The exercises use a Python web service built with FastAPI. Exercises that use agent mode, Model Context Protocol servers, and the Copilot CLI include optional portions for students whose organization has enabled those features. GitHub Codespaces, Copilot on GitHub.com, and the Copilot CLI are presented in the lectures.

---

## Description

This one-day course teaches developers how to use GitHub Copilot effectively and responsibly across the places they work: the editor, GitHub.com, and the command line. It follows the content of Microsoft's GH-300 GitHub Copilot course and adds the GitHub fundamentals from GH-900 GitHub Foundations that the Copilot material depends on, including the GitHub flow, pull requests, issues, and GitHub Codespaces.

The day begins with a short grounding in how work moves through a GitHub repository, so that every student can follow the Copilot workflows that build on it. From there, students learn how Copilot generates suggestions, how to use chat and agent mode for larger tasks, and how to write prompts and supply context that produce better results. The third module covers testing and documentation, then Copilot on GitHub.com, including pull request summaries, code review, and delegating issues to Copilot's cloud agent. The last module covers the Copilot CLI, customization, and the Model Context Protocol, and closes with the privacy, policy, and reporting topics that matter to teams adopting Copilot in an organization.

The course is intended for software developers, DevOps engineers, and technical leads who write or review code. Students should be comfortable in at least one programming language and have basic familiarity with Git. The exercises use Python, so the ability to read Python code is helpful. No prior experience with GitHub Copilot is required. The content also supports preparation for the GH-300 GitHub Copilot certification exam.

---

## Objectives

After completing this course, students will be able to:

- Describe the GitHub flow and use branches, commits, pull requests, and issues to collaborate on a repository
- Describe how GitHub Codespaces provides a cloud development environment
- Explain how GitHub Copilot works, including how prompts are built, processed, and filtered
- Apply responsible AI practices, and validate AI-generated code before accepting it
- Use inline suggestions, chat, and agent mode in Visual Studio Code to write, explain, refactor, and debug code
- Write effective prompts and manage the context Copilot uses to respond
- Generate unit tests and documentation with Copilot
- Explain how Copilot on GitHub.com supports pull request summaries, code review, and delegating issues to the cloud agent
- Use the Copilot CLI to work with Copilot from the terminal
- Customize Copilot with custom instructions, skills, and custom agents
- Extend Copilot with Model Context Protocol servers, and describe how Copilot Spaces organizes shared context
- Compare Copilot plans and identify the features available in each
- Describe the privacy settings, content exclusions, and organization policies used to manage Copilot

---

## Outline

### 1. GitHub Copilot Foundations and the Editor

- Repositories, branches, and commits
- The GitHub flow
- Pull requests and the review process
- Issues and linking work items
- Developing in GitHub Codespaces
- What GitHub Copilot is and where it runs
- Copilot plans and the features in each
- How Copilot handles a request: context, prompt, model, and filters
- Data handling and the limits of large language models
- Risks and limitations of generative AI tools
- Ethical and responsible use
- Validating and testing AI-generated output
- Security and intellectual property safeguards
- Inline suggestions and next edit suggestions
- Copilot Chat: ask, edit, and plan
- Agent mode for multi-step tasks
- Slash commands, chat participants, and context references
- Explaining, refactoring, and debugging existing code
- **Lab:** Exploring and extending a FastAPI service with Copilot

### 2. Prompt Engineering and Context

- Principles of an effective prompt
- Zero-shot and few-shot prompting
- Supplying and managing context
- Iterating on a response
- Choosing a model for the task
- **Lab:** Building a feature with structured prompts

### 3. Testing, Documentation, and Copilot on GitHub.com

- Generating unit tests
- Identifying edge cases and improving coverage
- Generating code comments and project documentation
- Copilot Chat on GitHub.com
- Pull request summaries
- Copilot code review and review instructions
- Delegating issues to the Copilot cloud agent
- Reviewing and iterating on the agent's pull requests
- Sharing context with Copilot Spaces
- **Lab:** Testing a FastAPI service with pytest and Copilot

### 4. The Copilot CLI, Customization, and Team Management

- Installing and signing in to the Copilot CLI
- Interactive sessions and common commands
- Generating scripts and managing files
- Handing work off to the cloud agent
- Repository and path-specific custom instructions
- Reusable prompt files and skills
- Custom agents
- Model Context Protocol servers
- Privacy settings and data retention
- Content exclusions
- Organization policies and feature availability
- Audit logs and usage reporting
- **Lab:** Customizing Copilot for a project
