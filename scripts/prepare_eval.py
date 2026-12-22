#!/usr/bin/env python3
"""Prepare isolated evaluation run directories from a sample manifest."""

from __future__ import annotations

import argparse
import csv
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "evaluation" / "pilot" / "manifest.csv"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--force",
        action="store_true",
        help="replace existing run directories (destructive)",
    )
    args = parser.parse_args()

    manifest = args.manifest.resolve()
    sample_root = manifest.parent
    tasks_root = sample_root / "tasks"
    runs_root = (sample_root / "runs").resolve()

    with manifest.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            task_dir = tasks_root / row["task_id"]
            if not task_dir.is_dir():
                raise SystemExit(f"missing task directory: {task_dir}")
            target = (ROOT / row["run_dir"]).resolve()
            if runs_root not in target.parents:
                raise SystemExit(f"refusing to write outside {runs_root}: {target}")
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                if not args.force:
                    raise SystemExit(
                        f"run directory already exists (use --force to replace): {target}"
                    )
                shutil.rmtree(target)
            shutil.copytree(
                task_dir,
                target,
                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
            )
            if row["rule_file"]:
                shutil.copy2(ROOT / row["rule_file"], target / "AGENTS.md")
            print(f"prepared {target.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
