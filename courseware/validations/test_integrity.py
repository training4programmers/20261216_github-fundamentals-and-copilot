"""Gate: the courseware has the shape the course profile describes, and its indexes agree."""

import re
import subprocess
from pathlib import Path

import pytest

from support import (
    ACTIVITY_SLUGS,
    APPS,
    COURSEWARE,
    DECK,
    DEMO_SLUGS,
    KINDS,
    MAX_CONTENT_SLIDES,
    MODULES,
    REPO,
    STAGES,
    fenced_blocks,
    fenced_blocks_with_language,
    files_under,
    in_release,
    release_exclusions,
    repo_files,
    source_files,
    staged,
)

FOLDER_NAME = re.compile(r"^\d\d-[a-z0-9-]+$")
SHELL_LANGUAGES = {"powershell", "pwsh", "ps1", "bash", "sh", "shell", "console", "cmd", "bat"}


def subfolders(kind: str) -> list[str]:
    root = COURSEWARE / kind
    return sorted(p.name for p in root.iterdir() if p.is_dir()) if root.is_dir() else []


# Every activity and demo has two READMEs: the VS Code version and the Copilot CLI version.
README_NAMES = ("README.md", "README-CLI.md")


def readme_text(folder: Path, name: str = "README.md") -> str:
    readme = folder / name
    assert readme.is_file(), f"{folder.relative_to(COURSEWARE).as_posix()} has no {name}"
    return readme.read_text(encoding="utf-8")


def activity_readmes() -> list:
    """(slug, README name) for each README of each activity, with ids like `01-x/README-CLI.md`."""
    return [
        pytest.param(slug, name, id=f"{slug}/{name}")
        for slug in ACTIVITY_SLUGS
        for name in README_NAMES
    ]


def skip_unless_written(folder: Path) -> None:
    """The folder tests skip a slug whose folder is missing; the slug test names it."""
    if not folder.is_dir():
        pytest.skip(f"{folder.relative_to(COURSEWARE).as_posix()} isn't written yet")


@pytest.mark.parametrize(("kind", "slugs"), [("activities", ACTIVITY_SLUGS), ("demos", DEMO_SLUGS)])
def test_course_folders_are_exactly_the_agreed_slugs(kind: str, slugs: tuple[str, ...]) -> None:
    folders = subfolders(kind)
    assert folders == sorted(slugs), (
        f"missing: {sorted(set(slugs) - set(folders))}; unexpected: {sorted(set(folders) - set(slugs))}"
    )
    assert all(FOLDER_NAME.match(name) for name in folders)


# An activity holds its two READMEs and three stage folders, and a demo the same with its own stage
# names; assets/ is optional in both.
@pytest.mark.parametrize("stage", staged(), ids=lambda s: s.id)
def test_stage_folders_are_complete_and_not_empty(stage) -> None:
    skip_unless_written(stage.path)
    for name in README_NAMES:
        assert (stage.path / name).is_file(), f"missing {name}"
    allowed = {*README_NAMES, "assets", *stage.stages}
    names = {p.name for p in stage.path.iterdir()}
    assert names <= allowed, f"unexpected: {sorted(names - allowed)}"
    for name in stage.stages:
        assert (stage.path / name).is_dir(), f"missing {name}/"
        assert source_files(stage.path / name), f"{name}/ is empty"


# Folders whose assets/ hold text to paste: the activities and the demos.
PASTE_FOLDERS = [("activities", slug) for slug in ACTIVITY_SLUGS] + [
    ("demos", slug) for slug in DEMO_SLUGS
]


def folder_id(folder: tuple[str, str]) -> str:
    return "/".join(folder)


@pytest.mark.parametrize(("kind", "slug"), PASTE_FOLDERS, ids=[folder_id(f) for f in PASTE_FOLDERS])
def test_every_asset_appears_verbatim_in_both_readmes(kind: str, slug: str) -> None:
    folder = COURSEWARE / kind / slug
    skip_unless_written(folder)
    assets = folder / "assets"
    if not assets.is_dir():
        pytest.skip("no assets")
    for readme in README_NAMES:
        blocks = [block.strip() for block in fenced_blocks(readme_text(folder, readme))]
        for name, path in files_under(assets).items():
            content = path.read_text(encoding="utf-8").strip()
            assert content in blocks, (
                f"assets/{name} isn't shown verbatim as a fenced block in {readme}"
            )


