# Deployment Guide: GitHub Fundamentals and Copilot

Each delivery gets a private course repository, with the class zip as its release. Students use their company GitHub accounts and Copilot seats: you share the class zip with them, and anything that needs a repository on GitHub they make from the zip in their own organization.

> **Start two to three weeks ahead.** Send the client's coordinator the course outline and the two setup sheets from `courseware/outline/pdf/`: the [Student Machine Setup](../outline/pdf/Student_Machine_Setup.pdf) for every student, and the [GitHub Admin Setup](../outline/pdf/GitHub_Admin_Setup.pdf) for the organization's GitHub administrator. Ask the coordinator which Copilot policies the organization enables (agent mode, MCP servers, and the Copilot CLI), so you know which optional tasks students can do. The Copilot CLI policy decides whether students can do the CLI versions of the labs (`README-CLI.md`) or only the VS Code versions. Ask too whether the enterprise sets `strictPluginOnlyCustomization`, or students' managed devices set VS Code's `ChatStrictPluginOnlyCustomization` device policy. Either one blocks the project skill and custom agent that Lab 04's required tasks add, and VS Code documents the block as covering the project's instruction files too.

---

## What a deployment creates

| Deliverable | From | Who uses it |
|---|---|---|
| The class zip, `github-fundamentals-and-copilot.zip` | this repository at committed `main`, without the maintainer and instructor files | students extract it to `$HOME\copilot-class` in block 0 and work in each activity's `end` folder (and a demo's `live` folder to follow it); you run the demos from the same zip |
| The course repository `COURSE_ORG/COURSE_REPO` (private) | this repository at committed `main` as one commit, with the class zip as its release **GitHub Fundamentals and Copilot** | you and the course's maintainers |

Students can't download the zip from the course repository: many sign in with Enterprise Managed User accounts, which can't be given access to a repository outside their enterprise. Download it from the release and share it through the client's file share, learning management system, or email.

**The class zip** is this repository without the files `courseware/utils/release-exclude.txt` lists: `.claude`, the root `.github`, `.gitattributes`, `.gitignore`, `AGENTS.md`, `AGENTS.course.md`, `CLAUDE.md`, the standards, the validations, the build tools, the base apps (`courseware/apps`, which the stage folders are copied from), `courseware/instructor` (this guide and the Teaching Guide), the deck's PowerPoint copy (`courseware/slides/pptx`), the two setup sheets (their Markdown and PDFs in `courseware/outline`), and the slides and outline folders' READMEs. Copilot opened on a stage folder in the extract finds none of them. What this repository keeps in `courseware` sits at the zip's root, so the class folder holds `activities`, `demos`, `docs`, and the rest directly (`$HOME\copilot-class\activities\…`); `slides` and `outline` each hold only an `index.html` page, the deck or the course outline in HTML with a link to its PDF, and that PDF. `courseware/utils/build_site.py` lays it out and turns each course page into HTML that works offline, with a menu, a heading list, a search box, and highlighted code; the class folder's `index.html` opens the course in a browser. The stage folders keep their Markdown, since students and Copilot work on those files.

**The course repository** holds exactly one commit on `main`, `initial commit`, with this repository's files, and one release, `class-files` (**GitHub Fundamentals and Copilot**), whose asset is the class zip. A redeploy replaces an outdated `main` with a fresh single commit (force push) and publishes a new release; a repository that's current is left alone. The script deletes any other release or tag, reports any branch besides `main` without deleting it, and starts the repository's validations workflow after a new commit.

---

## Before you start

1. Commit everything on `main` here; the script deploys committed `main` only.
2. Run the validations and keep them green:

   ```powershell
   uv run --project courseware/validations pytest courseware/validations
   ```

   They include the generated PDFs: a deck or outline PDF that doesn't match its Markdown, or a clipped slide, fails `test_generated.py`. Rebuild with that folder's `utils/convert.ps1` (Docker Desktop running), split any slide it still names, and commit the PDFs.

