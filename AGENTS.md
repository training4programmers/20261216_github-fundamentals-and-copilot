<!-- GENERATED FILE: do not edit. Assembled from AGENTS.course.md + standards/AGENTS.base.md
     by standards/utils/assemble.(sh|ps1). Edit those sources and re-run. -->

<!--
  [THIS COURSE] PROFILE: course-specific values for *GitHub Fundamentals and Copilot*, the one-day
  course.

  Cross-course conventions live in standards/AGENTS.base.md. This file holds only what is
  specific to this course. The two are combined into the generated AGENTS.md by
  standards/utils/assemble.sh / standards/utils/assemble.ps1. Edit these sources, not AGENTS.md.
-->

# GitHub Fundamentals and Copilot: Agent Guide

This guide orients an AI agent (Claude Code, GitHub Copilot, Codex, or any assistant) working on this
courseware repository. It documents **how the course is designed, how the parts relate, and the
conventions every change must preserve**. Read it before editing anything. The **course profile**
below is specific to this course; the **shared standards** that follow apply to every course in the
program. Where the two disagree, this course profile wins.

> **Where this course departs from the shared standards** (each is deliberate):
>
> 1. **Labs run on students' own Windows machines, in VS Code with GitHub Copilot or in the Copilot CLI from a VS Code terminal.**
>    - Each lab folder is a Python project the student sets up with the venv module and pip. Students have no uv.
>    - The GitHub flow, Codespaces, and Copilot on GitHub.com are taught on the slides and in the docs; no demo or lab uses them.
> 2. **Four modules, each with one demo and one lab.**
>    - Demos and labs are numbered by their module, 01 to 04.
>    - The four labs are independent: every activity's `begin/` is the lab app exactly as the team has it, so no lab depends on another.
> 3. **Every lab separates required work from optional work.**
>    - In a lab's VS Code version, the required tasks use only Copilot in the IDE: inline suggestions, next edit suggestions, inline chat, and Ask. Inline suggestions come with the seat, and chat needs only the **Copilot Chat in the IDE** policy, so these work under any Copilot Business policy set that allows chat in the IDE.
>    - In a lab's Copilot CLI version, the required tasks use only the CLI's interactive session in manual approval, which needs only the **Copilot CLI** policy.
>    - Tasks that need agent mode or MCP servers are separate **Optional** tasks, each naming the feature an organization may have turned off.
> 4. **Four demos, one before each lab.** Each has `start/`, `live/`, and `completed/` copies of the demo app, a VS Code trail, and a Copilot CLI trail. There is no demo repository.
> 5. **Test code lives inside the lab apps.** Generating and judging tests is a taught topic (Module 3).
> 6. **Images are allowed** in docs and slides, but only the course diagrams (see *Diagrams*).
> 7. **One slide deck, at most 75 content slides.** The course is slide-deck driven. The deck opens with a short welcome section, then one section per module, and has no slides on setup. The class zip ships its one PDF.
> 8. **The outline pipeline builds three handouts:** the course outline, the Student Machine Setup sheet, and the GitHub Admin Setup sheet. The coordinator sends them before class.
> 9. **No assessments.** The course has no exit tickets and no `assessments/` folder. The shared standards' assessment rules don't apply.
> 10. **One private course repository per delivery; students get the zip.**
>     - `deploy.sh` posts the whole repository to the delivery's course repository as one commit, with the class zip as its release (**GitHub Fundamentals and Copilot**). It deploys no other repository.
>     - Students sign in with company GitHub Enterprise accounts, often Enterprise Managed Users, which can't be invited to or fork a repository outside their enterprise. The instructor gets the zip to them (file share, LMS, or email), and anything they push to GitHub goes to a repository they make from a folder in the zip in their own organization.
>     - The course repository stays private.
> 11. **Two versions of every demo and lab.**
>     - `README.md` is the VS Code version and `README-CLI.md` the Copilot CLI version. Both use the same stage folders and reach the same `solution/` or `completed/`.
>     - Students choose a version per lab. The instructor can perform either version of a demo, or both.
> 12. **The client is never named.**
>     - No file, commit message, app, prompt, slide, or doc names the organization the course is delivered to, or its products and trademarks.
>     - The apps use generic legal-information wording ("research platform", "citator signal").
>     - The style gate checks a hashed list of the banned terms, so the list itself never appears in the repository.

---

## What this repository is

- **Course:** *GitHub Fundamentals and Copilot*, one day, four modules.
- **Audience:** software developers, DevOps engineers, and technical leads who write or review code.
  - They are comfortable in at least one language and have basic Git.
  - They can read Python but don't need to write it fluently. Never stop to teach Python or FastAPI.
  - No prior Copilot experience is assumed.
- **Goal:** use GitHub Copilot effectively and responsibly in the editor, on GitHub.com, and in the terminal, plus the GitHub fundamentals that Copilot work depends on.
- **Scope and sources:**
  - The course follows Microsoft's **GH-300** (GitHub Copilot) content on Microsoft Learn: the study guide's skills measured as of 2026-08-07 (page updated 2026-11-30), and the *GitHub Copilot Fundamentals* learning paths, Parts 1 and 2.
  - It adds the **GH-900** (GitHub Foundations) topics that Module 1 covers.
  - It supports GH-300 preparation. `docs/README.md` maps each GH-300 skill domain to its chapters.
- **Source of record:** `outline/md/GitHub_Fundamentals_and_Copilot_Outline.md`, the customer's course sheet. The original PDFs are kept, git-ignored, in `courseware/outline/source/`.
- **Delivery:** instructor-led, from one slide deck.
  - Each of the four modules has a short demo, in VS Code, the Copilot CLI, or both, followed by a hands-on lab on the student's machine in the version the student chooses.
  - The GitHub flow, Codespaces, and Copilot on GitHub.com are taught on the slides, with no demo.
  - The docs are a reference.
- **Environment (students):**
  - **Account:** a company GitHub account, GitHub Enterprise Cloud and possibly an Enterprise Managed User, with a Copilot **Business** or **Enterprise** seat.
  - **Before class** they set up their machine from the Student Machine Setup sheet: VS Code 1.150 or later (Copilot is built in) with the Python extension, Python 3.11 or later with `py` and pip, Git 2.48 or later, and access to PyPI. For the CLI versions of the labs, the Copilot CLI (with Node.js 22 or later, or from WinGet).
  - **The client's admin** enables features from the GitHub Admin Setup sheet. Copilot in the IDE is required, with a fast and a reasoning model enabled. The Copilot CLI is needed for the CLI versions of the labs. Agent mode and MCP servers are strongly recommended for the optional tasks. Copilot in the cloud (chat on GitHub.com and the cloud agent), code review, Spaces, and Codespaces aren't used in class.
