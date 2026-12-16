# Developing in GitHub Codespaces

A codespace is a development environment that runs in the cloud and opens in a browser tab or in VS Code.

---

## What a codespace is

A codespace is a container running on a virtual machine that GitHub hosts, with your repository cloned into it. The editor is VS Code, in a browser tab with nothing to install, or in desktop VS Code with the GitHub Codespaces extension, and it has a terminal, extensions, and a forwarded port for the running app.

The environment comes from the repository, so every contributor gets the same tools. A repository with no configuration gets a default image with common languages and tools.

---

## Dev containers

A **dev container** definition at `.devcontainer/devcontainer.json` describes the image, setup commands, ports, and extensions. The Court Docket Service uses:

```json
{
  "name": "Court Docket Service",
  "image": "mcr.microsoft.com/devcontainers/python:3.11",
  "postCreateCommand": "python -m venv .venv && .venv/bin/python -m pip install -r requirements.txt",
  "forwardPorts": [8000],
  "customizations": {
    "vscode": {
      "extensions": ["ms-python.python"]
    }
  }
}
```

- `image` selects the base image, here Python 3.11.
- `postCreateCommand` runs once after creation, here building the virtual environment and installing the pinned packages.
- `forwardPorts` exposes the app's port 8000.
- `customizations.vscode.extensions` installs editor extensions.

A codespace runs Linux, so commands use bash and `.venv/bin/python`:

```bash
.venv/bin/python -m pytest -q
```

```bash
.venv/bin/python -m fastapi dev src/dockets/main.py
```

---

## Creating and managing codespaces

Create one from the repository's **Code** button, **Codespaces** tab, on the branch you have selected, or from a pull request, and pick a machine size (cores, memory, disk) if the organization allows more than one.

- **Ports.** A server listening on a forwarded port is reachable through a URL. Ports are private by default. You can make a forwarded port visible to your organization or to everyone, unless an organization policy restricts port visibility.
- **Stopping.** A codespace stops after a period of inactivity (30 minutes by default) and keeps its files. Stopped codespaces don't use compute but still use storage.
- **Deleting.** A codespace that stays stopped for 30 days (the default) is deleted, unpushed commits included, so push your work before you leave it.
- **Rebuilding.** After you change `devcontainer.json`, rebuild the container to apply it.

---

## Who pays

Usage of compute and storage is billed. For a personal account it counts against the account's monthly included usage. Beyond that, it needs a payment method, and budgets cap it. An organization pays when it chooses organization ownership, enables Codespaces for the member, and hasn't set its Codespaces budget to zero. With a zero budget, members can't create billable codespaces on its repositories.

Managed users can create codespaces only for repositories owned by their enterprise's organizations, and those organizations must pay for them.

---

## github.dev

Press `.` (the period key) on any repository page, or change `github.com` to `github.dev` in the URL, and GitHub opens a lightweight VS Code editor in the browser. It edits files and commits, and the extensions that work in a web browser run. It has no terminal and runs no code, so it suits reading and small edits. Use a codespace when you need to run tests or the app.

---

## Copilot in a codespace

A codespace signs in with the GitHub account that created it, so Copilot works in it when that account has a Copilot seat, and chat also needs the organization's **Copilot Chat in the IDE** policy. Copilot is built into VS Code 1.116 and later, so `customizations.vscode.extensions` in `devcontainer.json` doesn't need to list it.

Inline suggestions, chat, and inline chat behave as in desktop VS Code. Where the organization's **Copilot CLI** policy allows it, install the Copilot CLI from the terminal with `npm install -g @github/copilot`, which needs Node.js 22 or later. The Court Docket Service's Python image includes `nvm` but not Node.js, so run `nvm install 22` first, or add the Node.js dev container feature.

---

## Summary

- A codespace is a hosted container with your repository, opened in a browser or desktop VS Code.
- `.devcontainer/devcontainer.json` defines the image, setup command, ports, and extensions.
- Codespaces run Linux, so commands use bash and `.venv/bin/python`.
- A stopped codespace keeps its files, and one stopped for 30 days is deleted with any unpushed commits.
- An organization pays when it chooses organization ownership, enables Codespaces for the member, and hasn't set a zero budget.
- Managed users can use codespaces only for repositories of their enterprise's organizations.
- github.dev (press `.`) edits in the browser with no terminal.
- Copilot is built into the codespace's VS Code and uses the seat of the account that created the codespace.
