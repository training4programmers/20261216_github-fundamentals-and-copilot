"""Gate: both lab apps are healthy, pinned, pip-only projects, and clean of AI customization files."""

import tomllib
from collections.abc import Callable
from pathlib import Path

import pytest

import pinning
from support import (
    APPS,
    DEMO_APP,
    LAB_APP,
    MIN_PYTHON,
    copy_app,
    files_under,
    run,
    source_files,
)

APP_NAMES = (LAB_APP, DEMO_APP)

# Customization files the base apps must not contain: the activities and demos add them.
FORBIDDEN = (
    ".github/copilot-instructions.md",
    "AGENTS.md",
    "CLAUDE.md",
    "GEMINI.md",
    ".github/instructions/",
    ".github/prompts/",
    ".github/skills/",
    ".github/agents/",
    ".mcp.json",
    ".vscode/",
    ".claude/",
    ".agents/",
    ".specify/",
)


def lint_commands(python: Path) -> list[list[str]]:
    # The same commands as the apps' CI, with the Python of a venv that pip installed.
    return [
        [str(python), "-m", "ruff", "check"],
        [str(python), "-m", "ruff", "format", "--check"],
    ]


@pytest.mark.parametrize("app", APP_NAMES)
def test_app_lint_format_dependencies_and_tests(
    app: str, tmp_path: Path, venv_python: Callable[[Path, tuple[int, int]], Path]
) -> None:
    if not (APPS / app).is_dir():
        pytest.skip(f"courseware/apps/{app} doesn't exist yet")
    work = copy_app(app, tmp_path / app)
    python = venv_python(work / pinning.REQUIREMENTS, MIN_PYTHON)
    for command in [*lint_commands(python), [str(python), "scripts/check_dependencies.py"]]:
        result = run(command, work)
        assert result.returncode == 0, (
            f"{' '.join(command)} in {app}:\n{result.stdout}{result.stderr}"
        )
    result = run([str(python), "-m", "pytest", "-q", "-p", "no:cacheprovider"], work)
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("app", APP_NAMES)
def test_app_requirements_are_current(app: str) -> None:
    # requirements.txt is the apps' lock: what pinning.py compiles from pyproject.toml today.
    # Comparing the pins, not the text, keeps the gate independent of the uv release's formatting.
    if not (APPS / app).is_dir():
        pytest.skip(f"courseware/apps/{app} doesn't exist yet")
    committed = (APPS / app / pinning.REQUIREMENTS).read_text(encoding="utf-8")
    assert pinning.pins(committed) == pinning.pins(pinning.compile_requirements(APPS / app))


@pytest.mark.parametrize("app", APP_NAMES)
def test_app_is_a_pip_project_for_the_oldest_python(app: str) -> None:
    # Students have pip and whatever Python they have, so nothing in an app may need uv, and the app
    # declares the oldest Python the validations run it on.
    if not (APPS / app).is_dir():
        pytest.skip(f"courseware/apps/{app} doesn't exist yet")
    names = source_files(APPS / app)
    assert not {"uv.lock", ".python-version"} & set(names)
    pyproject = tomllib.loads((APPS / app / "pyproject.toml").read_text(encoding="utf-8"))
    assert "build-system" not in pyproject
    assert "uv" not in pyproject.get("tool", {})
    minimum = ".".join(map(str, MIN_PYTHON))
    assert pyproject["project"]["requires-python"] == f">={minimum}"
    assert pyproject["tool"]["ruff"]["target-version"] == "py" + minimum.replace(".", "")
    assert pyproject["tool"]["pytest"]["ini_options"]["pythonpath"] == ["src"]


@pytest.mark.parametrize("app", APP_NAMES)
def test_app_has_no_ai_customization_files(app: str) -> None:
    if not (APPS / app).is_dir():
        pytest.skip(f"courseware/apps/{app} doesn't exist yet")
    present = [
        path
        for path in files_under(APPS / app)
        if any(path == item or path.startswith(item) for item in FORBIDDEN)
    ]
    assert present == []