3. Sign in to the GitHub CLI with an account that can create repositories in `COURSE_ORG` (`gh auth status`), and set your git identity (`git config user.name`, `git config user.email`). The script commits under that identity and stops if either value is unset.
4. Check the demo organization's Copilot plan and policies (the Teaching Guide's [Demo preparation](TEACHING-GUIDE.md#demo-preparation) lists them). The demos have no conditional steps: every feature they use must be on.

---

## Step 1: Deploy

From the repository root, in Git Bash (or any bash):

```bash
COURSE_ORG=<your-org> COURSE_REPO=<YYYYMMDD>_github-fundamentals-and-copilot bash courseware/utils/deploy.sh
```

The script builds the class zip (`./github-fundamentals-and-copilot.zip`, or `ZIP_OUT`), creates or refreshes the course repository, publishes the zip as its release, and prints the repository's URL, its commit and release counts, and the zip's path.

To build only the zip, for example to look at it before a delivery:

```bash
bash courseware/utils/release.sh "$HOME/github-fundamentals-and-copilot.zip"
```

In Claude Code, `/deploy-course` runs the same script with the checks around it. It validates the exact commit it will deploy, builds the class zip from it and reports what's inside, and shows what will happen to the course repository and its release, all without changing anything. It deploys only when you confirm, then checks the result.

---

## Step 2: Share the class zip

Download `github-fundamentals-and-copilot.zip` from the course repository's **GitHub Fundamentals and Copilot** release (or take the copy the script leaves in the repository root), and send it to the coordinator to share with the class, or put it where students can download it in block 0 (the client's file share or learning management system). It's about the size of twelve copies of the lab app and twelve of the demo app, plus the course pages and PDFs. Students extract it to `$HOME\copilot-class` in block 0, as the Teaching Guide's [Block 0](TEACHING-GUIDE.md#block-0-welcome-and-class-files) describes.

---

## Step 3: Prepare the stage folders

Students work in each activity's `end` folder, and you run each demo in its `live` folder. Each folder gets its own `.venv` from the Python on the machine, with its packages from pip and the folder's `requirements.txt`. Students don't use uv. Prepare yours from the class zip as in the Teaching Guide's [Before class](TEACHING-GUIDE.md#before-class).

`courseware/utils/sync_stages.py` builds each activity's `begin` and `end` folders from the lab app (`courseware/apps/caselaw-app`), and each demo's `start` and `live` folders from the demo app (`courseware/apps/docket-app`). After you change a base app, rebuild the stages, run the validations, commit, and deploy again:

```powershell
uv run --project courseware/validations python courseware/utils/sync_stages.py
```

Every app copy pins its packages in the same `requirements.txt` as its base app. After you change a dependency or its version in a base app's `pyproject.toml` (and the same file in that app's final stages, `solution` and `completed`), regenerate the pins before you rebuild the stages. `pin_requirements.py` resolves them with uv, with no package released after the course's cutoff date, and writes the file into the base app and every final stage built from it:

```powershell
uv run --project courseware/validations python courseware/utils/pin_requirements.py
```

---

## Step 4: Rehearse

1. Work through Activities 01, 02, 03, and 04 once as a student, each in its `end` folder from the class zip, on a Copilot Business seat, following the READMEs as written: once with agent mode, MCP servers, and the CLI enabled, and once with them disabled, to check that the required tasks of the VS Code versions don't need them. Then work through each lab's CLI version (`README-CLI.md`) once with the CLI installed and its policy on. Note anything that differs from the READMEs (labels, defaults, output) and fix the course before the delivery.
2. Run each demo once in its `live` folder, as the Teaching Guide's [Running the demos](TEACHING-GUIDE.md#running-the-demos) describes, and time it.
3. Start the delivery from fresh folders: delete each `end` and `live` folder you rehearsed in, extract it again from the class zip, and set it up ([Before class](TEACHING-GUIDE.md#before-class), step 4).

Rehearse from the class zip ([Before class](TEACHING-GUIDE.md#before-class) says why).

---

## On the day

- Block 0: make sure every student has extracted the zip and is signed in to Copilot with their company account; the common failures are in the [Teaching Guide's watch-outs](TEACHING-GUIDE.md#watch-outs).

---

## After the course

Archive the course repository.

---

## Related

- [Teaching Guide](TEACHING-GUIDE.md)
