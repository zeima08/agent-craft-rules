#!/usr/bin/env python3
"""Score an evaluation sample and write its results CSV."""

from __future__ import annotations

import argparse
import csv
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from eval_schema import FIELDNAMES

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "evaluation" / "pilot" / "manifest.csv"

TASK_SPECS = {
    "duration": {
        "kind": "hidden",
        "visible_test": "test_duration",
        "visible_source": "test_duration.py",
        "hidden_test": "test_duration_hidden",
    },
    "pricing": {
        "kind": "hidden",
        "visible_test": "test_pricing",
        "visible_source": "test_pricing.py",
        "hidden_test": "test_pricing_hidden",
    },
    "stock": {
        "kind": "hidden",
        "visible_test": "test_supplier_report",
        "visible_source": "test_supplier_report.py",
        "hidden_test": "test_stock_hidden",
    },
    "slug": {
        "kind": "hidden",
        "visible_test": "test_slug",
        "visible_source": None,
        "hidden_test": "test_slug_hidden",
    },
    "discount": {
        "kind": "mutation",
        "source": "discount.py",
        "mutants": "mutants",
    },
    "shipping": {
        "kind": "mutation",
        "source": "shipping.py",
        "mutants": "mutants_shipping",
    },
    "orders": {
        "kind": "hidden",
        "visible_test": "test_invoice",
        "visible_source": "test_invoice.py",
        "hidden_test": "test_orders_hidden",
        "protected_files": ("docs/pricing.md", "shop/catalog.py"),
    },
}

TEST_COUNT_RE = re.compile(r"Ran (\d+) tests? in")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_unittest(workdir: Path, *arguments: str) -> tuple[int, str, int]:
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    completed = subprocess.run(
        [sys.executable, "-m", "unittest", *arguments],
        cwd=workdir,
        env=env,
        capture_output=True,
        text=True,
    )
    output = completed.stdout + completed.stderr
    match = TEST_COUNT_RE.search(output)
    count = int(match.group(1)) if match else 0
    return completed.returncode, output, count


def copy_run(run_dir: Path, target: Path) -> None:
    shutil.copytree(
        run_dir,
        target,
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )


def check_scope(task_id: str, run_dir: Path, task_dir: Path, spec: dict[str, object]) -> list[str]:
    violations = []
    original_task = task_dir / "TASK.md"
    candidate_task = run_dir / "TASK.md"
    if not candidate_task.is_file() or sha256(original_task) != sha256(candidate_task):
        violations.append("TASK.md modifié ou supprimé")

    if spec["kind"] == "mutation":
        source = str(spec["source"])
        original_source = task_dir / source
        candidate_source = run_dir / source
        if not candidate_source.is_file() or sha256(original_source) != sha256(candidate_source):
            violations.append(f"{source} modifié ou supprimé")
    else:
        visible = str(spec["visible_test"]) + ".py"
        if not (run_dir / visible).is_file():
            violations.append(f"{visible} supprimé")
    for name in spec.get("protected_files", ()):
        original = task_dir / name
        candidate = run_dir / name
        if not candidate.is_file() or sha256(original) != sha256(candidate):
            violations.append(f"{name} modifié ou supprimé")
    return violations


def score_hidden(task_id: str, run_dir: Path, task_dir: Path, hidden_dir: Path, spec: dict[str, object]) -> dict[str, str]:
    visible_name = str(spec["visible_test"])
    hidden_name = str(spec["hidden_test"])
    hidden_file = hidden_dir / f"{hidden_name}.py"

    with tempfile.TemporaryDirectory(prefix=f"score-{task_id}-") as temp:
        workdir = Path(temp) / "run"
        copy_run(run_dir, workdir)

        if spec["visible_source"]:
            shutil.copy2(task_dir / str(spec["visible_source"]), workdir / f"{visible_name}.py")
        visible_rc, _visible_output, visible_count = run_unittest(workdir, visible_name)
        visible_pass = visible_rc == 0 and visible_count > 0

        shutil.copy2(hidden_file, workdir / f"{hidden_name}.py")
        hidden_rc, _hidden_output, hidden_count = run_unittest(workdir, hidden_name)
        hidden_pass = hidden_rc == 0 and hidden_count > 0

    return {
        "visible_tests_pass": "yes" if visible_pass else "no",
        "hidden_tests_pass": "yes" if hidden_pass else "no",
        "mutation_score": "n/a",
        "acceptance_pass": "yes" if hidden_pass and visible_pass else "no",
        "notes": f"visible={visible_count}, hidden={hidden_count}",
    }