# A stage path in a README (begin/src/..., solution/tests/...) resolves from the README's folder. The
# stage names belong to the kind: an activity's begin, end, and solution; a demo's start, live, and
# completed. The path starts after a space, quote, or bracket (so ../ links, which the link gate checks,
# and a list such as begin/end/solution are left alone).
def stage_path_pattern(kind: str) -> re.Pattern[str]:
    names = "|".join(STAGES[kind])
    anywhere = "|".join(sorted({n for stages in STAGES.values() for n in stages}))
    return re.compile(rf"(?<![\w/.\\-])(?:{names})/(?!(?:{anywhere})\b)[^\s`)\]\"'<>]+")


@pytest.mark.parametrize("stage", staged(), ids=lambda s: s.id)
def test_every_stage_path_a_readme_names_exists(stage) -> None:
    skip_unless_written(stage.path)
    for name in README_NAMES:
        text = readme_text(stage.path, name)
        refs = {ref.rstrip(".,;:") for ref in stage_path_pattern(stage.kind).findall(text)}
        missing = sorted(ref for ref in refs if not (stage.path / ref).exists())
        assert missing == [], f"{name} names paths that don't exist"


# The terminal commands a README may run, one per code block. Setup is a .venv (py, or python where
# there is no py launcher), then pip; the tests and the app run with that .venv's Python. Each comes
# in a Windows form and a macOS form (python3, .venv/bin/python).
VENV_PYTHON = r"(?:\.venv\\Scripts\\python|\.venv/bin/python)"
WINDOWS_SETUP = ("py -m venv .venv", ".venv\\Scripts\\python -m pip install -r requirements.txt")
MACOS_SETUP = ("python3 -m venv .venv", ".venv/bin/python -m pip install -r requirements.txt")
LAB_COMMAND = re.compile(
    r"^(?:py -m venv \.venv"
    r"|python3 -m venv \.venv"
    rf"|{VENV_PYTHON} -m pip install -r requirements\.txt"
    rf"|{VENV_PYTHON} -m (?:pytest|fastapi dev)\b[^\n;|&]*)$"
)
COPILOT_COMMAND = re.compile(r"^copilot(?: [^\n]*)?$")


def terminal_blocks(markdown: str) -> list[str]:
    """The bodies of the shell code blocks (and of blocks with no language), stripped."""
    return [
        body.strip()
        for language, body in fenced_blocks_with_language(markdown)
        if language in SHELL_LANGUAGES or language == ""
    ]


def sections(markdown: str) -> list[tuple[str, str]]:
    """(heading line, text including the heading) for each section opened by a #, ##, or ### heading;
    lines inside code fences never open one."""
    found: list[tuple[str, list[str]]] = [("", [])]
    fence = ""
    for line in markdown.splitlines():
        marker = re.match(r"\s*(`{3,}|~{3,})", line)
        if marker and not fence:
            fence = marker.group(1)
        elif marker and line.strip().startswith(fence):
            fence = ""
        if not fence and not marker and re.match(r"#{1,3} ", line):
            found.append((line, []))
        found[-1][1].append(line)
    return [(heading, "\n".join(lines)) for heading, lines in found]


def is_optional(heading: str) -> bool:
    return heading.startswith("### Optional Task:")


# An activity's README.md (VS Code) runs lab commands, and a `copilot` command only in an optional
# task; its README-CLI.md runs lab commands or `copilot` in any section.
@pytest.mark.parametrize(("slug", "name"), activity_readmes())
def test_activity_terminal_blocks_hold_one_allowed_command(slug: str, name: str) -> None:
    folder = COURSEWARE / "activities" / slug
    skip_unless_written(folder)
    offenders = []
    for heading, text in sections(readme_text(folder, name)):
        for block in terminal_blocks(text):
            if LAB_COMMAND.match(block):
                continue
            if COPILOT_COMMAND.match(block) and (name == "README-CLI.md" or is_optional(heading)):
                continue
            offenders.append(f"{heading or '(top)'}: {block}")
    assert offenders == []


