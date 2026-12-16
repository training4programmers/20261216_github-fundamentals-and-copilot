# Inline Suggestions and Next Edit Suggestions

Inline suggestions complete the code you're typing, and next edit suggestions (NES) predict the next change you'll want to make, wherever it is in the file. Both appear in the editor without opening chat. [Demo 01](../../demos/01-up-and-running/) uses them to add a field, and [Activity 01](../../activities/01-explore-and-extend-the-service/) to start a new endpoint.

---

## Ghost text

As you type, Copilot shows a gray suggestion after the cursor, called ghost text. It can be a few tokens or a whole function body.

| Key | Effect |
|---|---|
| **Tab** | Accept the whole suggestion |
| **Ctrl+Right** | Accept the next word |
| **Esc** | Dismiss it |
| **Alt+\\** | Request a suggestion at the cursor |
| Keep typing | The suggestion updates or disappears |

Accepting a word at a time is useful when the first part of a suggestion is right and the rest isn't. Accept what is correct, then type or steer the remainder.

### Seeing alternatives

Copilot often has more than one suggestion for the same place. Hover the ghost text to show its controls, which let you step through alternatives, or press **Alt+]** for the next suggestion and **Alt+[** for the previous one.

---

## Writing for suggestions

Ghost text comes from the code around the cursor and from other open files, so the names, types, and comments you write steer it:

- **Comments as prompts.** A comment that states the intent before the code often produces the right body.
- **Signatures and types.** A descriptive name, typed parameters, and a return type tell Copilot what the function must do.
- **Docstrings.** A docstring written first gives Copilot the contract to implement.
- **Neighboring code.** Copilot follows the style of the file and of other open files, so open a sibling that does what you want, such as an existing rule function, when you start a new one.

```python
def roll_past_weekend(day: date) -> date:
    """A Saturday or Sunday moves to the following Monday; other days are unchanged."""
    # Copilot suggests the body from the name, the types, and the docstring
```

When a suggestion is wrong, the cause is usually missing or ambiguous context: a vague name, no type, or no nearby example. Improve those and request a new suggestion with **Alt+\\** instead of editing the suggestion by hand. Read each suggestion before you press Tab, and run the tests afterward. [Validating and Testing AI-Generated Output](12-validating-and-testing-ai-output.md) has the checklist.

---

## Next edit suggestions

After you make an edit, NES looks at what you changed and predicts a related change elsewhere: updating a call after you renamed a parameter, fixing a second occurrence of a pattern, or adding an import the new code needs. Unlike ghost text, the suggested edit can be anywhere in the file.

1. Make an edit, such as adding a parameter to a function.
2. An arrow in the gutter and a preview mark the suggested edit.
3. Press **Tab** to go to it.
4. Press **Tab** again to accept it, or **Esc** to dismiss it.

NES helps most when one change needs follow-up edits elsewhere in the file. Review each edit the same way you review ghost text.

---

## Settings and policy

| Setting | Purpose |
|---|---|
| `github.copilot.enable` | Turns inline suggestions on or off per language |
| `github.copilot.nextEditSuggestions.enabled` | Turns NES on or off |

The Copilot status menu in the status bar turns suggestions on or off for the current language, or snoozes them. On a managed device, VS Code's `CopilotNextEditSuggestions` device policy can turn NES off, and the setting then has no effect. If suggestions don't appear at all, check the status menu for a sign-in or policy message before changing anything else.

---

## What shapes a suggestion, and what doesn't

Inline suggestions use the surrounding code and open files. Instructions files, such as `.github/copilot-instructions.md` and `.github/instructions/*.instructions.md`, apply to chat and agent sessions but not to inline suggestions. If you need a convention followed in ghost text, show it in the code and comments near the cursor. [Custom Instructions](../module-04-cli-customization-and-team-management/05-custom-instructions.md) covers the files themselves.

---

## Summary

- Ghost text appears as you type. **Tab** accepts it, **Ctrl+Right** accepts a word, **Esc** dismisses it, and **Alt+\\** requests one.
- Step through alternatives from the suggestion's hover controls, or with **Alt+]** and **Alt+[**.
- Comments, descriptive names, types, docstrings, and neighboring code steer suggestions.
- NES predicts the next edit anywhere in the file: **Tab** to go to it, **Tab** to accept it.
- `github.copilot.enable` and `github.copilot.nextEditSuggestions.enabled` control the features, and on a managed device the `CopilotNextEditSuggestions` device policy can turn NES off.
- Instructions files don't apply to inline suggestions.
- Read and test every accepted suggestion.
