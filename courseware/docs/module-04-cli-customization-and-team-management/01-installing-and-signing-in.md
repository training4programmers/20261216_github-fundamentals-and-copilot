# Installing and Signing In to the Copilot CLI

The GitHub Copilot CLI is Copilot in the terminal: a program you start with `copilot` that reads your files, proposes commands and edits, and by default asks before it acts.

---

## Requirements

- A GitHub account with a Copilot seat. On Business and Enterprise, the organization's **Copilot CLI** policy must allow it.
- **Node.js 22 or later**, if you install with npm.
- A terminal. On Windows, PowerShell 7 or Windows PowerShell both work. In the course, the CLI versions of the labs (`README-CLI.md` in each [activity](../../activities/)) and of the demos run it in a second VS Code terminal in the stage folder, and need this policy.
- Network access to GitHub. The CLI uses the Windows proxy settings and trusts the Windows certificate store. If it still can't connect through a corporate proxy, set `HTTPS_PROXY` before starting it:

```powershell
$env:HTTPS_PROXY = "http://proxy.example.com:8080"
```

If requests fail with a certificate error, set `NODE_EXTRA_CA_CERTS` to the path of the proxy's root certificate, a PEM file. Ask your administrator for the proxy address and that certificate.

---

## Installing

Install with npm, which needs Node.js 22 or later:

```powershell
npm install -g @github/copilot
```

Or install with WinGet, which needs no Node.js:

```powershell
winget install GitHub.Copilot
```

Check the installation:

```powershell
copilot --version
```

The command prints the version number (the course was checked on 1.0.109). If PowerShell reports that `copilot` isn't recognized, open a new terminal so it picks up the updated `PATH`.

The CLI checks for updates when it starts and downloads them by default; `copilot update` updates it now. `npm install -g @github/copilot` and `winget upgrade GitHub.Copilot` update the installed package itself.

---

## Signing in

Start the CLI in any folder and sign in from inside it:

```powershell
copilot
```

```text
/login
```

The CLI opens a browser for GitHub's OAuth sign-in on a desktop. On a remote session or in a Codespace it shows a device code and a URL to open instead. The token is stored in the system credential store.

The other way is a command, outside a session:

```powershell
copilot login
```

The CLI also uses a token from `COPILOT_GITHUB_TOKEN`, `GH_TOKEN`, or `GITHUB_TOKEN`, checked in that order, ahead of the account you signed in with; automation signs in this way. A personal access token must be fine-grained, with the **Copilot Requests** permission and your own account, not an organization, as its resource owner. Classic tokens (`ghp_`) aren't supported. In a Codespace, the `GITHUB_TOKEN` the Codespace sets doesn't override an account you signed in with `/login`. With no variable and no `/login` account, the CLI uses the account the GitHub CLI (`gh`) is signed in to. Don't paste a token into a prompt or a committed file.

Sign in with the account your organization gave you. A personal account without an organization seat uses the plan of that account, which has different limits and data handling.

---

## Trusting a folder

The first time you start `copilot` in a folder, it asks whether you trust the files there. The CLI reads files in the folder, can edit them, and can run commands, so only trust folders whose contents you control or have reviewed. Cloned repositories from other people can contain instruction files that steer Copilot; read them before trusting.

Choose to trust the folder for this session, or for it permanently. Start the CLI from the repository root so it sees the whole project, and not from your home folder, which would expose every project under it.

---

## The Copilot CLI policy

The **Copilot CLI** policy, in the Clients section of **Settings → Copilot → Policies** for an organization (or **AI controls → Copilot → Features & clients** for an enterprise), controls access. The **GitHub Copilot app**, a desktop app for macOS, Windows, and Linux (generally available since 2026-06-17) that `copilot app` opens, has had its own **GitHub Copilot app** policy since 2026-07-27, on by default. An organization can allow one without the other.

When the policy is off, signing in succeeds but the CLI reports that your organization doesn't allow it. Ask the administrator to enable it.

The CLI applies the **MCP servers in Copilot** policy: where it's off, workspace servers and the CLI's built-in GitHub MCP server don't start. An organization's MCP registry allowlist applies too. [Model Context Protocol Servers](08-model-context-protocol-servers.md) covers MCP.

---

## Data handling

On Business and Enterprise, GitHub doesn't retain CLI prompts and responses by default, and the data isn't used to train models. Where an administrator sets the **Store local sessions in the Cloud** policy to at least "View from cloud", CLI sessions also sync to GitHub. The CLI keeps each session on your machine, unencrypted, under `~/.copilot/session-state/` until you delete it. The [Copilot Trust Center](https://copilot.github.trust.page) has the current terms.

Content exclusion applies to the CLI but isn't a security boundary, so keep secrets out of prompts.

---

## Checking the sign-in and troubleshooting

Start `copilot` and ask a short question to confirm the session works. If it doesn't:

- **Sign-in loops or the browser doesn't open.** Use `copilot login` from the terminal, or the device code flow on a remote session.
- **A message about the organization.** The **Copilot CLI** policy is off, or your account has no Copilot seat from that organization. Ask the administrator.
- **`copilot` isn't recognized after installing.** Open a new terminal. With npm, check that the global npm folder is on `PATH`.
- **Network errors behind a proxy.** Set `HTTPS_PROXY`, or `NODE_EXTRA_CA_CERTS` for a certificate error, as under [Requirements](#requirements).
- **The wrong account.** The CLI is using a token from `COPILOT_GITHUB_TOKEN`, `GH_TOKEN`, or `GITHUB_TOKEN` or, if you never ran `/login`, the GitHub CLI's account. A variable overrides `/login`, and `/logout` doesn't clear it, so remove the variable from the terminal and start `copilot` again. If it's the GitHub CLI's account, run `/login` with the account you want.
- **An older version after an update.** Run `copilot --version` in the same terminal you will use; two installs (npm and WinGet) can both be on `PATH`.

`/logout` signs out of the session's account, which is useful when you must switch between a personal and an organization account.

---

## Summary

- Install with `npm install -g @github/copilot` (Node.js 22 or later) or `winget install GitHub.Copilot`, and confirm with `copilot --version`.
- Sign in with `copilot` then `/login`, or with `copilot login`. Remote sessions use a device code.
- A token in `COPILOT_GITHUB_TOKEN`, `GH_TOKEN`, or `GITHUB_TOKEN` takes precedence over `/login`, except the `GITHUB_TOKEN` a Codespace sets. With neither, the CLI uses the GitHub CLI's account.
- Trust only folders you control or have reviewed, and start from the repository root.
- The **Copilot CLI** policy governs only the CLI, and the GitHub Copilot app has its own policy.
- The **MCP servers in Copilot** policy applies to the CLI's MCP servers, the built-in one included.
- GitHub doesn't retain CLI sessions by default, and the CLI keeps them on your machine under `~/.copilot/session-state/`.
- The CLI uses the Windows proxy settings and certificate store, and `HTTPS_PROXY` and `NODE_EXTRA_CA_CERTS` override them.
