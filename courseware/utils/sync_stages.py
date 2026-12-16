"""Rebuild every activity's begin/ and end/ folders and every demo's start/ and live/ folders.

Each activity and each demo holds three stage folders:

    activities   begin/   end/    solution/    (the student works in end/)
    demos        start/   live/   completed/   (the instructor works in live/)

The final stage (solution/ or completed/) is authored; this script derives the other two:

    <first>     a copy of the base app (caselaw-app for activities, docket-app for demos)
    <working>   a copy of <first>

Only activities and demos with a folder on disk are rebuilt. Run it after changing a base app (after pin_requirements.py, for a
dependency change), then run the validations:

    uv run --project courseware/validations python courseware/utils/sync_stages.py

Local state (.venv, caches, *.db, .coverage) is never copied, and each folder is replaced
wholesale, which also resets a working folder after a rehearsal.
"""

import os
import shutil
import stat
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "validations"))

from support import APPS, COPY_IGNORE, Stage, staged


def _make_writable_and_retry(function, path, _exc):
    os.chmod(path, stat.S_IWRITE)
    function(path)


def replace_tree(source: Path, destination: Path) -> None:
    """Make destination a fresh copy of source, without local state."""
    if destination.exists():
        shutil.rmtree(destination, onexc=_make_writable_and_retry)
    shutil.copytree(source, destination, ignore=COPY_IGNORE)


def sync(stage: Stage) -> None:
    replace_tree(APPS / stage.app, stage.first)
    replace_tree(stage.first, stage.working)
    first, working, _ = stage.stages
    print(f"{stage.id}: {first} and {working} rebuilt from {stage.app}")


def main() -> None:
    folders = [stage for stage in staged() if stage.path.is_dir()]
    if not folders:
        sys.exit("no activity or demo folders exist yet; nothing to rebuild")
    for stage in folders:
        sync(stage)


if __name__ == "__main__":
    main()