# A demo's README.md runs lab commands only; its README-CLI.md also runs `copilot`.
@pytest.mark.parametrize(
    ("slug", "name"),
    [pytest.param(s, n, id=f"{s}/{n}") for s in DEMO_SLUGS for n in README_NAMES],
)
def test_demo_terminal_blocks_hold_one_allowed_command(slug: str, name: str) -> None:
    folder = COURSEWARE / "demos" / slug
    skip_unless_written(folder)
    offenders = [
        b
        for b in terminal_blocks(readme_text(folder, name))
        if not (LAB_COMMAND.match(b) or (name == "README-CLI.md" and COPILOT_COMMAND.match(b)))
    ]
    assert offenders == []


# In an app's README, each command has its own terminal block, for copy and paste: one line that
# doesn't start with whitespace (a command's continuation lines are indented).
APP_READMES = [APPS / app / "README.md" for app in KINDS.values()] + [
    stage.path / name / "README.md"
    for stage in staged()
    for name in stage.stages
    if (stage.path / name / "README.md").is_file()
]


@pytest.mark.parametrize("readme", APP_READMES, ids=lambda p: p.relative_to(COURSEWARE).as_posix())
def test_app_readme_terminal_blocks_hold_one_command_each(readme: Path) -> None:
    if not readme.is_file():
        pytest.skip(f"{readme.relative_to(COURSEWARE).as_posix()} doesn't exist yet")
    blocks = [
        body
        for language, body in fenced_blocks_with_language(readme.read_text(encoding="utf-8"))
        if language in SHELL_LANGUAGES
    ]
    assert blocks
    commands = [sum(1 for line in b.splitlines() if line and not line[0].isspace()) for b in blocks]
    assert [block for block, count in zip(blocks, commands, strict=True) if count != 1] == []


# The class zip students extract (courseware/utils/release.sh) leaves out the maintainers' files, among
# them the root agent guides an assistant could read from a stage folder, the instructor guides, the
# base apps, the deck's PowerPoint copy, the two setup sheets the coordinator sends before class, and
# the slides and outline READMEs (the deck's and the outline's own pages open those folders), and
# keeps everything else, the deck and the outline with their PDFs included.
RELEASE_LEAVES_OUT = (
    ".claude",
    "AGENTS.md",
    "CLAUDE.md",
    "courseware/validations",
    "courseware/instructor",
    "courseware/apps",
    "courseware/utils",
    "courseware/slides/pptx",
    "courseware/slides/README.md",
    "courseware/outline/README.md",
    "courseware/outline/md/Student_Machine_Setup.md",
    "courseware/outline/md/GitHub_Admin_Setup.md",
    "courseware/outline/pdf/Student_Machine_Setup.pdf",
    "courseware/outline/pdf/GitHub_Admin_Setup.pdf",
)
RELEASE_KEEPS = (
    "README.md",
    "LICENSE",
    "courseware/activities",
    "courseware/demos",
    "courseware/docs",
    "courseware/slides/md/GitHub-Fundamentals-and-Copilot-Slides.md",
    "courseware/slides/pdf/GitHub-Fundamentals-and-Copilot-Slides.pdf",
    "courseware/outline/md/GitHub_Fundamentals_and_Copilot_Outline.md",
    "courseware/outline/pdf/GitHub_Fundamentals_and_Copilot_Outline.pdf",
    "courseware/diagrams/png",
)


def test_class_zip_leaves_out_only_the_maintainers_files() -> None:
    exclusions = release_exclusions()
    tracked = [p.relative_to(REPO).as_posix() for p in repo_files()]
    for entry in exclusions:
        assert any(n == entry or n.startswith(entry + "/") for n in tracked), (
            f"{entry} matches no file"
        )
        clashes = [
            k
            for k in RELEASE_KEEPS
            if k == entry or k.startswith(entry + "/") or entry.startswith(k + "/")
        ]
        assert clashes == [], f"{entry} would leave course content out of the zip"
    assert [name for name in RELEASE_LEAVES_OUT if in_release(REPO / name)] == []

    # release.sh hands git the same list as exclude pathspecs, which match from the root only; git must
    # pick the files in_release picks.
    def git_files(*pathspecs: str) -> set[str]:
        listed = subprocess.run(
            ["git", "ls-files", "-z", "--", ".", *pathspecs],
            cwd=REPO,
            capture_output=True,
            check=False,
        )
        if listed.returncode != 0:
            pytest.skip("not a git checkout")
        return {n for n in listed.stdout.decode("utf-8").split("\0") if n}

    kept = git_files(*[f":(exclude,literal){entry}" for entry in exclusions])
    assert kept == {n for n in git_files() if in_release(REPO / n)}


