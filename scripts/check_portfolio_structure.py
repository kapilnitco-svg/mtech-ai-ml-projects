"""Guard the portfolio's fixed ten-project structure and README index."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT_PATTERN = re.compile(r"^\d{2}-[a-z0-9-]+$")


def main() -> int:
    projects = sorted(
        path.name for path in ROOT.iterdir()
        if path.is_dir() and PROJECT_PATTERN.fullmatch(path.name)
    )
    expected = [f"{number:02d}" for number in range(1, 11)]
    actual = [name[:2] for name in projects]
    errors: list[str] = []

    if len(projects) != 10 or actual != expected:
        errors.append(
            "Expected exactly project folders 01–10 in order; found: "
            + (", ".join(projects) if projects else "(none)")
        )

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for name in projects:
        if f"({name}/)" not in readme:
            errors.append(f"README.md is missing a project-table link for {name}")

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1

    print("Portfolio integrity passed: exactly 10 project folders (01–10), all indexed in README.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
