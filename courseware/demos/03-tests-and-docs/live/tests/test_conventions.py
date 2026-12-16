"""Checks that keep the code in line with the ADRs in docs/adr/."""

import re
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "src" / "dockets"


def python_files() -> list[Path]:
    return sorted(SOURCE.rglob("*.py"))


def test_only_the_clock_reads_the_current_time() -> None:
    # ADR 0003: everything else gets the time from the injected Clock.
    pattern = re.compile(r"datetime\.(now|utcnow|today)\(|date\.today\(|time\.time\(")
    offenders = [
        path.relative_to(SOURCE).as_posix()
        for path in python_files()
        if path.name != "clock.py" and pattern.search(path.read_text(encoding="utf-8"))
    ]
    assert offenders == []


def test_rule_modules_are_pure() -> None:
    # ADR 0002: the rules apply configuration to values; they never touch the database.
    pattern = re.compile(r"^\s*(from|import)\s+(sqlalchemy|dockets\.repositories)", re.MULTILINE)
    offenders = [
        path.relative_to(SOURCE).as_posix()
        for path in (SOURCE / "services").glob("*_rules.py")
        if pattern.search(path.read_text(encoding="utf-8"))
    ]
    assert offenders == []