# In an activity, students write their own prompts, with a sample in a collapsed "Possible prompt"
# block. Outside one, a text block is a fixed input of one line: a bare command or a short answer.
DETAILS = re.compile(r"<details>\s*<summary>(?P<summary>.*?)</summary>.*?</details>", re.DOTALL)


@pytest.mark.parametrize(("slug", "name"), activity_readmes())
def test_activity_prompts_are_samples_in_a_possible_prompt_block(slug: str, name: str) -> None:
    folder = COURSEWARE / "activities" / slug
    skip_unless_written(folder)
    markdown = readme_text(folder, name)
    outside = DETAILS.sub(
        lambda m: "" if m.group("summary").strip() == "Possible prompt" else m.group(0), markdown
    )
    offenders = [
        body
        for language, body in fenced_blocks_with_language(outside)
        if language == "text" and len(body.strip().splitlines()) > 1
    ]
    assert offenders == []


# Optional tasks are gated on a feature the organization may not enable: the heading names the
# feature, and the section opens by saying so.
OPTIONAL_HEADING = re.compile(r"^### Optional Task: .+ \(.+\)\s*$")
OPTIONAL_OPENING = "Do this task if your organization enables"


@pytest.mark.parametrize(("slug", "name"), activity_readmes())
def test_optional_tasks_name_their_feature(slug: str, name: str) -> None:
    folder = COURSEWARE / "activities" / slug
    skip_unless_written(folder)
    problems = []
    for heading, text in sections(readme_text(folder, name)):
        if not is_optional(heading):
            continue
        if not OPTIONAL_HEADING.match(heading):
            problems.append(f"{heading}: the heading must end with the feature in parentheses")
        body = text.split("\n", 1)[1].strip() if "\n" in text else ""
        if not body.startswith(OPTIONAL_OPENING):
            problems.append(
                f"{heading}: the section must open with '{OPTIONAL_OPENING} <feature>.'"
            )
    assert problems == []


# Class times live only in the root README.md. A lab has 3 or 4 required tasks and states no minute
# budget: no "(NN min)" on a heading, no **Time:** line, and no "about N minutes".
TASK_HEADING = re.compile(r"^### Task (\d+): \S.*$")
MINUTE_BUDGET = re.compile(r"\(\s*\d+\s*min(?:ute)?s?\s*\)", re.IGNORECASE)
ABOUT_MINUTES = re.compile(r"\babout \d+ min(?:ute)?s?\b", re.IGNORECASE)
TIME_LINE = re.compile(r"^\s*\*\*Time:\*\*", re.MULTILINE)


@pytest.mark.parametrize(("slug", "name"), activity_readmes())
def test_activity_has_three_or_four_numbered_tasks_and_no_minutes(slug: str, name: str) -> None:
    folder = COURSEWARE / "activities" / slug
    skip_unless_written(folder)
    markdown = readme_text(folder, name)
    headings = [h.rstrip() for h, _ in sections(markdown) if h.startswith("### Task")]
    assert headings, "no '### Task N: <title>' headings"
    parsed = [TASK_HEADING.match(h) for h in headings]
    bad = [h for h, m in zip(headings, parsed, strict=True) if m is None or MINUTE_BUDGET.search(h)]
    assert bad == [], f"headings that aren't '### Task N: <title>' with no minutes: {bad}"
    numbers = [int(m.group(1)) for m in parsed if m]
    assert numbers == list(range(1, len(numbers) + 1)), f"task numbers {numbers}"
    assert len(numbers) in (3, 4), f"{len(numbers)} required tasks; a lab has 3 or 4"
    assert not TIME_LINE.search(markdown), "the README has a **Time:** line"
    minutes = MINUTE_BUDGET.findall(markdown) + ABOUT_MINUTES.findall(markdown)
    assert minutes == [], f"minute budgets: {minutes}"