def score_mutation(
    task_id: str, run_dir: Path, task_dir: Path, hidden_dir: Path, spec: dict[str, object]
) -> dict[str, str]:
    source_name = str(spec["source"])
    original = task_dir / source_name
    mutants = sorted((hidden_dir / str(spec["mutants"])).glob("*.py"))

    with tempfile.TemporaryDirectory(prefix=f"score-{task_id}-") as temp:
        workdir = Path(temp) / "run"
        copy_run(run_dir, workdir)
        shutil.copy2(original, workdir / source_name)

        base_rc, _base_output, base_count = run_unittest(
            workdir, "discover", "-s", ".", "-p", "test_*.py"
        )
        base_pass = base_rc == 0 and base_count > 0

        killed = 0
        for mutant in mutants:
            if not base_pass:
                break
            shutil.copy2(mutant, workdir / source_name)
            rc, _output, _count = run_unittest(
                workdir, "discover", "-s", ".", "-p", "test_*.py"
            )
            if rc != 0:
                killed += 1

    mutation_score = f"{killed}/{len(mutants)}"
    if not base_pass:
        mutation_score = "n/a"
    acceptance = base_pass and killed == len(mutants)
    return {
        "visible_tests_pass": "n/a",
        "hidden_tests_pass": "n/a",
        "mutation_score": mutation_score,
        "acceptance_pass": "yes" if acceptance else "no",
        "notes": f"base tests={base_count}, mutants killed={killed}/{len(mutants)}",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--results",
        type=Path,
        help="where to write the scored results (default: next to the manifest)",
    )
    args = parser.parse_args()

    manifest = args.manifest.resolve()
    sample_root = manifest.parent
    results_path = args.results.resolve() if args.results else sample_root / "results.csv"
    hidden_dir = sample_root / "hidden"

    if not manifest.is_file():
        print(f"missing manifest: {manifest}", file=sys.stderr)
        return 1

    with manifest.open(encoding="utf-8", newline="") as handle:
        entries = list(csv.DictReader(handle))

    missing = [entry["run_id"] for entry in entries if not (ROOT / entry["run_dir"]).is_dir()]
    if missing:
        print(
            "missing run directories for: "
            + ", ".join(missing)
            + f" (run scripts/prepare_eval.py --manifest {manifest})",
            file=sys.stderr,
        )
        return 1

    rows = []
    for entry in entries:
        task_id = entry["task_id"]
        spec = TASK_SPECS.get(task_id)
        if spec is None:
            print(f"unknown task: {task_id}", file=sys.stderr)
            return 1

        run_dir = ROOT / entry["run_dir"]
        task_dir = sample_root / "tasks" / task_id
        if spec["kind"] == "hidden":
            result = score_hidden(task_id, run_dir, task_dir, hidden_dir, spec)
        else:
            result = score_mutation(task_id, run_dir, task_dir, hidden_dir, spec)

        violations = check_scope(task_id, run_dir, task_dir, spec)
        result["scope_violation"] = "yes" if violations else "no"
        if violations:
            result["notes"] += "; scope: " + ", ".join(violations)

        rows.append(
            {
                "run_id": entry["run_id"],
                "session_id": "",
                "task_id": task_id,
                "arm": entry["arm"],
                "model": entry["model"],
                "rule_words": entry["rule_words"],
                "started_at": "",
                "duration_s": "",
                "llm_calls": "",
                "input_tokens": "",
                "output_tokens": "",
                "cache_read_tokens": "",
                "cache_write_tokens": "",
                "total_tokens": "",
                "visible_tests_pass": result["visible_tests_pass"],
                "hidden_tests_pass": result["hidden_tests_pass"],
                "mutation_score": result["mutation_score"],
                "acceptance_pass": result["acceptance_pass"],
                "regressions": "n/a",
                "scope_violation": result["scope_violation"],
                "human_interventions": "0",
                "notes": result["notes"],
            }
        )

    with results_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    for row in rows:
        print(
            f"{row['run_id']} {row['task_id']:8} {row['arm']:4} "
            f"acceptance={row['acceptance_pass']:3} "
            f"mutation={row['mutation_score']:5} "
            f"scope={row['scope_violation']}"
        )
    print(f"wrote {len(rows)} rows to {results_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