- **Environment (class files):**
  - `courseware/utils/release.sh` builds the class zip, `github-fundamentals-and-copilot.zip`, from committed `main`, leaving out the paths in `courseware/utils/release-exclude.txt`. These are maintainer and instructor files, and the sources and handouts students don't need:
    - `.claude/`, the root `.github/`, `.gitattributes`, `.gitignore`
    - `AGENTS.md`, `AGENTS.course.md`, `CLAUDE.md`, `standards/`
    - `courseware/utils/`, `courseware/validations/`, `courseware/instructor/`, `courseware/apps/`
    - the slide and outline `utils/`, and `courseware/slides/pptx/`
    - the two setup sheets (Markdown and PDF), which the coordinator sends before class, and the slides and outline READMEs
  - The zip's files sit at its root, with LF line endings.
  - `courseware/utils/build_site.py` lays the zip out for students:
    - What the repo keeps in `courseware/` sits at the zip's root, so every path in the course reads `$HOME\copilot-class\activities\…`.
    - `slides/` and `outline/` each hold only `index.html` and a PDF: the page is the deck or the course outline itself in HTML, with a link to its PDF.
    - Every Markdown page outside the stage and `assets/` folders becomes an offline HTML page, with a menu (Home, Outline, Docs, Slides, Demos, Activities), a heading list, a search box, highlighted code, and working links. The menu lists each demo and activity by name, with no link, and under it a **VS Code** link (`README.md`) and a **Copilot CLI** link (`README-CLI.md`).
    - No CDN or third-party script.
    - The stage folders keep their Markdown.
  - The instructor downloads the zip from the course repository's release and shares it with the class (file share, LMS, or email).
  - In the welcome block, students extract it to `$HOME\copilot-class`, open its `index.html`, and confirm the Copilot sign-in in VS Code. There's no in-class setup page or setup check: the Student Machine Setup sheet covers the machine before class, and each lab's **Setup** section sets up its folder.
  - Students open one stage folder at a time (an activity's `end\`, or a demo's `live\` to repeat a demo), never `$HOME\copilot-class` itself or a folder above a stage folder, because Copilot would read the solutions.
- **Environment (instructor):**
  - `courseware/utils/deploy.sh` builds the zip and creates or refreshes the **course repository** `COURSE_ORG/COURSE_REPO` (private): the whole repository as one commit, the zip as its only release, and a validations run.
  - The instructor runs each demo in its `live/` folder from the class zip, on an account in an organization with a Copilot Business or Enterprise plan, Copilot in the IDE with agent mode, the **Copilot CLI** (installed and signed in, for the CLI trails), **MCP servers in Copilot** (Demo 04), and `strictPluginOnlyCustomization` off (the Teaching Guide's demo preparation).
- **The lab rule:**
  - Each `end/` or `live/` folder is set up once with `py -m venv .venv` and `.venv\Scripts\python -m pip install -r requirements.txt`.
  - After that, the terminal runs only `.venv\Scripts\python -m pytest` (Lab 03 adds coverage flags) and `.venv\Scripts\python -m fastapi dev src/<package>/main.py`, one command per block, each followed by its macOS form (`.venv/bin/python`). In a CLI version, a second terminal also runs `copilot`.
  - Files are created and edited in the editor or by Copilot.
  - No lab and no demo uses git.

This is a **content repository**. "Correctness" means:

- pedagogical soundness;
- currency about fast-moving products;
- internal consistency and conformance to the conventions below;
- for the code:
  - both base apps pass Ruff and their tests and keep their latent items latent;
  - every activity's `begin/` and `end/` equal the lab app, and every demo's `start/` and `live/` equal the demo app;
  - every `solution/` and `completed/` passes Ruff and its tests;
  - each lab's behavior-change tests fail against the untouched lab app.

---

## Repository map

```
/
├── README.md                 # Landing page: the day, outline summary, courseware links
├── LICENSE
├── images/                   # The README's logo
├── AGENTS.md                 # GENERATED from AGENTS.course.md + standards/AGENTS.base.md (do not hand-edit)
├── AGENTS.course.md          # ⭐ SOURCE: this course profile
├── CLAUDE.md                 # Shim: imports @AGENTS.md
├── standards/                # Shared cross-course standards (don't edit for this course)
├── .claude/                  # Maintainer skills and agents: review-course, fix-course, deploy-course
├── .github/
│   ├── copilot-instructions.md        # Thin pointer to AGENTS.md
│   └── workflows/validations.yml      # Runs the validations harness
└── courseware/
    ├── apps/
    │   ├── caselaw-app/      # ⭐ Case Law Research Service (labs) → every activity's begin/
    │   └── docket-app/       # ⭐ Court Docket Service (demos) → every demo's start/
    ├── instructor/TEACHING-GUIDE.md   # The day plan, block map, demo preparation, watch-outs, product checks
    ├── instructor/DEPLOYMENT-GUIDE.md # deploy.sh: the class zip and the course repo; stage folders; rehearsal
    ├── docs/                 # 4 module folders (module-01..04), one chapter per outline bullet; README.md is the TOC + GH-300 map
    ├── demos/                # 4 demos NN-slug/ (README.md, start/, live/, completed/, [assets/])
    ├── activities/           # 4 labs NN-slug/ (README.md, begin/, end/, solution/, [assets/])
    ├── slides/               # md/ (one deck: GitHub-Fundamentals-and-Copilot-Slides.md) → pptx/, pdf/ (generated); utils/
    ├── outline/              # md/ (outline + 2 setup sheets) → pdf/ (generated); utils/; source/ (git-ignored PDFs)
    ├── diagrams/             # svg/ (diagram-builder source) → png/ (scale 2), pdf/; README.md index
    ├── utils/                # deploy.sh; release.sh + release-exclude.txt + build_site.py; sync_stages.py; pin_requirements.py
    └── validations/          # pytest harness: apps · integrity · chain · links · generated · style
```

---

## The day layout

[`courseware/instructor/TEACHING-GUIDE.md`](courseware/instructor/TEACHING-GUIDE.md) is authoritative.

| Block | Module | Deck · Demo · Lab |
|---|---|---|
| 0 | Welcome and class files | welcome slides; the class zip and the Copilot sign-in, no slides |
| 1 | 1. GitHub Copilot Foundations and the Editor: GitHub essentials, how Copilot works, responsible AI | deck |
| 2 | 1. continued: Copilot in the editor | deck · demo 01 · activity 01 |
| 3 | 2. Prompt Engineering and Context | deck · demo 02 · activity 02 |
| 4 | 3. Testing, Documentation, and Copilot on GitHub.com | deck · demo 03 · activity 03 |
| 5 | 4. The Copilot CLI, Customization, and Team Management | deck |
| 6 | 4. continued, and the wrap-up | demo 04 · activity 04 · summary and wrap-up |

Class times live only in the root `README.md`: they're the official times for each delivery. No other file states a clock time or a minute budget. Product facts that are durations (a codespace's 30-minute idle stop, the 59-minute Actions session, Actions minutes) are fine, and so is the outline's "Duration" line, which is the customer's course sheet.

**Labs:**

- 3 or 4 required tasks.
- Optional tasks come after the required ones and aren't counted in a block.
- No minutes on a task or anywhere else in a lab.

**Numbering:** Module *N* ↔ outline Module *N* ↔ `docs/module-NN-*` ↔ the deck's `# Module N: …` section ↔ demo `NN` ↔ activity `NN`.

---

## Pedagogical spine

### Progression

The day moves from the platform to the tool, then from the tool to the team:

- **Module 1:** how work moves through a GitHub repository, how Copilot works, its responsible use, and Copilot in the editor (writing, explaining, and debugging).
- **Module 2:** prompting and context.
- **Module 3:** testing and documenting in the editor, then Copilot on GitHub.com.
- **Module 4:** Copilot in the terminal, customizing and extending Copilot for a project, and managing it for an organization.

**No repetition across labs.** Each lab practices its own module's skill. A later lab reuses an earlier technique only as a step: for example, Lab 04 uses a test-generation prompt only to show a path-specific instruction taking effect.

### What students can rely on, and what may be off

| Feature (Business policy) | Used in | How the course treats it |
|---|---|---|
| Copilot in the IDE: inline suggestions and NES (with the seat), chat (Ask) and inline chat (**Copilot Chat in the IDE**) | every lab's required tasks | Required: the Admin Setup sheet asks for it. VS Code's `CopilotNextEditSuggestions` device policy can turn NES off, so a step that uses NES must also work with ghost text or inline chat |
| Agent mode in the IDE (and Plan) | optional tasks in Labs 01, 02, 03, and Lab 04's optional MCP task; demos 01, 02, and 04 | Strongly recommended. When GitHub's agent mode policy or VS Code's `ChatAgentMode` device policy turns it off, Agent disappears and Ask plus the deprecated Edit remain |
| MCP servers in Copilot | optional task in Lab 04; demo 04 | Strongly recommended. Off unless an administrator enables it, or the enterprise's default policy for new features and clients turns it on. The Copilot CLI applies it too |
| Copilot CLI | the required tasks of every lab's CLI version (`README-CLI.md`); every demo's CLI trail | Needed for the CLI versions. Where it's off, the student does the lab's VS Code version. The GitHub Copilot app has its own policy |
| Copilot in the cloud (chat on GitHub.com and the cloud agent), Copilot code review, Spaces, Codespaces | no demo or lab | Taught on the slides and in the docs. Students whose organization allows them can try them after class in a repository of their own organization |

**Required tasks must work without the optional features:**

- Where a required step in a VS Code version is easier in Agent, it still uses Ask, inline chat, or ghost text.
- A CLI version's required tasks need only the Copilot CLI policy, and stay in manual approval: no autopilot or allow-all.
- The Agent version of the same work is the optional task.
- Every optional task opens with one line: "Do this task if your organization enables <feature>."

### The two lab apps

| | **Case Law Research Service** (labs) | **Court Docket Service** (demos) |
|---|---|---|
| Package | `caselaw` (`src/caselaw/`) | `dockets` (`src/dockets/`) |
| Source → copies | `courseware/apps/caselaw-app/` → every activity's `begin/` | `courseware/apps/docket-app/` → every demo's `start/` |
| Where it runs | each activity's `end/` folder, from the class zip | each demo's `live/` folder, from the class zip |
| Domain | courts, cases, canonical citations, citing treatments, a citator signal, case search | matters, docket entries, response deadlines computed from court rules |

**Shape (both apps):**

- **Stack:** Python 3.11 or later (`requires-python = ">=3.11"`, Ruff's `target-version = "py311"`), FastAPI, Pydantic v2, pydantic-settings, SQLAlchemy 2.1 (sync) on SQLite, pytest, Ruff. The lab app adds pytest-cov.
- **Install:** pip installs every package from the committed `requirements.txt` (every package pinned, development tools included, no hashes).
  - There is no build backend.
  - pytest finds the package through `pythonpath = ["src"]`.
  - `fastapi dev` loads it from its path.
- **Layers:** `api/` → `services/` (rules as small ordered pure functions in `*_rules.py`) → `repositories/` → `models.py`. Alongside them:
  - `domain/` (errors, and in the lab app the citation parser);
  - `config.py` (pydantic-settings);
  - `clock.py` (the injected UTC clock);
  - `seed.py` (synthetic data).
- **Project docs:** `docs/ARCHITECTURE.md` and four ADRs in `docs/adr/` are the standards a change must follow. `tests/test_conventions.py` checks what can be checked mechanically.
- **Project files:**
  - `.github/workflows/ci.yml` (Python 3.11, pip install, Ruff, format, pytest, approved dependencies)
  - `.github/pull_request_template.md`
  - `dependency-policy.toml` with `scripts/check_dependencies.py`
  - `README.md` (each command in its own `powershell` block)
  - `CHANGELOG.md`
- **Codespaces:** the docket app also has `.devcontainer/devcontainer.json`, as a real project would; no demo uses it.

**Keep the themes separate.** Labs use only the Case Law service and demos only the Docket service. Docs and slides may use either, one domain per example.

**The apps look like real projects.**

- No course scaffolding inside them: no `TODO`s, hints, or mention of labs, students, or defects. Copilot reads all of it as context.
- **No AI customization files in the base apps:** no `.github/copilot-instructions.md`, `AGENTS.md`, `CLAUDE.md`, `.github/instructions/`, `.github/prompts/`, `.github/skills/`, `.github/agents/`, `.mcp.json`, or `.vscode/`. Lab 04 and Demo 04 add them.
- **Synthetic data only:**
  - Fictional jurisdictions (Westmark, Calder), parties, judges, attorneys, docket numbers, and reporters (`Wm.`, `Wm. App. 3d`, `Cald. App.`).
  - No real case, person, court, or legal product.

**Latent items in the lab app.** Never reveal one in docs, slides, code comments, the app's own docs, or another lab, and never fix one in the base app:

| Item | Where | Lab |
|---|---|---|
| A search's `decided_to` date is documented as inclusive, but the filter uses `<`, so a case decided on the end date is missing | `repositories/cases.py` (`_conditions`) | 01 debugs it |
| An `overruled` treatment from a *lower* court than the cited case's court yields `negative`; the documented rule says `caution` | `services/citator_rules.py` | 03's edge-case tests find it |
| `domain/citations.py` and `services/citator_rules.py` have thin test coverage | `tests/` | 03 raises it |

**Settled answers for the labs.** Solutions and READMEs must agree with these.

- **Lab 01:**
  - The end date is inclusive; the fix is `<=`. The regression test lives in `tests/test_search_dates.py`.
  - `GET /courts/{court_id}/cases` lists that court's cases, newest first, paginated like `/cases` (`limit`, `offset`, `total`), with 404 `court_not_found`. Its tests live in `tests/test_court_cases_api.py`.
- **Lab 02:** `GET /cases/{case_id}/citation?style=full|short&pin=<page>` returns `{"case_id", "style", "citation"}`. The formats come from the examples in the lab's `assets/citation-examples.md`, and both formatters live in `domain/citations.py` (ADR 0001).
  - **Full:** `<title>, <citation>[, <pin>] (<court abbreviation> <year>)`. For a supreme-court case whose reporter names the court (`Wm.`, `Cald.`), the parenthetical holds only the year.
  - **Short:** `<first party>, <volume> <reporter> at <pin>`, where the first party is the title before ` v. `. Short without `pin` is 422 `pinpoint_required`.
  - A `pin` before the first page is 422 `pinpoint_before_first_page`; an unknown `style` is 422.
  - The tests live in `tests/test_case_citation.py`.
- **Lab 03:**
  - Rule 1 checks court levels: an overruling from a lower court is `caution`. The test that shows it lives in `tests/test_citator_edge_cases.py`.
  - The parser tests live in `tests/test_citations.py`.
  - Docstrings go in `domain/citations.py`, plus an API section in the README and a CHANGELOG entry.
- **Lab 04:** the solution adds:
  - `.github/copilot-instructions.md` (under 60 lines, pointing at the ADRs);
  - `.github/instructions/tests.instructions.md` (`applyTo: "tests/**"`);
  - `.github/skills/new-endpoint/SKILL.md` (adds an endpoint the team's way);
  - `.github/agents/adr-reviewer.agent.md` (read-only tools; reviews a change against the ADRs).

  The optional MCP and CLI tasks add nothing to `solution/`.
- **Notes:** every lab writes `notes/NN-<slug>.md`; `solution/notes/` holds a realistic example.

**Behavior-change tests.** The validations run each lab's behavior-change test files against the untouched lab app and require them to fail by failing tests, not by a collection error:

- Lab 01: `test_search_dates.py` and `test_court_cases_api.py`.
- Lab 02: `test_case_citation.py`.
- Lab 03: `test_citator_edge_cases.py`.

Demos may declare their own.

### Demos (4) and activities (4)

- **Slugs.** Activities:
  - `01-explore-and-extend-the-service`
  - `02-build-a-feature-with-structured-prompts`
  - `03-test-the-service-with-pytest`
  - `04-customize-copilot-for-the-project`

  Demos:
  - `01-up-and-running`
  - `02-structured-prompts`
  - `03-tests-and-docs`
  - `04-customizing-copilot`
- **An activity folder** holds `README.md` (VS Code), `README-CLI.md` (Copilot CLI), and three whole copies of the Case Law app, plus `assets/` if the lab needs one:
  - `begin/`, byte-identical to `courseware/apps/caselaw-app/`;
  - `end/`, byte-identical to `begin/`, where the student works;
  - `solution/`, one good answer.
- **A demo folder** holds `README.md` (VS Code trail), `README-CLI.md` (Copilot CLI trail), `start/` (the docket app), `live/` (equal to `start/`; the instructor works here), and `completed/` (the authored end state, also the fallback).
- **Editing stages.** Edit only the base apps, `solution/`, and `completed/`, then rebuild the other stages with `courseware/utils/sync_stages.py`. The stage folders hold no local state (`.venv`, caches, `*.db`, `.coverage`).
- **Python and pip, no uv.**
  - Each `end/` or `live/` folder gets its `.venv` from `py -m venv .venv` (or `python -m venv .venv` without `py`) and its packages from `.venv\Scripts\python -m pip install -r requirements.txt`. Module 1's *Your Lab Environment* chapter (14) gives both.
  - The oldest Python is `MIN_PYTHON` (3.11) in `courseware/validations/support.py`.
  - Maintainers regenerate `requirements.txt` with `courseware/utils/pin_requirements.py`. Maintainers keep uv for their own tools.
  - The style gate fails on a uv command or file named anywhere in `courseware/` outside the `utils/` folders, `validations/`, and the Deployment Guide.
- **Assets.** `assets/` holds files a lab or demo needs that the app doesn't have, such as the citation examples. Both READMEs show each asset verbatim as a fenced block to paste.
- READMEs judge outcomes (**Expected:**, **Good:**), never exact AI output. Test counts are reference counts.
- Activities have no Stretch goals; their optional tasks are feature-gated, not extra challenges. No optional task's result is in `solution/`, and each optional task says so.

### Currency

This course is about products that ship weekly, so **currency is the biggest accuracy risk.** Verify every product claim before asserting it, against:

- docs.github.com/copilot and blog.github.com/changelog
- code.visualstudio.com/docs (agent topics live under `/docs/agents/` and `/docs/agent-customization/`) and code.visualstudio.com/updates
- github.com/github/copilot-cli
- learn.microsoft.com (the GH-300 and GH-900 study guides and learning paths)
- docs.python.org and pip.pypa.io

Prefer describing behavior over quoting button labels. **Where GH-300 material describes something that has since changed, teach the current behavior and add one line that starts `For the exam:` stating what the exam material says.**

As of the last verification (2026-12-14):

- **VS Code** (1.150, 2026-12-09; the course is checked on 1.150, and the setup sheet asks for 1.150 or later):
  - **Copilot in VS Code:** built in since 1.116 (2026-04-15).
    - The bundled extension (`GitHub.copilot-chat`, shown as GitHub Copilot) needs no install, and `code --list-extensions` doesn't list it. Students sign in with their company GitHub account.
    - The standalone GitHub Copilot extension (`GitHub.copilot`) is deprecated.
    - The only extension students install is Python (`ms-python.python`). A dev container's `customizations.vscode.extensions` lists `ms-python.python` only.
  - **Harnesses:** the chat's **Session Target** picker chooses a harness.
    - The **Copilot** harness is the default.
    - **Local** is deprecated and will be removed in February 2027.
    - Admins can allow third-party harnesses with `vscode.allowedHarnesses`; `vscode.temporaryAllowLocalHarness: false` blocks the Local, Claude, and Codex harnesses.
  - **Agents:** **Ask**, **Agent**, **Plan** (`/plan`).
    - **Edit** mode was deprecated and hidden in 1.110, and its setting was removed in 1.126. It still shows, with Ask, when agent mode is off (GitHub's agent mode policy, or VS Code's `ChatAgentMode` device policy); the Copilot harness stays available then.
  - **Permissions:** **Manual permissions** (default), **Assisted permissions**, **Allow all**. **Autopilot** is a separate mode that keeps the agent working across turns.
    - The permissions picker has a **Sandboxing for terminal** toggle. On Windows the agent terminal sandbox is experimental (`chat.agent.sandbox.enabledWindows`) and blocks outbound network.
  - **Inline chat:** **Ctrl+I** in the editor (a diff to **Keep** or **Undo**) and in the terminal (a command to **Run** or **Insert**).
  - **Inline suggestions:** ghost text (**Tab** accepts, **Ctrl+Right** accepts a word).
    - **Next edit suggestions** (NES): **Tab** goes to the edit and **Tab** again accepts it.
    - Settings: `github.copilot.enable`, `github.copilot.nextEditSuggestions.enabled`. VS Code device policy: `CopilotNextEditSuggestions`.
  - **Context in the Copilot harness:**
    - Supported: a file or folder picked after typing `#`, `#selection`, drag and drop, the **Add Context** (**+**) button (files, folders, issues, pull requests, screenshots), and pasted text or URLs.
    - Local-only: `@` chat participants (`@workspace`, `@vscode`, `@terminal`), `#codebase`, `#fetch`, `#<symbol>`, and the terminal, Problems, and Source Control pickers.
    - A response opens with a collapsed **Completed *n* steps** line listing what it read.
  - **Slash commands:** `/plan`, `/compact`, `/clear`, `/fork`, `/automate` (Agents window), and `/<skill-name>`. Typing `/` lists what the harness offers.
    - `/explain`, `/fix`, `/tests`, `/doc` aren't documented for the Copilot harness (2026-12-12). The labs don't depend on them, and the docs describe them as what the Local harness and other IDEs offer.
  - **Instructions:**
    - `.github/copilot-instructions.md` or `AGENTS.md` always apply. In a multi-root session they load only from the default folder.
    - `.github/instructions/*.instructions.md` apply when their `applyTo` glob matches the files in play.
    - Neither applies to inline suggestions.
    - Create one with **Chat: Open Customizations** → **Instructions** → **+** next to **Workspace**, or by prompt.
  - **Prompt files:** `.github/prompts/*.prompt.md` are legacy and run only in the Local harness; skills replace them.
  - **Skills:** `.github/skills/<name>/SKILL.md`.
    - Frontmatter: `name` (lowercase letters, numbers, and hyphens; matches the folder) and `description`; optional `argument-hint`, `user-invocable`, `disable-model-invocation`.
    - Invoked as `/<name>`, or loaded automatically when the description matches.
    - The same skills serve the Copilot CLI, Copilot code review, and the cloud agent.
  - **Custom agents:** `.github/agents/<name>.agent.md`, chosen from the agents dropdown.
    - Frontmatter: `name`, `description`, `tools` (read-only: `['read', 'search']`), `model`.
    - `handoffs` is Local-only.
  - **MCP:** the Copilot harness reads a workspace-root `.mcp.json` (`mcpServers`) and `~/.copilot/mcp-config.json`. It doesn't read `.vscode/mcp.json` (the deprecated Local harness's file), though VS Code forwards that file's servers that need no input variables.
    - The GitHub MCP server is remote at `https://api.githubcopilot.com/mcp/`, with OAuth sign-in.
    - Managed settings: `chat.mcp.access`, `allowedMcpServers`, `deniedMcpServers`.
  - **Models:** the picker offers specific models and **Auto** (one model per request; it can favor efficiency, balance, or intelligence). Where dynamic Auto tiers are on (`chat.copilot.dynamicAutoTiers.enabled`) and the account has a Copilot Fusion tier, **Copilot Fusion** takes Auto's place: it chooses one model or orchestrates several for a task, at Standard, High, or Max effort, for more credits. Business admins choose which models are enabled; preview models start disabled.
- **Copilot CLI** (1.0.109 checked locally, and 1.0.125 installed locally on 2026-12-14, the current release; its changelog removes none of the commands below):
  - **Install:** `npm install -g @github/copilot` (Node.js 22+) or `winget install GitHub.Copilot`.
  - **Sign-in:** `copilot` then `/login`, or `copilot login` (browser flow on a desktop).
  - **Modes and approvals:**
    - Interactive, or `-p` for one prompt.
    - Modes interactive, plan, autopilot (**Shift+Tab**). In `/model`, Auto is listed as **Copilot Fusion** in local sessions.
    - Approvals (`copilot help permissions`): **Yes** (this once); **Yes, and don't ask again for <command> in this repo**, saved for the repository or folder in `~/.copilot/permissions-config.json` and kept in later sessions (offered for the session instead where there's no location to save); **No, and tell Copilot what to do differently**. Read-only commands run without a prompt; since 1.0.125, heredocs, `case` statements, and some PowerShell method calls go through approval.
    - Permission modes (`copilot help config`, `defaultPermissionMode`): **manual** approval (the default: write and command requests prompt, read-only requests run), **assisted** (a model reviews each request, approves the ones it judges safe, and asks about the rest; it isn't a security boundary), and **allow-all**. `/permissions` switches the mode. A new interactive session starts in manual unless an eligible organization makes assisted the starting mode.
    - `/reset-allowed-tools` clears session approvals, turns off allow-all, and clears saved approvals. `--allow-tool`/`--deny-tool`.
  - **Commands:** `/model`, `/agent`, `/skills`, `/mcp`, `/instructions`, `/init` (writes `.github/copilot-instructions.md`), `/context`, `/usage`, `/review`, `/diff`, `/delegate` (sends the session to the cloud agent, which opens a pull request; `--base` sets the target branch), `/resume`, `/clear` and `/new` (each starts a new conversation; `/new worktree` starts one in a new Git worktree and leaves the current conversation and its working directory as they are). `copilot --connect <id>` reopens a remote session. Cloud-sandbox sessions start with `copilot --cloud` (documented; experimental in the CLI, and not in 1.0.109's `--help`) and need the **Copilot in the cloud** policy; interactive ones use assisted permissions by default. The course teaches `/delegate` on the slides and in the docs.
  - **Decision models** (public preview, 2026-12-12): they answer structured yes-no, multiple-choice, and scoring questions through the SDK's `decisions.ask` and `copilot -p --decision`, and don't appear in interactive model pickers. VS Code 1.150 has a matching `ChatSessionsDecisionModels` device policy.
  - **Built in:** the GitHub MCP server, with a subset of tools.
  - **What the CLI versions of the labs rely on** (the docs and a local check on 1.0.109, 2026-12-14):
    - `@path` attaches a file or folder to a prompt (Tab completes it). A leading `!` runs a shell command without the model, and its output isn't added to the conversation.
    - `/ask` and `/btw` answer a side question with no tools and nothing added to the history.
    - `/rewind` or `/undo` (or Esc twice when idle) opens the rewind picker: **Conversation only** or **Conversation + files**. It works in folders that aren't Git repositories. `/diff` reviews changes in the current directory; the docs don't say how it behaves outside Git, so the labs don't use it.
    - Folder trust on first run: **Yes** (this session), **Yes, and remember this folder**, or **No**.
    - Instructions: `/instructions` lists and toggles the files loaded, `.github/instructions/*.instructions.md` (with `applyTo`) included; `copilot instruction list` prints them. Both work in a folder that isn't a Git repository.
    - Skills: a prompt runs one by naming `/<skill-name>`, or Copilot picks one by its description; `/skills` manages them and `copilot skill list` prints them.
    - Custom agents: `.github/agents/<name>.agent.md`, chosen with `/agent` or `copilot --agent <name>`. Documented tool aliases: `read`, `edit`, `search`, `execute` (`shell`), `agent`, `web`, `todo`. With `tools: ['read', 'search']`, Lab 04's `adr-reviewer` read the ADRs in a non-Git copy of its solution, reported the ADR 0001 line, and changed nothing (0.09 AI Credits, Auto as Copilot Fusion).
  - **Customization it reads:**
    - instructions: `.github/copilot-instructions.md`, `.github/instructions/`, `AGENTS.md`, and others;
    - skills: `.github/skills/` and personal ones;
    - agents: `.github/agents/`.
  - **Policy:** the **Copilot CLI** policy governs it.
    - The **GitHub Copilot app** (the desktop app, GA 2026-06-17) has had its own **GitHub Copilot app** policy since 2026-07-27, on by default. An organization can allow one without the other.
    - The CLI applies the **MCP servers in Copilot** policy: where it's off, workspace servers and the CLI's built-in GitHub MCP server don't start.
- **Copilot on GitHub.com:**
  - **Copilot in the cloud** (paid plans since 2026-10-28; entry points github.com/copilot, the Copilot panel, and the **Agents** tab). It answers questions about repositories, issues, pull requests, and files, and can plan and open pull requests.
    - **Policy:** one **Copilot in the cloud** policy covers chat on GitHub.com, chat in GitHub Mobile, assigning work to the cloud agent, and starting cloud-sandbox sessions from the Copilot CLI and the GitHub Copilot app; it replaced the separate policies, including "Copilot in GitHub.com". On Business and Enterprise it's on by default for licensed members; where no administrator has set it, the enterprise's default policy for new features and clients can decide it. An administrator can turn it off or limit **Repository access** (organization **Settings → Copilot → Cloud**; all repositories by default), and an enterprise can block it.
    - Don't name a Spaces policy until a hands-on check confirms one.
  - **PR summaries:** the Copilot icon in the description editor → **Summary**. Start from a blank description.
  - **Code review:**
    - Request it from **Reviewers** → Copilot, with effort levels Lite, Balanced (default), Max (preview), and Adaptive (preview). Automatic review comes from a user's settings (not for managed users) and from rulesets.
    - It reads `copilot-instructions.md`, `.github/instructions/` (`excludeAgent`), root `AGENTS.md`, and skills, from the head branch. The 4,000-character limit was removed on 2026-06-12.
    - It comments, and approves only if **Copilot approvals** are enabled (off by default). Since 2026-10-28 an approval from Copilot can count toward required reviews.
    - It costs AI Credits plus Actions minutes.
    - **Severity filter** (GA 2026-12-09; Pro through Enterprise): a repository admin chooses, under the repository's **Settings → Copilot → Code review**, which comments Copilot posts: all comments (the default), medium and high, or high only.
    - Dependency vulnerability and license compliance scans entered public preview on 2026-12-03: off by default, turned on per organization or repository, for extra AI Credits. Only secondary write-ups confirm this; check the changelog before teaching it.
    - **Policies:** the **Copilot code review** policy covers code review and PR summaries. Its settings: whether members without a Copilot license can use it; whether licensed members' reviews bill to the member or the organization (the organization from 2026-12-30 unless an owner chose otherwise); whether only authorized users can trigger it; and whether Copilot may approve.
  - **Cloud agent:**
    - Start a task by assigning an issue to Copilot (**Assignees**), from the **Agents** tab, or with `/task` in chat.
    - It works on one `copilot/` branch. An assigned issue opens a draft pull request on its own; a task from the **Agents** tab opens one when asked; `/task` opens one as it works. Iterate with `@copilot` in pull request comments.
    - Workflows wait for **Approve and run workflows**. The approval of the person who asked doesn't count toward required reviews.
    - Sessions started by assigning an issue or with `@copilot` run on GitHub Actions and are set up with `copilot-setup-steps.yml`. Cloud-sandbox sessions (the default where a choice is offered) skip those steps, and interactive ones use assisted permissions by default. Both use the firewall allowlist.
    - On Business and Enterprise, the cloud agent is part of the **Copilot in the cloud** policy, which is on by default for licensed members. An administrator can turn it off or limit it to selected repositories. It costs AI Credits plus Actions minutes or cloud-sandbox compute.
  - **Spaces:** github.com/copilot/spaces (repositories, files, issues, pull requests, text, uploads), shared within an organization. Used from VS Code through the GitHub MCP server. GA.
  - **Spark** has been retired: no new apps after 2026-08-04. GH-300 still lists it; teach it with a `For the exam:` line.
- **Plans and billing:**
  - Plans: Free, Student, Pro, Pro+, Max, **Business** ($19 per user per month, 1,900 AI Credits per user, pooled) and **Enterprise** ($39, 3,900).
  - Since 2026-10-28, eligible enterprises can also get **Copilot access**: included with GitHub Enterprise Cloud licenses ($0 per seat) or as **Copilot Standalone** ($10 per user per month), with no included AI Credits.
  - Usage-based billing in **AI Credits** (1 credit = $0.01) since 2026-06-01. Paid usage beyond the allowance is on unless an admin turns off the paid-usage policy.
  - Business and Enterprise add content exclusion, audit logs, policy management, an organization-wide public-code filter (also called duplicate detection; on an individual plan, each user sets it), and intellectual property indemnity.
    - **Indemnity:** if a third party claims that Copilot's unmodified output infringes their rights, GitHub defends the customer, subject to the agreement. Since 2026-04-03 the conditions don't require the public-code filter set to Block; the filter stays available, and it doesn't apply to the cloud agent. Source: Microsoft's Customer Copyright Commitment Required Mitigations page (`https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/customer-copyright-commitment`), under GitHub offerings; the Copilot Trust Center FAQ still shows the conditions from before April 2026.
    - For the exam: GH-300 material says the indemnity applies only when **Suggestions matching public code** is set to Block.
  - Teach models by tier and family; name specific models only in dated tables.
- **Policies:**
  - Organization: **Settings → Copilot → Policies** and **Models**. Enterprise: **AI controls → Copilot → Features & clients**.
  - An enterprise setting of enabled or disabled can't be overridden by an organization.
  - **Default policy for new features and clients** (GA 2026-10-22). Preview features stay opt-in.
  - **MCP servers in Copilot** is off unless an administrator enables it, or the enterprise's default policy for new features and clients turns it on.
  - **Agent mode:** organization owners control it with GitHub's agent mode policy on the **Policies** page (enterprise: **AI controls**), which GitHub's policy reference calls "Copilot Agent Mode in IDE Chat".
    - On managed devices VS Code also has the `ChatAgentMode` device policy (Group Policy, a macOS profile, or `/etc/vscode/policy.json`), which sets `chat.agent.enabled`.
    - `CopilotNextEditSuggestions` is a VS Code device policy too, not a GitHub policy.
  - **Customization sources:** the enterprise managed setting `strictPluginOnlyCustomization` (2026-11-16) blocks skills, custom agents, hooks, MCP servers, and executable Copilot extensions from user and project sources for Business and Enterprise members.
    - On managed devices VS Code has the matching device policy `ChatStrictPluginOnlyCustomization`. VS Code documents it as blocking workspace instructions too, which GitHub's changelog doesn't list.
    - Lab 04's required tasks need both off, and the Admin Setup sheet says so. Whether the instruction files from Lab 04's Tasks 1 and 2 load with either one on is a Teaching Guide product check.
- **Data:**
  - Code completions and chat in the IDE, the Copilot CLI, and the GitHub Copilot app: prompts and suggestions aren't retained by default.
  - A model outside GitHub's data retention agreement: its provider keeps prompts and outputs for its safety classifiers. On Business and Enterprise such a model stays off until an administrator enables it.
  - Copilot on GitHub.com and in GitHub Mobile: kept for the life of the account.
  - Where an administrator sets the **Store local sessions in the Cloud** policy (at least "View from cloud"), CLI and app sessions also sync to GitHub; otherwise they stay local. The CLI keeps each session on disk, unencrypted, under `~/.copilot/session-state/` until deleted.
  - Business and Enterprise data isn't used to train models.
  - For the exam: GH-300 material says prompts and suggestions on GitHub.com and in GitHub Mobile are kept for up to 28 days.
  - Cite the Copilot Trust Center (`https://copilot.github.trust.page`) and the Microsoft Learn GH-300 module.
  - Content exclusion (Business and Enterprise) covers agent mode, the CLI, the Copilot app, the cloud agent, and code review. It isn't a security boundary.
- **Audit and metrics:**
  - Audit log: filter `action:copilot` (agent activity: `actor:Copilot`), 180 days; prompts aren't logged.
  - Usage metrics dashboards and the REST API `/orgs/{org}/copilot/metrics/reports/...` (API version 2026-03-10). From the 2026-12-10 reports, code review no longer counts as cloud agent activity, and 28-day totals mix old and corrected counts until the earlier days age out.
    - From the 2026-12-11 changelog: each code review counts once in `session_count`, and the AI adoption phases move to v2 in January 2027 (`ai_adoption_phase.version` = `v2`). The next currency pass checks Module 4's *Audit Logs and Usage Reporting* chapter against v2.
  - Seat management: `/orgs/{org}/copilot/billing/seats`, `selected_users`, `selected_teams`.
- **Codespaces and EMU:**
  - Organization-owned codespaces are paid by the organization when enabled.
  - github.dev (press `.`) has no terminal.
  - Managed users can't create public content or collaborate outside the enterprise, and can create codespaces only for organization repositories.
- **Closing keywords:** close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved. They link only when the pull request targets the default branch.
- **GH-300:**
  - Study guide skills measured as of 2026-08-07. The domains:

    | Domain | Weight |
    |---|---|
    | Responsible AI | 15 to 20% |
    | Copilot features | 25 to 30% |
    | Data and architecture | 10 to 15% |
    | Prompt engineering and context | 10 to 15% |
    | Developer productivity | 10 to 15% |
    | Privacy, content exclusions, and safeguards | 10 to 15% |

  - Microsoft Learn course GH-300T00 and learning paths *GitHub Copilot Fundamentals* Part 1 and Part 2.
- **Lab stack** (frozen for delivery on 2026-12-05: every pin released on or before 2026-11-28):
  - Python 3.11 or later; the validations run every final stage on 3.11 and 3.15.
  - Packages: `fastapi[standard]` 0.165.0, `pydantic` 2.14.4, `pydantic-settings` 2.16.3, `sqlalchemy` 2.1.9, `pytest` 9.2.0, `ruff` 0.17.6, and `pytest-cov` in the lab app.
  - `requirements.txt` pins what uv resolves with `--exclude-newer 2026-11-29T00:00:00Z` (`courseware/validations/pinning.py`, written by `courseware/utils/pin_requirements.py`).
  - Actions are pinned to `actions/checkout@v7.0.1` and `actions/setup-python@v7.1.0` with `python-version: "3.11"`.
  - Never add a dependency to an app or a stage folder beyond these.

---

## Course-specific conventions

- **Docs:**
  - **Layout:** four module folders, `docs/module-NN-<slug>/`, each holding `NN-slug.md` chapters, one per outline bullet, numbered within the module. Module 1 also holds *Your Lab Environment* (chapter 14, before the editor chapters).
  - **Index:** `docs/README.md` is the single index and ends with the GH-300 domain map.
  - **GH-300 and GH-900 topics** the outline doesn't name are folded into the nearest chapter:
    - Markdown, templates, github.dev, and Projects in brief; the Copilot app, the suggestion lifecycle; output ownership and the public-code filter; Copilot Edits, agent sessions and sub-agents, legacy modernization (Module 1);
    - sample data (Module 2);
    - security and performance suggestions; Spark (Module 3);
    - the GitHub MCP server; code review policies, subscription management with the REST API (Module 4).
  - **Code ⇒ docs ⇒ slides:** every technique a demo or lab teaches has a doc chapter, and every demo's technique is in its module's section of the deck.
- **Activities:**
  - **`README.md` order:**
    1. `# Activity NN: <Title>`
    2. **Setup**, right under the versions line: open the stage folder (Windows and macOS paths), open a terminal, then the Windows commands (`py -m venv .venv`, `.venv\Scripts\python -m pip install -r requirements.txt`) and the macOS commands (`python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`), one per block, and one note: without `py`, `python -m venv .venv`; on macOS, `python3 --version` must show 3.11 or later
    3. **Objective**, **Prerequisites**, **Skills Practiced**
    4. any inputs (examples to paste)
    5. **Instructions:**
       - the fixed opening paragraph;
       - `### Task N: <title>`, each with numbered steps and **Expected:**, and collapsed hints that solve a real sticking point;
       - `### Optional Task: <title> (<feature>)`, each opening with "Do this task if your organization enables <feature>.";
       - the line "When you're done, email your instructor."
    6. **Requirements** (checklist), **Reference**, **Glossary**
  - **The fixed opening paragraph:** "Do this work in this activity's `end` folder, open in Visual Studio Code ([VS Code](#glossary)). It holds the Case Law Research Service as the team has it. `solution/` shows one good answer: the same folder at the end of this activity. Copilot's output varies, so compare what it covers, not how it's written."
  - **Task 1's first step** runs `.venv\Scripts\python -m pytest -q` in the terminal from **Setup**.
  - **Length:** 1,000 to 1,600 words of prose (code blocks excluded), 3 or 4 required tasks.
  - **Students write every prompt that does the work.**
    - The step gives the parts, then a sample in a collapsed `<details><summary>Possible prompt</summary>` block, as a fenced `text` block indented 3 spaces under the numbered step.
    - Outside a Possible prompt block, a `text` block is a one-line fixed input.
  - **Terminal blocks:** only the setup commands, `.venv\Scripts\python -m pytest …`, `.venv\Scripts\python -m fastapi dev …`, and, in a CLI version, `copilot …`. One command per block. After **Setup**, every `.venv\Scripts\python` block is labeled **Windows** (PowerShell) and followed by the same command with `.venv/bin/python`, labeled **macOS** (zsh), in a `bash` block. A prose mention of a command the reader runs adds the macOS form in parentheses. No git and no file-system commands. A CLI slash command is inline code, or a one-line `text` block.
  - **Varying behavior:** where Copilot's behavior varies, the step's **Expected:** says what to keep, undo, or steer.
  - Don't print a value before the step that asks the student to work it out. No example reveals a latent item before its lab.
  - **Versions line:** under the H1, a tagline names the page's version and links the other: `README.md` has `**VS Code version** · [Copilot CLI version](README-CLI.md)` and `README-CLI.md` has `[VS Code version](README.md) · **Copilot CLI version**`. Demos use the same line. It's navigation, so the acronym rule starts after it.
- **Activities, Copilot CLI version (`README-CLI.md`):**
  - Same order, length, rules, and title as `README.md`; the versions line says which version it is.
  - The same tasks, **Expected:** outcomes, settled answers, test counts, and notes file as the VS Code version, so either version reaches `solution/`. Task titles and steps change where the surface does.
  - **Prerequisites** add the Copilot CLI installed from the Student Machine Setup sheet and the **Copilot CLI** policy, and point to the VS Code version where either is missing.
  - **The fixed opening paragraph:** "Do this work in this activity's `end` folder, open in Visual Studio Code ([VS Code](#glossary)), with the Copilot command-line interface ([CLI](#glossary)) running in a VS Code terminal. It holds the Case Law Research Service as the team has it. `solution/` shows one good answer: the same folder at the end of this activity. Copilot's output varies, so compare what it covers, not how it's written."
  - **Task 1:** the same first step as the VS Code version (run the tests in the terminal from **Setup**). The next step opens a second terminal (**Terminal > New Terminal**), runs `copilot`, trusts the folder, and signs in with `/login` if asked. Tests run in the first terminal and the CLI in the second; a lab that keeps the service running starts it in a third.
  - **Surfaces:**
    - Ask becomes a question in the interactive session that names its files with `@path` mentions and says not to change files; the student answers **No** to any edit request. `/ask` can't read files, so it never stands in for Ask.
    - Ghost text, next edit suggestions, and inline chat become a prompt in the session.
    - Keep and Undo become the approval prompt: **Yes**, or **No, and tell Copilot what to do differently**. `/rewind` (Conversation + files) undoes a turn's edits; it works in folders that aren't Git repositories.
    - The model picker becomes `/model`, and the credits a response used come from `/usage`.
    - `/instructions`, `/skills`, and `/agent` show which customizations loaded.
  - The session stays in manual approval: no autopilot, `/allow-all`, or "don't ask again" approvals in required tasks.
  - Instruction files, skills, and agents load when a session starts, so after adding one a lab exits with `/exit` and runs `copilot` again.
- **Demos:**
  - **`README.md` order:**
    1. `# Demo NN: <Title>`
    2. **Setup**, right under the versions line: open the `live` folder (Windows and macOS paths), open a terminal, then the Windows commands (`py -m venv .venv`, `.venv\Scripts\python -m pip install -r requirements.txt`) and the macOS commands (`python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`), one per block, and one note: without `py`, `python -m venv .venv`; on macOS, `python3 --version` must show 3.11 or later
    3. **Concept**
    4. **Before the demo** (one line on what VS Code has open)
    5. **Demo trail**
    6. **If Copilot does something different**
    7. **How it relates to the activity**
    8. **Reference**, **Glossary**
  - **Steps:**
    - Numbered steps with no time budgets.
    - A step that prompts names the surface (inline chat, Ask, Agent, Plan) and the model tier, gives the exact prompt as a fenced `text` block, then a blank line and **Good:** bullets.
    - **Every prompt is pre-written** and every piece of code or file content is a fenced block. No optional or conditional steps: the demo organization has every feature on.
  - **Terminal blocks:** the lab commands only, each in its Windows and macOS forms as in the activities, plus `copilot …` in a CLI trail. Prompts and file content (Demo 04's instructions and skill) keep the project's Windows commands.
  - The fallback for a demo step that goes wrong is the same file in `completed/`, pasted into `live/`. The trail has no lines to say and no teaching commentary.
  - **The CLI trail (`README-CLI.md`):** the same order, end state, and title as the VS Code trail; the versions line says which version it is. **Before the demo** says VS Code has `live` open with its `.venv` set up, one terminal for the lab commands, and a second running `copilot` in `live`. A prompting step names the CLI mode (interactive or plan) and the model tier, and a demo may use autopilot or `/allow-all` only where its VS Code trail uses Agent with the same freedom.
- **Prompt and paste blocks aren't hard-wrapped.** A `text` or `markdown` block holds each paragraph, list item, or field on one line, so it pastes into a chat as written.
- **Attaching files to a chat.**
  - A step attaches each file by typing `#` in the chat box and picking it, or with the **Add Context** button, or by drag and drop.
  - Possible prompts and demo prompts name files by path in plain text, with no `#file:` or `#folder:` strings. The docs describe attaching context the same way.
  - In the Copilot CLI, a prompt attaches a file or folder with an `@path` mention inside the prompt, so CLI prompts name their files as `@src/caselaw/...`.
- **Acronyms and the glossary.**
  - Every demo and activity README, the two indexes included, writes out each acronym at its first use in prose, with the acronym linked to the file's glossary, e.g. `Model Context Protocol ([MCP](#glossary))`.
  - Text inside code blocks and inline code is left as written.
  - The file ends with `## Glossary`: one bullet per acronym it uses, in alphabetical order, as `- **MCP** (Model Context Protocol): <definition>.`, with the same definition in every file.
- **Title separators are colons:** `# Demo NN: <Title>` and `# Activity NN: <Title>`, the same in both versions, with nothing in parentheses.
- **Outline and setup sheets:**
  - The sources are `outline/md/GitHub_Fundamentals_and_Copilot_Outline.md` (the course sheet's words), `Student_Machine_Setup.md`, and `GitHub_Admin_Setup.md`, which build to `outline/pdf/`. In the class zip the outline is `outline/index.html` (in HTML, linking its PDF), beside its PDF; the setup sheets stay out.
  - Edit the Markdown and regenerate; never hand-edit a PDF.
  - The customer's original PDFs stay git-ignored in `courseware/outline/source/`.
- **Slides:**
  - **One deck:** `slides/md/GitHub-Fundamentals-and-Copilot-Slides.md`, which builds `slides/pdf/GitHub-Fundamentals-and-Copilot-Slides.pdf`, the class zip's one slide PDF.
  - **At most 75 content slides** (`##` headings), counting welcome, diagram, demo, Your Turn, and summary slides. `#` dividers aren't content slides; keep them to the welcome, one per module, a few topic groups inside Modules 1, 3, and 4, and one `# Demo & Practice` per module.
  - **No slides on setup:** nothing on getting the class zip, a lab folder's `.venv` or `pip install`, or signing in. Block 0 gets the class files and the sign-in done without slides (the Teaching Guide's Block 0), and each lab's **Setup** section sets up its folder.
  - **Front matter:** `title: GitHub Fundamentals and Copilot`, `subtitle: Course Slides`, `author: Modules 1 to 4`.
  - **Structure:** `# Welcome` (goal and audience, the day, how the labs work), then for each module `# Module N: <Title>`, its topic slides, and the ending `# Demo & Practice` → `## Demo NN: …` → `## Your Turn: Activity NN` → `## Module N Summary`.
  - **Course name:** the footer (`COURSE` in `slides/utils/preprocess.mjs`) carries it.
  - **Code colours:** `slides/utils/courseware.css` sets the syntax colours for the light code blocks and the dark terminal blocks separately (`--tok-*`), each at least 6:1 against its background.
  - **No emoji in the deck.** After regenerating, run the validations: the **generated** gate fails on a clipped slide and on a PDF that no longer matches the deck.
- **Diagrams:**
  - Built with the **diagram-builder** MCP tool and named `NN-slug` (NN = module).
  - Committed as `svg/` (the source with the embedded model; never hand-edit), `png/` (scale 2, what content embeds), and `pdf/`.
  - **Docs:** embed with `![alt](../../diagrams/png/NN-slug.png)` plus an italic `*Figure: …*` caption.
  - **Slides:** a `## Title` slide holding only `![w:1000](../../diagrams/png/NN-slug.png)`.
  - Register each one in `diagrams/README.md`.
- **Validations** (`courseware/validations/`, pytest, run with uv on temporary copies; every app and final stage runs in a venv made with only the venv module and pip):
  - **apps:**
    - Ruff, format, tests, and the dependency check on Python 3.11;
    - `requirements.txt` matches what `pinning.py` compiles;
    - no `uv.lock`, `.python-version`, or build backend;
    - no AI customization files.
  - **integrity:**
    - folder counts and names; an activity holds `README.md`, `README-CLI.md`, and three non-empty stages, and a demo its two READMEs and three stages;
    - each asset appears verbatim in both READMEs, and every stage path a README names exists;
    - terminal blocks hold allowed commands only (`copilot …` only in a CLI version or an optional task);
    - each README opens with **Setup** (the Windows, then the macOS setup commands), and every later `.venv\Scripts\python` block is followed by its macOS form;
    - each README opens with its versions line;
    - multi-line `text` blocks in an activity sit in a Possible prompt block, and each optional task names its feature;
    - each activity has 3 or 4 `### Task N: <title>` headings numbered from 1, and no minute budget, `**Time:**` line, or "about N minutes";
    - index row counts: 4 activities, 4 demos, 4 modules in `slides/README.md`;
    - one deck, with at most 75 content slides, the four `# Module N:` dividers, a demo and a Your Turn slide per module, and no setup terms (the class zip, `-m venv`, `pip install`);
    - no minute budget in the deck, no minutes on The Day or a Your Turn slide, and no clock time on The Day;
    - the class zip leaves out only maintainer and instructor files, the setup sheets, and the slides and outline READMEs.
  - **chain:**
    - every `begin`/`end` equals the lab app, and every `start`/`live` equals the demo app;
    - every `solution/` and `completed/` holds its base app's `requirements.txt` and passes Ruff, the format check, the dependency check, and the tests on 3.11, plus the tests on 3.15;
    - each lab's behavior-change tests fail on the lab app;
  - **links:**
    - relative links and images resolve;
    - the class zip built with `build_site.py` has no `courseware/` or `setup/` folder, holds only `index.html` and the PDF in `slides/` and in `outline/` (the deck and the outline in HTML, each linking its PDF), keeps Markdown only in the stage and `assets/` folders, lists each demo and activity in its menu with a **VS Code** and a **Copilot CLI** link, and every link and anchor in its pages resolves;
    - every diagram has svg, png, and pdf.
  - **generated:** the deck's PDF has one page per slide holding that slide's words; the outline PDFs hold their Markdown's words.
  - **style:**
    - no em dashes;
    - no emoji in the deck;
    - no uv outside the allowed places;
    - **no client name**: hashed terms, checked over every tracked file.
  - **How to run:** `uv run --project courseware/validations pytest courseware/validations`.
  - **Changing an app, a `solution/` or `completed/` file, or a README means re-running the harness and keeping it green.** Run `courseware/utils/pin_requirements.py` first for a dependency change, and `courseware/utils/sync_stages.py` for a stage change.
- **Platform voice:**
  - Windows and PowerShell for the labs and demos.
  - Lab folders are set up with `py -m venv .venv` and `.venv\Scripts\python -m pip install -r requirements.txt`.
  - Lab commands are `.venv\Scripts\python -m pytest -q` and `.venv\Scripts\python -m fastapi dev src/<package>/main.py`.
  - macOS appears in the setup material and in the demo and activity READMEs, where every command the reader runs has a macOS form beside the Windows one. Linux appears only in the setup material.
- **Git in the course:**
  - Students need Git on PATH and learn the GitHub flow in Module 1, but no lab runs git.
  - Maintainers work on `main` unless told otherwise.
  - Every commit is the course author's own, with no co-author trailers.
- **Teaching Guide** (`courseware/instructor/TEACHING-GUIDE.md`): the block map (the block order and what each block covers, with no clock times or minutes), demo preparation (the instructor machine, the demos' `live` folders, the Copilot CLI for the CLI trails, and the policies they need), and logistics (setup risks, policy-disabled features, pre-delivery product checks, known issues), not teaching advice.
- **Deployment Guide** (`courseware/instructor/DEPLOYMENT-GUIDE.md`):
  - deploying the course repo with `courseware/utils/deploy.sh` (a single `initial commit`, force-pushed on redeploy, with the class zip as its only release);
  - sharing the class zip;
  - preparing the stage folders;
  - rehearsing.

---

<!-- ===== Shared cross-course standards (standards/AGENTS.base.md) ===== -->

<!--
  SHARED COURSEWARE STANDARDS: the reusable [PATTERN] base for every course in this
  training program. It is combined with a per-course AGENTS.course.md to produce each
  repo's AGENTS.md (run standards/utils/assemble.sh or standards/utils/assemble.ps1).

  Edit CROSS-COURSE conventions here. Edit COURSE-SPECIFIC values in AGENTS.course.md.
  Never edit the generated AGENTS.md directly.

  This base states conventions that hold ACROSS courses and defers concrete structure
  (folder shapes, numbering scheme, how demos and activities relate, theme(s)) to the
  per-course profile. Courses differ: some group docs into module folders, others number
  them flat; some ship one demo per activity, others a single reference app the activities
  build. Read the course profile above for THIS course's specifics; where the profile and
  this base disagree, the profile wins.

  This folder is intended to become a git submodule shared across courses; see
  standards/README.md for how to promote it.
-->

## How the material is organized (the artifact model)

A course in this program is one body of material seen through a few artifact types. **They are
cross-referenced, not independent**: a change to one usually implies a change to others. Not every
course uses every artifact; the course profile says which exist and where they live.

| Artifact | Typical folder | Audience | Purpose |
|----------|----------------|----------|---------|
| **Docs (topics)** | `courseware/docs/` | Student (reference) | The prose "textbook", one chapter per topic |
| **Slides** | `courseware/slides/md/` | Instructor (projected) | The lecture spine, one deck per outline section |
| **Demos** | `courseware/demos/` | Instructor (performs) | Runnable code shown live: per-activity demos or a single reference app (the profile says which) |
| **Activities** | `courseware/activities/` | Student (does) | Hands-on exercises that apply the docs |
| **Assessments** | `courseware/assessments/` | Both | End-of-module formative checks (one exit ticket per module) |
| **Teaching guide** | `courseware/TEACHING-GUIDE.md` | Instructor | Day-by-day flow and the section→demo→activity map (*only if the course has one*) |

### The relationship graph

- **`docs/README.md` is the docs' table of contents.** It lists every chapter in reading order. When
  you add, remove, or renumber a chapter, update it in the same change. Whether chapters are numbered
  flat or grouped into module folders is set by the course profile. Docs are typically **not** referenced
  by number from anywhere else, so renumbering usually touches only the files themselves and this index.
- **`slides/README.md` and `outline/README.md` are the tables of contents for those folders** (parallel
  to `docs/README.md`). `slides/README.md` maps each deck to its outline section; `outline/README.md`
  lists the outline's sections. They describe folder *content*, distinct from the `slides/utils/` and
  `outline/utils/` READMEs, which document the build pipeline. Adding, removing, or renumbering a slide
  deck or an outline section means updating the matching folder README in the same change.
- **Demos and activities teach the same ideas.** *How* they relate is course-specific: some courses pair
  a self-contained demo one-to-one with each activity (same concept, taught on *different content* per
  the profile's themes); others provide a **single reference app** that the activities build up
  incrementally. Follow the course profile: keep whatever pairing and **theme(s)** it names, and don't
  cross themes the profile says to keep separate.
- **Activities may be cumulative, standalone, or a mix**; the course profile says which. **Where a
  cumulative chain exists, each step continues from the previous step's finished state** (whether that is
  a previous activity's `solution/` folder or the shared reference app). **Preserve that chain when
  editing**: a change to an early step ripples forward. Where the profile uses `begin/`/`end/`/`solution/`
  folders, keep `## Stretch goal` sections **additive** (never reflected in `solution/`) so the next
  step's starting point is unaffected.
- **Assessments are keyed to modules, not days.** The `assessments/` suite is one **formative exit
  ticket per module**, indexed by its own `README.md`. Each ticket's questions are grounded in that
  module's docs, so a change to a module's chapters may mean updating its ticket. The number of tickets
  must match the number of modules the profile defines; keep the per-module framing (never "daily/per-day").
  Assessments are for-the-learner-first and **never graded or ranked**.
- **Index tables must agree.** Every index that lists shared material (the root `README.md` outline,
  `docs/README.md`, `activities/README.md`, and (where the course has them) `demos/README.md`,
  `slides/README.md`, `outline/README.md`, `assessments/README.md`, and the teaching guide) describes the
  same material. Treat divergence as a bug. Update only the indexes the course actually has.
- **Cross-link demos and activities back to the docs.** Each demo/activity README should end with a
  *Related reading* (or *Reinforces*) link to its paired doc chapter(s); each assessment ticket draws its
  questions from, and can link back to, its module's doc chapters.

## Writing style

- **Write for experienced readers.** Students are working developers; instructors are experienced
  trainers. Use plain, direct, professional prose, short paragraphs, and small runnable code blocks with
  results shown in `// comments`.
- **Assume the audience's stated starting point** (see the course profile): define jargon the first
  time it appears; don't assume knowledge the profile says they lack.
- **Every sentence earns its place.** Keep a sentence only if the reader needs it to do the task or to
  understand the concept. If deleting it loses nothing, delete it. Say each point once: no introduction
  that previews the body, and no recap that repeats it.
- **Instructor material is steps and facts.** Demo trails, prompt scripts, and guides say what to do,
  what to run, and what the result should be. They don't script what to say ("Say: …"), tell the
  instructor where to point or what to read aloud, explain why a step works as teaching ("key teaching
  beat", "that's the lesson"), or give classroom-management advice (praise, pacing, "protect the
  debrief").
- **Student material is instructions and outcomes.** Tasks, commands, **Expected:** results, and hints
  that solve a real sticking point. No praise or reassurance ("Nice work", "That's fine", "Don't
  worry"), no commentary on the course's design ("The refactor is the vehicle; the skills are…"), and no
  restating what the task already said.
- **No AI-style phrasing.** Avoid:
  - contrast setups used for effect: "It isn't X; it's Y", "X is the appeal, and it's also the trap";
  - slogans and aphorisms: "The cheapest steer is the one you never send", "Git is the safety net that
    never expires";
  - idioms and cute metaphors: "before your coffee's ready", "heroic diff", "stays in its lane", "that's
    a gift", "the payoff", "takes the pressure off", "rides along";
  - filler and signposting: "That's the point", "Here's the thing", "It's worth noting", "simply",
    "just";
  - intensifiers: "really", "actually", "truly", "exactly how";
  - rhetorical questions used as setups;
  - short declarative zingers: a brief sentence placed for punch rather than information, such as an
    opener ("No model wins on all four."), a closer ("The agent decided all of that."), a verdict
    ("That's the bug."), a maxim ("The issue *is* the brief."), or a fragment ("Not two of those.").
    Fold the point into the sentence that explains it, or cut it. Short sentences that state a specific
    fact or give an instruction are fine.
- **No em dashes.** Use a colon, a semicolon, commas, or parentheses, or split the sentence.
  Contractions are fine.
- **Code comments are different.** Comments and Javadoc in lab code explain intent and the non-obvious
  why, fully. This section governs prose, not code.
- **Windows-first platform voice** (see *Platform & tooling* below).

## Authoring conventions per artifact

Match the existing template exactly when adding a new file. The quickest and most reliable way to conform
is to **copy the nearest existing sibling and adapt it**. The profile names the concrete scheme, but the
files on disk are the ground truth.

### Doc chapter (`courseware/docs/…`)
- Single H1 title. Prose-first "textbook chapter" with `##`/`###` structure and `---` horizontal rules
  between major sections.
- Many small, focused fenced code blocks; show output/results as `// comments`.
- **No YAML front matter and no images.** End with a `## Summary` bullet list, and put nothing else
  after the body: no *Best Practices* or *Common Mistakes* sections restating it.
- File it under the numbering scheme the profile defines (flat `NN_topic-slug.md`, or `MM-topic-slug.md`
  inside a module folder) and add it to `docs/README.md` in reading order.

### Activity (`courseware/activities/…`)
- Follow the course profile's activity format. Two common shapes:
  - **Project-folder activities:** a folder with `README.md`, `package.json`, and `begin/`/`end/`/
    `solution/` directories (students work in `end/`; `begin/` is a pristine copy; `solution/` is the
    finished result). Cumulative activities inherit the previous activity's `solution/` as their `begin/`.
  - **Instruction-file activities:** a single `activity_NN.md` of steps that students carry out against a
    shared or scaffolded project (the finished reference living in the course's demo app).
- Optional `## Stretch goal` sections are **additive and must not be reflected in any committed `solution/`**.
- Content uses the **theme(s)** named in the course profile.

### Demo (`courseware/demos/…`)
- A runnable project the instructor performs, using the **theme** named in the course profile. Depending
  on the profile this is either **one self-contained project per activity** (mirroring that activity's
  concept) or **a single reference application** the activities build toward. Include a `README.md`
  (concept + the demo steps + how it relates to the activities, and a *Related reading* link to the doc)
  and keep it runnable (`npm start` / `ng serve`, and any tests green).

### Exit ticket (`courseware/assessments/module-NN-exit-ticket.md`)
- **One per module** (`NN` = the module number), plus an `assessments/README.md` indexing the suite. The
  count of tickets must equal the number of modules the profile defines.
- **Formative and non-punitive:** ~5 minutes, **not graded**, anonymous is fine. Never rank or score.
- Structure: an H1 title (`# Module <N> Exit Ticket: <Module Title>`), a scope + `~5 minutes · Not
  graded` line, then **Quick Recap** (exactly 3 questions: a mix of multiple
  choice, short answer, and one "explain in your own words", all **grounded in that module's actual
  docs**, with no invented content), a **Muddiest Point** prompt, a **Connect It** prompt (tie to the
  learner's prior work or the course's running project), and a **collapsed Instructor Answer Key**
  (`<details>`) that, for open-ended questions, says *what to listen for* rather than one right answer.
- Follow *Writing style*. Run at the **end of each module**, not per day.

### Slide deck (`courseware/slides/md/NN-Section-Name-Slides.md`; see *The build pipelines*)
- YAML front matter (`title`, `subtitle`, `author`) → title slide.
- Authored in a plain, tool-agnostic convention that the pipeline's `preprocess.mjs` maps to Marp:
  `#` = section-divider slide (title only); `##` = content slide (bullets/code/tables beneath it are its
  body). You do **not** hand-write Marp front matter or `---` separators; the preprocessor adds them.
- **No `---` rules, no images**: headings alone drive slide breaks. Keep bullets terse.
- **All content must fit on its slide.** Marp does not shrink to fit, so content taller than the slide is
  clipped. The theme comfortably holds ~9 bullets or a ~16-line code block; split an overflowing slide
  into two `##` slides. Verify by eye after regenerating (the rendered PDFs are the check).
- **Code/terminal blocks** are styled by the theme as bordered, smaller-monospace boxes. Use normal
  fenced code blocks with a language tag.
- **One deck per outline section.** Name files so they sort in outline order; the pipeline merges PDFs
  in filename order.

## Platform & tooling

- **Primary teaching platform is Windows.** Terminal examples default to **PowerShell**.
- **Runnable folders are small npm projects.** Static folders serve with `http-server` (`npm start`);
  script folders run with Node (`npm start`); Angular/CLI projects use `ng serve` / `ng test`.
- **Containers run on Docker Desktop** for the build pipelines (Docker Engine is fine on Linux). The
  image definitions are named `Dockerfile`; the `convert.*` wrappers call `docker` directly and fail
  fast with a clear message if Docker is missing or not running. Do not reintroduce podman.
- **Line endings:** files executed *inside* the Linux build containers (`entrypoint.sh`, `*.mjs`,
  `convert.sh`, `Dockerfile`) are forced to **LF** via each `utils/.gitattributes`. Do not let them
  become CRLF.

## The build pipelines (md → pdf)

The course has two **containerized `md → pdf` toolchains**: one for **slides**
(`slides/utils/`) and one for the **outline** (`outline/utils/`). Both are **file-driven**, share a
`marpteam/marp-cli` base image, and are built and run the same way with Docker:

```bash
./convert.sh              # macOS/Linux: build image (first run) + convert
./convert.sh --no-build   # re-convert only
```
```powershell
.\convert.ps1             # Windows (PowerShell 7+)
.\convert.ps1 -NoBuild    # re-convert only
```

- **Slides:** `slides/md/*.md` → *(preprocess.mjs)* → Marp → `slides/pptx/*.pptx` + `slides/pdf/*.pdf`
  → a merged all-decks PDF (filename set by `COMBINED_NAME` in `slides/utils/entrypoint.sh`). Theme lives
  in `slides/utils/courseware.css`.
- **Outline:** `outline/md/*.md` → *(marked + puppeteer-core / headless Chrome)* → `outline/pdf/*.pdf`.
- **Generated `pptx`/`pdf` outputs are never hand-edited**; edit the Markdown source and re-run the
  pipeline. Docker Desktop must be installed and running.

## Working rules for an agent editing this repo

1. **The outline is the source of record.** Its PDF (which the root `README.md` links to) is
   **generated** from the outline Markdown via the containerized toolchain: edit the `.md` and
   regenerate; **never hand-edit the PDF.** `docs/README.md`, the root `README.md` outline, and the
   folder `README.md` indexes are the maps. Reconcile them last.
2. **Conform to the nearest sibling.** Copy an existing file/folder of the same type and adapt; do not
   invent a new structure. *Authoring conventions per artifact* plus the course profile are the checklist.
3. **Keep the index tables in sync.** Any add/remove/renumber of a doc, activity, demo, assessment,
   slide deck, or outline section means editing every index that lists it (only those the course has).
   Divergence is a defect. Keep exactly one assessment ticket per module and keep the framing per-module
   (not per-day).
4. **Preserve the theme(s)** the course profile names (and any separation it requires).
5. **Preserve any cumulative activity chain** the profile describes.
6. **Keep content current:** verify version-specific claims with a quick web check against the course
   profile's currency baselines.
7. **Never hand-edit generated outputs** (`pptx/`, `pdf/`, `AGENTS.md`); edit the source and re-run the
   pipeline or assembler.
8. **Follow *Writing style*:** plain and direct, no instructor scripts or teaching commentary, no
   AI-style phrasing; define jargon on first use.
9. **Renumbering docs** touches the files (and their module folders, if any) and `docs/README.md`; docs
   are not referenced by number/path elsewhere. Renumbering an activity/demo means renaming its folder/file
   and updating its README index (and keeping any demo↔activity numbering the profile requires aligned).

## Adapting the standards to a course

- **Course-specific values** (title, audience, day layout, themes, currency, the repo map, numbering
  scheme, how demos/activities relate, filenames) live in `AGENTS.course.md`. **Cross-course conventions**
  live here in `standards/AGENTS.base.md`.
- After editing either source, regenerate the combined `AGENTS.md` with `standards/utils/assemble` (see
  `standards/README.md`). `CLAUDE.md` imports the generated `AGENTS.md`; the Copilot instructions point at
  it; Codex, Grok, Cursor, Gemini and other tools read `AGENTS.md` natively.
- When re-deriving a sibling course, **re-build the repository map, numbering scheme, and demo/activity
  model from what is actually on disk**, because courses differ structurally. Do not carry over structure that
  isn't present, and update the course profile before assuming any layout.