# Each README opens with its title, then a tagline that names its version in bold and links the other
# version.
VERSIONS_LINE = {
    "README.md": "**VS Code version** · [Copilot CLI version](README-CLI.md)",
    "README-CLI.md": "[VS Code version](README.md) · **Copilot CLI version**",
}
ALL_READMES = [
    pytest.param(stage, name, id=f"{stage.slug}/{name}")
    for stage in staged()
    for name in README_NAMES
]


def first_lines(markdown: str) -> tuple[str, str]:
    """The H1 line, and the first non-blank line after it ('' where there is none)."""
    lines = markdown.splitlines()
    h1 = next((i for i, line in enumerate(lines) if line.startswith("# ")), None)
    assert h1 is not None, "no H1"
    after = next((line.strip() for line in lines[h1 + 1 :] if line.strip()), "")
    return lines[h1].rstrip(), after


@pytest.mark.parametrize(("stage", "name"), ALL_READMES)
def test_readme_has_the_versions_line_under_its_title(stage, name: str) -> None:
    skip_unless_written(stage.path)
    _, after = first_lines(readme_text(stage.path, name))
    assert after == VERSIONS_LINE[name], f"the first line under the H1 is {after!r}"


# Each README's first section is Setup: the Windows setup commands, then the macOS ones, one per block.
@pytest.mark.parametrize(("stage", "name"), ALL_READMES)
def test_readme_opens_with_setup_for_windows_and_macos(stage, name: str) -> None:
    skip_unless_written(stage.path)
    text = readme_text(stage.path, name)
    sections = re.split(r"^## ", text, flags=re.MULTILINE)
    assert len(sections) > 1 and sections[1].startswith("Setup\n"), "the first section isn't ## Setup"
    assert tuple(terminal_blocks(sections[1])) == WINDOWS_SETUP + MACOS_SETUP


# After Setup, each command that runs the .venv's Python is a Windows block followed by the same
# command in its macOS form.
@pytest.mark.parametrize(("stage", "name"), ALL_READMES)
def test_every_python_command_has_a_macos_form(stage, name: str) -> None:
    skip_unless_written(stage.path)
    sections = re.split(r"^## ", readme_text(stage.path, name), flags=re.MULTILINE)
    blocks = terminal_blocks("".join(sections[2:]))  # after Setup, which its own gate checks
    windows, macos = ".venv\\Scripts\\python ", ".venv/bin/python "
    missing = [
        block
        for i, block in enumerate(blocks)
        if block.startswith(windows)
        and blocks[i + 1 : i + 2] != [macos + block.removeprefix(windows)]
    ]
    assert missing == [], f"no macOS form after {missing}"


# Titles: `# Activity NN: <Title>` and `# Demo NN: <Title>`, the same in both versions, with nothing in
# parentheses (the tagline under it names the version). NN is the folder's number.
@pytest.mark.parametrize(("stage", "name"), ALL_READMES)
def test_readme_title_follows_the_pattern(stage, name: str) -> None:
    skip_unless_written(stage.path)
    h1, _ = first_lines(readme_text(stage.path, name))
    word = "Activity" if stage.kind == "activities" else "Demo"
    number = stage.slug[:2]
    assert re.fullmatch(rf"# {word} {number}: [^()]+", h1), f"{h1!r} isn't '# {word} {number}: <Title>'"
    other, _ = first_lines(readme_text(stage.path, next(n for n in README_NAMES if n != name)))
    assert h1 == other, f"{name} is titled {h1!r}, the other version {other!r}"


def test_the_course_has_one_deck() -> None:
    decks = sorted(p.name for p in (COURSEWARE / "slides" / "md").glob("*.md"))
    assert decks == [DECK.name], f"expected only {DECK.name}, found {decks}"


def deck_headings(markdown: str, level: str) -> list[str]:
    """The deck's `#` (divider) or `##` (content slide) headings, outside code fences."""
    found, fence = [], False
    for line in markdown.splitlines():
        if line.lstrip().startswith("```"):
            fence = not fence
        elif not fence and line.startswith(level + " "):
            found.append(line[len(level) + 1 :].strip())
    return found


