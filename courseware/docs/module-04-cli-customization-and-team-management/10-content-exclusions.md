# Content Exclusions

Content exclusions stop Copilot from reading the files you name, such as configuration with credentials or exported customer data, and come with Copilot Business and Enterprise.

---

## Where to configure

| Level | Where | Set by | Applies to |
|---|---|---|---|
| Repository | Repository **Settings → Copilot → Content exclusion** | Repository administrator | Every Copilot user working in that repository |
| Organization | Organization **Settings → Copilot → Content exclusion** | Organization owner | Users who get their seat from the organization: listed repositories, or paths in any repository |
| Enterprise | Enterprise **AI controls → Copilot → Content exclusion** | Enterprise owner | Every Copilot user in the enterprise |

Rules from every level apply together, and a lower level can't remove a higher level's exclusion.

---

## Writing rules

Rules are YAML. At repository level, the list holds path patterns. At organization and enterprise level, entries are keyed by repository (its name for a repository in the organization, or a clone URL such as `https://github.com/<owner>/<repo>.git`), with a `"*"` key for paths excluded everywhere.

```yaml
# Repository level
- "/secrets.json"
- "/config/credentials/**"
- "*.pem"
- "/exports/**"
```

```yaml
# Organization level
"*":
  - "**/.env"
  - "**/*.key"
court-docket-service:
  - "/deploy/prod/**"
  - "/exports/*.csv"
```

Patterns use `fnmatch` notation and are case insensitive. A leading `/` anchors a pattern at the repository root, a pattern with no `/` matches the name anywhere, and `/<folder>/**` covers every file in or below a folder. Quote patterns that start with `*` so YAML doesn't read them as aliases.

---

## What an exclusion affects

For an excluded file, Copilot:

- doesn't offer inline suggestions or next edit suggestions inside it;
- doesn't use its contents as context for suggestions in other files, though type information and hover definitions that the IDE supplies can still reach Copilot;
- doesn't use it in chat, including agent mode, and doesn't read it in the CLI, the GitHub Copilot app, the cloud agent, or code review.

For the exam: GH-300 material sets exclusions only for an organization or a repository, says they don't apply to the `@github` participant, and says the cloud agent doesn't honor them.

---

## What exclusions don't do

Content exclusions reduce what Copilot reads; they aren't a security boundary.

- **Other context sources.** Content that reaches Copilot some other way isn't excluded: text you paste into a prompt, output of a terminal command the agent ran, results from an MCP server, and the contents of a file that is open in an unsupported client. In agent mode, the Copilot CLI, and the Copilot app, Copilot checks commands and scripts for excluded file paths before running them, but it can miss indirect access, such as a script that reads the file.
- **Symlinks and remote filesystems.** Exclusions don't apply to symbolic links or to repositories on remote filesystems.
- **Unsupported clients.** Chat and agents in Xcode and Eclipse, and inline suggestions in Azure Data Studio, don't apply exclusions, and third-party MCP servers and clients aren't guaranteed to.
- **Users outside the rule's scope.** An organization rule doesn't cover someone whose Copilot seat comes from another organization or a personal plan.
- **Propagation delay.** Changes can take up to 30 minutes to reach IDEs that have the repository open. In VS Code, reload the window to apply them immediately.
- **Existing content.** An exclusion doesn't remove material that was already in a chat's history.

Keep secrets out of the repository with secret scanning and push protection.

---

## Testing an exclusion

1. Add a rule for a harmless file, such as `/src/dockets/domain/entry_types.py`.
2. Reload the VS Code window, or wait for propagation.
3. Open the file. Typing produces no inline suggestions, and Copilot Chat doesn't use the file.
4. In Ask, attach the file (type `#` and pick it) and ask about it. Expect a refusal to read it, or an answer that doesn't use its content.
5. Open a neighboring file that isn't excluded and confirm that suggestions still appear.
6. For the CLI, the GitHub Copilot app, and the cloud agent, ask about the file and check that its content isn't used.

Record the test with the change. The audit log's `copilot.content_exclusion_changed` event shows who changed the rule and when.

---

## Summary

- Content exclusions are a Business and Enterprise feature configured at repository, organization, and enterprise level, with the levels combined.
- An organization rule covers only users whose seat comes from that organization.
- Rules are case-insensitive YAML path patterns, with a leading `/` for the root and `/<folder>/**` for a whole folder.
- Excluded files get no suggestions and aren't used as context in chat, agent mode, the CLI, the GitHub Copilot app, the cloud agent, or code review.
- Exclusions aren't a security boundary. Pasted text, command output, and MCP results can still expose content.
- Changes can take up to 30 minutes to propagate, and reloading VS Code applies them at once.
- Test each rule on a harmless file in the editor and on each surface you depend on.
