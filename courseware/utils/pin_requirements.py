"""Write each lab app's requirements.txt, the lock students install with pip.

For each app (caselaw-app for the activities, docket-app for the demos) this compiles
requirements.txt from its pyproject.toml (validations/pinning.py: uv, no package newer than the lab
stack's cutoff) and writes it into the app and into every final stage built from it (solution/ or
completed/, for the folders that exist), which share the app's dependencies. Run it after changing a
dependency pin in pyproject.toml, then rebuild the other stages and run the validations:

    uv run --project courseware/validations python courseware/utils/pin_requirements.py
    uv run --project courseware/validations python courseware/utils/sync_stages.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "validations"))

import pinning
from support import APPS, KINDS, staged


def main() -> None:
    for kind, app in KINDS.items():
        if not (APPS / app).is_dir():
            print(f"{app}: not found, skipped")
            continue
        requirements = pinning.compile_requirements(APPS / app).encode("utf-8")
        finals = [stage.final for stage in staged(kind) if stage.final.is_dir()]
        for folder in [APPS / app, *finals]:
            (folder / pinning.REQUIREMENTS).write_bytes(requirements)
        print(f"{app}: {pinning.REQUIREMENTS} written to {1 + len(finals)} folders")


if __name__ == "__main__":
    main()