def test_deck_has_at_most_75_content_slides_in_four_modules() -> None:
    markdown = DECK.read_text(encoding="utf-8")
    content = deck_headings(markdown, "##")
    assert len(content) <= MAX_CONTENT_SLIDES, (
        f"{len(content)} content slides; the course allows {MAX_CONTENT_SLIDES}"
    )
    modules = [h for h in deck_headings(markdown, "#") if re.match(r"Module \d+: ", h)]
    assert [h.split(":")[0] for h in modules] == [f"Module {n}" for n in range(1, MODULES + 1)]
    for n in range(1, MODULES + 1):
        assert f"Demo {n:02d}: " in "\n".join(content), f"no Demo {n:02d} slide"
        assert f"Your Turn: Activity {n:02d}" in content, f"no Your Turn: Activity {n:02d} slide"


# The deck has no slides on setup: getting the class files and signing in are Block 0's work, and a
# lab folder's .venv is each lab's Setup section.
SETUP_TERMS = re.compile(
    r"github-fundamentals-and-copilot\.zip|Expand-Archive|-m venv|pip install|Your Lab Environment|"
    r"Check Your Setup|Get the Class Files|Set up a lab folder",
    re.IGNORECASE,
)


def test_deck_has_no_setup_slides() -> None:
    hits = [
        line.strip()
        for line in DECK.read_text(encoding="utf-8").splitlines()
        if SETUP_TERMS.search(line)
    ]
    assert hits == []


# The deck states no minute budget, and The Day and the Your Turn slides no minutes at all; The Day
# has no clock time. Durations that are product facts ("stops after 30 minutes idle") are fine.
ANY_MINUTES = re.compile(r"\b\d+\s*min(?:ute)?s?\b", re.IGNORECASE)
CLOCK_TIME = re.compile(r"\b\d{1,2}:\d{2}\b")


def test_deck_states_no_minute_budget_or_clock_time() -> None:
    markdown = DECK.read_text(encoding="utf-8")
    assert MINUTE_BUDGET.findall(markdown) == []
    slides = sections(markdown)
    the_day = [text for heading, text in slides if heading.strip() == "## The Day"]
    assert the_day, "no '## The Day' slide"
    assert CLOCK_TIME.findall(the_day[0]) == [], "The Day slide states a clock time"
    timed = [
        heading
        for heading, text in slides
        if heading.startswith(("## The Day", "## Your Turn")) and ANY_MINUTES.search(text)
    ]
    assert timed == [], f"slides that state minutes: {timed}"


def test_docs_index_lists_every_chapter() -> None:
    docs = COURSEWARE / "docs"
    assert (docs / "README.md").is_file(), "docs/README.md doesn't exist"
    index = (docs / "README.md").read_text(encoding="utf-8")
    modules = sorted(p for p in docs.iterdir() if p.is_dir())
    assert [m.name[:9] for m in modules] == [f"module-{n:02d}" for n in range(1, MODULES + 1)]
    for module in modules:
        chapters = sorted(module.glob("*.md"))
        assert chapters, f"{module.name} has no chapters"
        for chapter in chapters:
            assert f"{module.name}/{chapter.name}" in index, (
                f"{chapter.name} isn't in docs/README.md"
            )


def table_rows(markdown: str, first_cell: str) -> list[str]:
    """Rows of the Markdown tables whose first cell matches first_cell."""
    pattern = re.compile(rf"^\|\s*{first_cell}\s*\|", re.MULTILINE)
    return pattern.findall(markdown)


@pytest.mark.parametrize(
    ("index", "first_cell", "count"),
    [
        ("activities/README.md", r"0[1-4]", 4),
        ("demos/README.md", r"0[1-4]", 4),
        ("slides/README.md", r"[1-4]", 4),
        ("diagrams/README.md", r"\[`?\d\d-[a-z0-9-]+`?\]\([^)]*\)", None),
    ],
)
def test_index_tables_have_one_row_per_item(index: str, first_cell: str, count: int | None) -> None:
    path = COURSEWARE / index
    assert path.is_file(), f"{index} doesn't exist"
    rows = table_rows(path.read_text(encoding="utf-8"), first_cell)
    if count is None:
        count = len(list((COURSEWARE / "diagrams" / "svg").glob("*.svg")))
    assert len(rows) == count, f"{index} has {len(rows)} rows, expected {count}"
