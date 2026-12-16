# How Copilot Handles a Request: Context, Prompt, Model, and Filters

Every Copilot request passes through a GitHub service between your editor and the model, and that service filters both the prompt and the response.

---

## The pipeline

![The request pipeline: the IDE gathers context and builds a prompt, the Copilot proxy filters it, the model generates a response, post-processing filters the response, and the IDE shows the suggestion.](../../diagrams/png/01-request-lifecycle.png)

*Figure: A request's path from the editor, through the Copilot proxy and the model, and back as a suggestion.*

1. **Gather context.** The Copilot extension collects information from the editor.
2. **Build the prompt.** The extension assembles that information, plus your input, into one prompt.
3. **Proxy and filters.** The prompt goes to GitHub's Copilot service, which checks it before forwarding it.
4. **Model.** A large language model generates a response.
5. **Post-processing.** GitHub filters the response before it comes back.
6. **Display.** The IDE shows the suggestion or answer.

---

## Gathering context

The model sees only what the prompt contains, so a missing file or rule leads to a generic or wrong answer. The extension draws on:

- **The current file.** The code before and after the cursor, which matters most for inline suggestions.
- **Other open files and related files.** Neighboring tabs and files the code refers to, such as the module a function imports.
- **Your input.** A chat message, a selection, files and folders you attach with `#`, or the **Add Context** button.
- **Project instructions.** `.github/copilot-instructions.md`, `AGENTS.md`, and matching `.github/instructions/*.instructions.md` files, which apply to chat and agents but not to inline suggestions.
- **Conversation history.** Earlier turns in the same chat.

Context is limited by the model's window ([Data Handling and the Limits of Large Language Models](09-data-handling-and-the-limits-of-llms.md)), so the extension picks and trims. Content that an administrator excluded isn't sent.

---

## Building the prompt

The extension combines the context into a prompt. It adds a system message that sets behavior, the instructions, the relevant code, and your request. Most of the prompt isn't shown to you. When the request is vague and the open file holds unrelated code, the prompt carries that code and little about what you want.

---

## The proxy and its filters

The prompt goes to a GitHub-operated proxy, not directly to the model provider. The proxy applies checks on the way in:

- **Prompt protection.** The proxy blocks attempts to manipulate the prompt or to extract how the model works.
- **Content filtering.** A toxicity filter removes offensive content and personal data from the input.

The proxy then forwards the prompt to the selected model.

---

## The model

The model produces a response one token at a time, choosing each token by probability given the prompt. It doesn't look up an answer or run the code. The same prompt can yield different output on different attempts, and the model you pick, or **Auto** or **Copilot Fusion**, determines which model answers.

---

## Post-processing

Before the response reaches you, GitHub applies filters again:

- **Public-code matching.** The suggestion is compared with public code. When the **Suggestions matching public code** policy blocks matches, a matching suggestion isn't shown. When it allows them, a chat response shows the match beneath it, and accepting a matching inline suggestion records the matching repositories and licenses in the code-references log in the Output panel.
- **Toxicity and code-quality checks.** Responses are screened for offensive content and for insecure patterns such as SQL injection and cross-site scripting, and a flagged suggestion can be dropped.

The filters don't catch every insecure or wrong suggestion, so review each one.

---

## The suggestion lifecycle

For an inline suggestion in the editor:

1. You type or pause, and the extension detects a trigger.
2. It builds a request from the current file and open tabs and sends it.
3. The response passes the filters and returns.
4. The extension shows ghost text.
5. You respond:
   - **Tab** accepts the whole suggestion, and **Ctrl+Right** accepts one word.
   - Typing text that matches the suggestion keeps it, and typing something different discards it.
   - **Esc** dismisses it.
6. Review and test accepted code as you would code you wrote.

Next edit suggestions follow the same path but propose an edit at another location. **Tab** jumps to it, and **Tab** again accepts it.

For the exam: GH-300 material ends the lifecycle with a feedback loop in which Copilot learns from the suggestions you accept, change, or reject; on Business and Enterprise, IDE prompts and suggestions aren't retained or used for training.

---

## Summary

- A request passes through context gathering, prompt building, the Copilot proxy, the model, and post-processing.
- The prompt holds only what the extension gathered, so precise context gives better output.
- Project instructions shape chat and agents but don't apply to inline suggestions.
- The proxy and post-processing filters check input and output, including the public-code filter.
- The model generates probable text and doesn't execute or verify code.
- An inline suggestion is shown as ghost text, and you accept, partly accept, or dismiss it.
