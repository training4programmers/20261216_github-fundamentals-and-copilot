"""Shared helpers: repository paths, course folders, temporary app copies, and Markdown parsing."""

import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

VALIDATIONS = Path(__file__).resolve().parent
COURSEWARE = VALIDATIONS.parent
REPO = COURSEWARE.parent
APPS = COURSEWARE / "apps"

LAB_APP = "caselaw-app"
DEMO_APP = "docket-app"
# Students make each folder's .venv with whatever Python they have (pip, no uv). The apps declare the
# oldest (requires-python; the code needs datetime.UTC and tomllib), and the validations run every
# final stage's tests on it and on the newest CPython release.
MIN_PYTHON = (3, 11)
NEWEST_PYTHON = (3, 15)
# The course has four modules, each with one demo and one lab, numbered by module; each demo and lab
# has a VS Code README.md and a Copilot CLI README-CLI.md.
MODULES = 4
ACTIVITY_SLUGS = (
    "01-explore-and-extend-the-service",
    "02-build-a-feature-with-structured-prompts",
    "03-test-the-service-with-pytest",
    "04-customize-copilot-for-the-project",
)
# Every demo has stage folders and runs in its live/ copy of the demo app.
DEMO_SLUGS = (
    "01-up-and-running",
    "02-structured-prompts",
    "03-tests-and-docs",
    "04-customizing-copilot",
)
# The course has one slide deck, which builds the class zip's one slide PDF. It holds at most
# MAX_CONTENT_SLIDES content slides (## headings) and none on setup.
DECK = COURSEWARE / "slides" / "md" / "GitHub-Fundamentals-and-Copilot-Slides.md"
MAX_CONTENT_SLIDES = 75
# An activity holds begin/, end/ (the student's), and solution/; a demo holds start/, live/
# (the instructor's), and completed/. The first stage is a copy of the base app, the working folder a
# copy of the first stage, and the final stage the authored end state.
STAGES = {
    "activities": ("begin", "end", "solution"),
    "demos": ("start", "live", "completed"),
}
# Which app each kind of stage folder is built from.
KINDS = {"activities": LAB_APP, "demos": DEMO_APP}
# The behavior-change tests each final stage adds (paths inside the app). Each must fail on the
# untouched base app, by failing tests and not by a collection error. An empty tuple means the
# stage adds none; a maintainer extends a demo's entry when its completed/ folder gains one.
BEHAVIOR_TESTS: dict[tuple[str, str], tuple[str, ...]] = {
    ("activities", "01-explore-and-extend-the-service"): (
        "tests/test_search_dates.py",
        "tests/test_court_cases_api.py",
    ),
    ("activities", "02-build-a-feature-with-structured-prompts"): ("tests/test_case_citation.py",),
    ("activities", "03-test-the-service-with-pytest"): ("tests/test_citator_edge_cases.py",),
    ("activities", "04-customize-copilot-for-the-project"): (),
    ("demos", "01-up-and-running"): (),
    ("demos", "02-structured-prompts"): (),
    ("demos", "03-tests-and-docs"): (),
    ("demos", "04-customizing-copilot"): (),
}
COPY_IGNORE = shutil.ignore_patterns(
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    ".coverage",
    "htmlcov",
    "*.db",
    "*.egg-info",
)
# Local state a run leaves behind; never part of an app's source.
LOCAL_STATE_DIRS = {".venv", "__pycache__", ".pytest_cache", ".ruff_cache", "htmlcov"}
LOCAL_STATE_SUFFIXES = (".db", ".pyc")
LOCAL_STATE_FILES = {".coverage"}


@dataclass(frozen=True)
class Stage:
    """One activity or demo and its three stage folders."""

    kind: str
    slug: str

    @property
    def path(self) -> Path:
        return COURSEWARE / self.kind / self.slug

    @property
    def app(self) -> str:
        return KINDS[self.kind]

    @property
    def stages(self) -> tuple[str, str, str]:
        """(first, working copy, final): begin/end/solution or start/live/completed."""
        return STAGES[self.kind]

    @property
    def first(self) -> Path:
        return self.path / self.stages[0]

    @property
    def working(self) -> Path:
        return self.path / self.stages[1]

    @property
    def final(self) -> Path:
        return self.path / self.stages[2]

    @property
    def behavior_tests(self) -> tuple[str, ...]:
        return BEHAVIOR_TESTS.get((self.kind, self.slug), ())

    @property
    def id(self) -> str:
        return f"{self.kind}/{self.slug}"


