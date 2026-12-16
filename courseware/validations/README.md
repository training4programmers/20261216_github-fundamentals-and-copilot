# Validations

A pytest harness that checks the courseware's own invariants. It works on temporary copies of the lab
apps, so nothing is written into `courseware/`.

## Run it

From the repository root (needs uv, which the maintainers' tools use; students never do). The first run
downloads Python 3.11 and 3.15 if uv doesn't find them, and the apps' packages into plain venvs that
only the venv module and pip make, as students make them:

```powershell
uv run --project courseware/validations pytest courseware/validations
```

One gate at a time:

```powershell
uv run --project courseware/validations pytest courseware/validations/test_chain.py
```

`.github/workflows/validations.yml` runs the same suite on every push and pull request that touches
`courseware/`.

## The gates

| File | Checks |
|---|---|
| `test_apps.py` | Both lab apps (`caselaw-app` for the activities, `docket-app` for the demos), installed with pip from `requirements.txt` on Python 3.11: Ruff, the format check, the approved-dependency check, and the tests; `requirements.txt` pins what `pinning.py` compiles from `pyproject.toml` today; each app is a pip project for Python 3.11 (no `uv.lock`, `.python-version`, or build backend; `requires-python`, Ruff's target, and pytest's `pythonpath` set); no AI customization files in either app (`.github/copilot-instructions.md`, `AGENTS.md`, `.github/instructions|prompts|skills|agents/`, `.mcp.json`, `.vscode/`, and the like) |
| `test_integrity.py` | Four activities and four demos (`01` to `04`) with the agreed slugs; an activity holds `README.md` (VS Code), `README-CLI.md` (Copilot CLI), `begin/`, `end/`, `solution/`, and optional `assets/`; a demo holds the same two READMEs, `start/`, `live/`, `completed/`, and optional `assets/`; every `assets/` file shown verbatim in both READMEs; every stage path either README names exists; each of the 16 READMEs has the exact versions tagline as the first line under its H1 (`**VS Code version** · [Copilot CLI version](README-CLI.md)` in `README.md`, `[VS Code version](README.md) · **Copilot CLI version**` in `README-CLI.md`), and a title that follows the pattern and is the same in both versions (`# Activity NN: <Title>` or `# Demo NN: <Title>`, nothing in parentheses; NN is the folder's number); each README's first section is `## Setup`, holding the Windows setup commands and then the macOS ones (`python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`), one per block, and after it every `.venv\Scripts\python` block is followed by the same command with `.venv/bin/python`; terminal blocks hold allowed commands only (`py -m venv .venv`, the pip install, their macOS forms, `.venv\Scripts\python -m pytest` or `-m fastapi dev`, and a `copilot` command: only in an `### Optional Task:` section of an activity's `README.md`, anywhere in a `README-CLI.md`, never in a demo's `README.md`); each shell block in an app or stage README holds one command; every multi-line `text` block in an activity README (both versions) sits in a **Possible prompt** block; every optional task, in both versions, names its feature and opens with "Do this task if your organization enables"; every activity README, in both versions, has 3 or 4 `### Task N: <title>` headings numbered from 1, and no minute budget (`(NN min)`, a `**Time:**` line, or "about N minutes"), since class times live only in the root `README.md`; one deck (`GitHub-Fundamentals-and-Copilot-Slides.md`) with at most 75 content slides, the four `# Module N:` dividers, a demo and a *Your Turn* slide per module, no setup terms (the class zip, `-m venv`, `pip install`), no minute budget such as `(NN min)`, no minutes on *The Day* or a *Your Turn* slide, and no clock time on *The Day*; four module folders of docs, every chapter in `docs/README.md`; one row per item in each index table (4 activities, 4 demos, 4 modules in `slides/README.md`, one per diagram); the class zip (`courseware/utils/release.sh`) leaves out only the files `release-exclude.txt` lists and keeps the course content |
| `test_chain.py` | Every activity's `begin/` equals `caselaw-app`, every demo's `start/` equals `docket-app`, and every `end/` and `live/` equals its first stage; every `solution/` and `completed/` holds its base app's `requirements.txt`, installs with only the venv module and pip, and passes Ruff, the format check, the dependency check, and the tests on Python 3.11, and the tests on Python 3.15; the behavior-change tests (`BEHAVIOR_TESTS` in `support.py`) fail on the untouched base app by failing tests, not by a collection error. A slug folder that doesn't exist yet skips; one that exists without its stage folders fails |
| `test_links_and_style.py` | Every relative link and image resolves, and a file in the class zip links only to files in it (Markdown inside the stage folders, `assets/`, and the apps is skipped); the class zip's pages, built with `courseware/utils/build_site.py`: no `courseware/` or `setup/` folder, `slides/` and `outline/` holding only their `index.html` (the deck or the outline in HTML, linking its PDF) and that PDF, Markdown only in the stage and `assets/` folders, a menu that lists each demo and activity with a link to its VS Code and its Copilot CLI version, and every link and anchor in the HTML pages and the search index resolves; every diagram has svg, png, and pdf; no em dashes in any Markdown file; no emoji in the deck; no uv command or file named anywhere in `courseware/` outside the maintainers' `utils/` folders, `validations/`, and the Deployment Guide; no tracked text file contains a term the course must never name (the client and its products), checked by SHA-256 hash so the list names nothing, and a failure gives only the file and line |
| `test_generated.py` | The generated PDFs match their Markdown: the deck's PDF has one page per slide (the title page, then one per `#` or `##` heading) holding that slide's words, so a PDF older than the deck fails, and so does a clipped slide, whose cut-off words never reach the PDF; each outline PDF (the outline and the two setup sheets) holds its Markdown's words. A failure names the page and the words; rebuild with the folder's `utils/convert.ps1`, and split a slide whose words are still missing |

**Changing an app, a `solution/` or `completed/` file, or a README means re-running the harness (after
`uv run --project courseware/validations python courseware/utils/sync_stages.py` for a stage change)
and keeping it green.** After changing a dependency pin in `pyproject.toml`, first run
`uv run --project courseware/validations python courseware/utils/pin_requirements.py`, which writes
each base app's `requirements.txt` into the app and every final stage built from it.
