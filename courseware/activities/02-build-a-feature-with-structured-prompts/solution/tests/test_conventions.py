"""Checks that keep the code in line with the ADRs in docs/adr/."""

import re
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "src" / "caselaw"


def python_files() -> list[Path]:
    return sorted(SOURCE.rglob("*.py"))


def relative(path: Path) -> str:
    return path.relative_to(SOURCE).as_posix()


def test_only_the_clock_reads_the_current_time() -> None:
    # ADR 0004: everything else gets the time from the injected Clock.
    pattern = re.compile(r"datetime\.(now|utcnow|today)\(|date\.today\(|time\.time\(")
    offenders = [
        relative(path)
        for path in python_files()
        if path.name != "clock.py" and pattern.search(path.read_text(encoding="utf-8"))
    ]
    assert offenders == []


def test_rules_do_not_touch_the_database() -> None:
    # ADR 0003: rules take plain views, never a session or a repository.
    pattern = re.compile(r"^\s*(from|import)\s+(sqlalchemy|caselaw\.repositories)", re.MULTILINE)
    offenders = [
        relative(path)
        for path in python_files()
        if path.name.endswith("_rules.py") and pattern.search(path.read_text(encoding="utf-8"))
    ]
    assert offenders == []


def test_only_the_citations_module_uses_regular_expressions() -> None:
    # ADR 0001: citations are parsed in domain/citations.py and nowhere else. The only module that
    # imports `re` is that one, so no other module can match a pattern against a citation.
    pattern = re.compile(r"^\s*(import re\b|from re import)", re.MULTILINE)
    importers = [
        relative(path)
        for path in python_files()
        if pattern.search(path.read_text(encoding="utf-8"))
    ]
    assert importers == ["domain/citations.py"]
