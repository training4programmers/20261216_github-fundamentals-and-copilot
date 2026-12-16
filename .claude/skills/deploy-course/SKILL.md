---
name: deploy-course
description: Prepare one delivery of GitHub Fundamentals and Copilot. Builds the class zip (github-fundamentals-and-copilot.zip) from committed main and creates or refreshes the delivery's private course repository (the whole repository as one commit, with the class zip as its only release, "GitHub Fundamentals and Copilot") through courseware/utils/deploy.sh and the course-deployer agent. Asks for the course organization and repository when they aren't known, shows a plan that changes nothing (tools, sign-in, the validations on the exact commit with the generated PDFs, the zip built from it, and what would happen to the course repo and its release), deploys only after the user confirms it, and verifies the zip and the release.
argument-hint: "[course=<org>/<repo>] [visibility=private|public]"
---

# Deploy the course

Arguments: `$ARGUMENTS`

You coordinate; the `course-deployer` agent (`.claude/agents/course-deployer.md`) does the git and
GitHub work. A deployment can replace an existing course repo's `main` with a force push, so nothing
is pushed until the user confirms the plan in this run. An approval from an earlier run doesn't carry
over.

A delivery has one repository, the **course repo**: the whole course as one commit, with the class zip
as its release. There is no other repository: the four demos run in each demo's `live` folder from
the class zip, and students get the zip from the instructor, since Enterprise Managed User accounts
can't fork or join a repository outside their enterprise.

## 1. Work out the target

| Setting | Comes from | If missing |
|---|---|---|
| Course repo, `<org>/<name>` (`COURSE_ORG`, `COURSE_REPO`) | `course=`, or a repo the user named earlier in this conversation | ask |
| Visibility, if the script creates the repo | `visibility=` | `private` |
| Commit message | `message=` | `initial commit` |

Read `.claude/deploy/history.jsonl` if it exists (git-ignored; one JSON line per earlier deployment).
Its entries are candidates to offer, never answers. Offer only entries with a `course` field; entries
with a `class` field are the earlier AIDLC workshop, and entries with a `demo` field are an earlier
deploy design this course no longer uses.

If the course repo is missing, ask for it before anything else. With two or more course repos in the
history, ask with AskUserQuestion and offer the most recent (the user types a new one under Other).
Otherwise ask in plain text, mention any repo from the history, and wait for the answer. A name without
an owner is incomplete; ask for the owner too.

Never fall back to a default for the organization or repository; `deploy.sh` has none. Never make the
course repo public unless the user asks for it in this run.

## 2. Plan

Launch the agent with `subagent_type: "course-deployer"` and wait for its report:

```text
Mode: plan
Course repo: <org>/<name>
Visibility: <private|public>
Commit message: <message>
```

## 3. Confirm

Show the plan: the source commit, uncommitted changes that won't be deployed, whether `main` is
pushed, the validations result, the class zip (size, files, pages, top level), the course repo's
action and what happens to its release, and the warnings.

- If the plan lists a stop condition, report it with the fix (commit first, run `gh auth login` as an
  account with access to the organization, correct the repo name) and stop. Don't offer to deploy past
  it. When `test_generated.py` fails, a deck's or the outline's PDF is older than its Markdown, or a
  slide is clipped: the fix is to rebuild with that folder's `utils/convert.ps1` (Docker Desktop
  running), split any slide the test still names, run the validations, commit, and push, then run this
  skill again.
- Otherwise ask with AskUserQuestion, options **Deploy** and **Cancel**. The question names the source
  commit and the course repo with its action. Spell out a `refresh` (the commits it discards and what
  they hold), a `create` (its visibility), or an `unchanged`, the release it publishes, and any
  uncommitted or unpushed work that won't be deployed. Name branches or issues the script leaves in
  place.

## 4. Deploy

On **Deploy**, launch the agent again with the same target plus the confirmed commit and action:

```text
Mode: deploy
<the plan brief's lines>
Confirmed source: <short sha>
Planned action: <action>
Planned zip: <the class zip's sha256 from the plan>
```

On **Cancel**, stop and say nothing was pushed.

## 5. Record and report

After a deploy attempt (not after a cancelled plan), append one line to `.claude/deploy/history.jsonl`,
creating the folder if needed:

```json
{"date": "<UTC ISO 8601>", "source": "<sha>", "course": "<org>/<name>", "action": "<action>", "zip": "<path>", "zip_sha256": "<sha256>", "result": "<ok or failed>"}
```

Report in a few lines: the outcome, the course repo's URL and action, the release (its URL, the
asset's size, and whether its digest matches), the validations run, and the class zip's local path
and size. Then name the next steps in `courseware/instructor/DEPLOYMENT-GUIDE.md`: sharing the zip with
the class, and preparing the stage folders from it. Don't take those steps
unless the user asks.

## 6. Manual checks the script can't make

Remind the user that the instructor account's organization needs Copilot in the IDE with agent mode,
**MCP servers in Copilot** (Demo 04), and `strictPluginOnlyCustomization` off, and that the GitHub MCP
server's OAuth sign-in and the Copilot CLI sign-in are done on the instructor machine (the Teaching
Guide's demo preparation). These need the GitHub web UI; the deployer can't see them.
