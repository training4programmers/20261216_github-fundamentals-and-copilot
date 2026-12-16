"""Gate: each activity's begin, end, and solution folders and each demo's start, live, and
completed folders form one chain from their base app; every final stage installs with pip alone and
passes the apps' CI commands on the oldest Python the apps declare, and its tests on the newest; the
behavior-change tests fail on the untouched base apps.

A slug folder that doesn't exist yet skips its tests, so the harness runs while content is being
written; a slug folder that exists without its stage folders fails."""

import filecmp
from collections.abc import Callable
from pathlib import Path

import pytest

import pinning
from support import (
    APPS,
    MIN_PYTHON,
    NEWEST_PYTHON,
    Stage,
    copy_app,
    overlay,
    run,
    source_files,
    staged,
)

VenvPython = Callable[[Path, tuple[int, int]], Path]
STAGED = staged()


def pytest_command(python: Path) -> list[str]:
    return [str(python), "-m", "pytest", "-q", "-p", "no:cacheprovider"]


def ci_commands(python: Path) -> list[list[str]]:
    # The same commands as the apps' CI, with the Python of a venv that pip installed.
    return [
        [str(python), "-m", "ruff", "check"],
        [str(python), "-m", "ruff", "format", "--check"],
        [str(python), "scripts/check_dependencies.py"],
        pytest_command(python),
    ]


def assert_checks_pass(work: Path, python: Path) -> None:
    for command in ci_commands(python):
        result = run(command, work)
        assert result.returncode == 0, f"{' '.join(command)}:\n{result.stdout}{result.stderr}"


def assert_same_files(actual: dict[str, Path], expected: dict[str, Path]) -> None:
    only_actual = sorted(set(actual) - set(expected))
    only_expected = sorted(set(expected) - set(actual))
    assert (only_actual, only_expected) == ([], []), (
        f"only in the first folder: {only_actual[:10]}; only in the second: {only_expected[:10]}"
    )
    differing = [
        name for name in actual if not filecmp.cmp(actual[name], expected[name], shallow=False)
    ]
    assert differing == [], f"files differ: {differing[:10]}"


def require(stage: Stage, *folders: Path) -> None:
    """Skip while the stage's slug folder doesn't exist yet; fail if it lacks a stage folder."""
    if not stage.path.is_dir():
        pytest.skip(f"{stage.id} isn't written yet")
    for folder in folders:
        assert folder.is_dir(), f"{stage.id} has no {folder.name}/ folder"


def base_app(stage: Stage) -> Path:
    app = APPS / stage.app
    if not app.is_dir():
        pytest.skip(f"courseware/apps/{stage.app} doesn't exist yet")
    return app


# The stage chain: every first stage is its base app, and the working copy matches the first stage.


@pytest.mark.parametrize("stage", STAGED, ids=lambda s: s.id)
def test_working_folder_is_a_copy_of_the_first_stage(stage: Stage) -> None:
    require(stage, stage.first, stage.working)
    assert_same_files(source_files(stage.working), source_files(stage.first))


@pytest.mark.parametrize("stage", STAGED, ids=lambda s: s.id)
def test_first_stage_is_its_base_app(stage: Stage) -> None:
    app = base_app(stage)
    require(stage, stage.first)
    assert_same_files(source_files(stage.first), source_files(app))


@pytest.mark.parametrize("stage", STAGED, ids=lambda s: s.id)
def test_final_stage_passes_lint_and_tests(
    stage: Stage, tmp_path: Path, venv_python: VenvPython
) -> None:
    require(stage, stage.final)
    work = tmp_path / "final"
    overlay(stage.final, work)
    assert_checks_pass(work, venv_python(work / pinning.REQUIREMENTS, MIN_PYTHON))


@pytest.mark.parametrize("stage", STAGED, ids=lambda s: s.id)
def test_final_stage_passes_its_tests_on_the_newest_python(
    stage: Stage, tmp_path: Path, venv_python: VenvPython
) -> None:
    require(stage, stage.final)
    work = tmp_path / "final"
    overlay(stage.final, work)
    result = run(pytest_command(venv_python(work / pinning.REQUIREMENTS, NEWEST_PYTHON)), work)
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.parametrize("stage", STAGED, ids=lambda s: s.id)
def test_final_stage_requirements_are_its_base_apps(stage: Stage) -> None:
    # No stage changes a dependency, so every final stage installs what its base app pins
    # (courseware/utils/pin_requirements.py writes them all).
    app = base_app(stage)
    require(stage, stage.final)
    actual = (stage.final / pinning.REQUIREMENTS).read_bytes()
    assert actual == (app / pinning.REQUIREMENTS).read_bytes()


# The behavior-change tests: each file a final stage adds to prove its change must fail on the
# untouched base app.

BEHAVIOR = [(stage, test) for stage in STAGED for test in stage.behavior_tests]


@pytest.mark.parametrize(
    ("stage", "test_file"), BEHAVIOR, ids=lambda v: v if isinstance(v, str) else v.id
)
def test_behavior_change_tests_fail_on_the_base_app(
    stage: Stage, test_file: str, tmp_path: Path, venv_python: VenvPython
) -> None:
    app = base_app(stage)
    require(stage, stage.final)
    source = stage.final / test_file
    assert source.is_file(), f"{stage.id} final stage has no {test_file}"
    work = copy_app(app.name, tmp_path / app.name)
    target = work / test_file
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(source.read_bytes())

    python = venv_python(work / pinning.REQUIREMENTS, MIN_PYTHON)
    result = run([*pytest_command(python), test_file], work)

    # Exit code 1 means tests ran and failed; 2 to 5 would mean a collection or usage error.
    assert result.returncode == 1, result.stdout + result.stderr
    assert " failed" in result.stdout, result.stdout