def staged(kind: str | None = None) -> list[Stage]:
    """The activities and demos, whose folders hold stages."""
    slugs = {"activities": ACTIVITY_SLUGS, "demos": DEMO_SLUGS}
    kinds = [kind] if kind else list(slugs)
    return [Stage(k, slug) for k in kinds for slug in slugs[k]]


def copy_app(app: str, destination: Path) -> Path:
    shutil.copytree(APPS / app, destination, ignore=COPY_IGNORE)
    return destination


def overlay(source: Path, destination: Path) -> None:
    shutil.copytree(source, destination, dirs_exist_ok=True, ignore=COPY_IGNORE)


def run(args: list[str], cwd: Path, timeout: int = 900) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        cwd=cwd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        check=False,
    )


def files_under(root: Path) -> dict[str, Path]:
    """Every file under root, keyed by its POSIX path relative to root."""
    return {p.relative_to(root).as_posix(): p for p in sorted(root.rglob("*")) if p.is_file()}


def source_files(root: Path) -> dict[str, Path]:
    """Like files_under, without the local state a run leaves behind (.venv, caches, databases)."""
    return {
        name: path
        for name, path in files_under(root).items()
        if not LOCAL_STATE_DIRS.intersection(Path(name).parts)
        and not name.endswith(LOCAL_STATE_SUFFIXES)
        and Path(name).name not in LOCAL_STATE_FILES
        and ".egg-info/" not in name
    }


def in_stage(path: Path) -> bool:
    """Whether path lies inside a stage folder (a copy of a lab app), such as activities/01-x/end/."""
    if not path.is_relative_to(COURSEWARE):
        return False
    parts = path.relative_to(COURSEWARE).parts
    return len(parts) > 3 and parts[0] in STAGES and parts[2] in STAGES[parts[0]]


FENCE = re.compile(
    r"^(?P<indent>[ \t]*)(?P<fence>`{3,}|~{3,})(?P<info>[^\n]*)\n(?P<body>.*?)^(?P=indent)(?P=fence)[ \t]*$",
    re.MULTILINE | re.DOTALL,
)


def fenced_blocks_with_language(markdown: str) -> list[tuple[str, str]]:
    """(language, body) for each fenced code block, with the fence's own indentation removed."""
    blocks = []
    for match in FENCE.finditer(markdown):
        indent = len(match.group("indent"))
        lines = match.group("body").splitlines()
        body = "\n".join(line[indent:] if line[:indent].strip() == "" else line for line in lines)
        language = match.group("info").strip().split(" ")[0].lower()
        blocks.append((language, body))
    return blocks


def fenced_blocks(markdown: str) -> list[str]:
    """The bodies of fenced code blocks, with the fence's own indentation removed from each line."""
    return [body for _, body in fenced_blocks_with_language(markdown)]


def strip_code(markdown: str) -> str:
    """Markdown with fenced blocks and inline code removed, for link and prose checks."""
    without_fences = FENCE.sub("", markdown)
    return re.sub(r"`[^`\n]*`", "", without_fences)


def repo_files(root: Path = REPO) -> list[Path]:
    """Every file git would track: tracked or new, never git-ignored local output (a maintainer's
    tool profiles or run logs). Without git (a zip of the repo), every file outside the caches."""
    listed = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=root,
        capture_output=True,
        check=False,
    )
    if listed.returncode == 0:
        names = {n for n in listed.stdout.decode("utf-8").split("\0") if n}
        return sorted(root / n for n in names if (root / n).is_file())
    skip = {".git", ".venv", "node_modules", "__pycache__", ".pytest_cache", ".ruff_cache"}
    return sorted(
        p
        for p in root.rglob("*")
        if p.is_file() and not any(part in skip for part in p.relative_to(root).parts)
    )


def markdown_files(root: Path = REPO) -> list[Path]:
    return [p for p in repo_files(root) if p.suffix == ".md"]


RELEASE_EXCLUDE = COURSEWARE / "utils" / "release-exclude.txt"


def release_exclusions() -> list[str]:
    """The paths the class zip leaves out (courseware/utils/release.sh), from the repository root."""
    lines = RELEASE_EXCLUDE.read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def in_release(path: Path) -> bool:
    """Whether the class zip holds path (a file or folder inside the repository)."""
    name = path.relative_to(REPO).as_posix()
    return not any(name == entry or name.startswith(entry + "/") for entry in release_exclusions())
