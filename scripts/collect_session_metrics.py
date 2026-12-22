#!/usr/bin/env python3
"""Add DSH session duration and token usage to an evaluation results CSV."""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

from eval_schema import FIELDNAMES

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MANIFEST = ROOT / "evaluation" / "pilot" / "manifest.csv"
TOKEN_FIELDS = {
    "input_tokens": "inputTokens",
    "output_tokens": "outputTokens",
    "cache_read_tokens": "cacheReadTokens",
    "cache_write_tokens": "cacheWriteTokens",
    "total_tokens": "totalTokens",
}


def default_sessions_root() -> Path:
    dsh_home = Path(os.environ.get("DSH_HOME", Path.home() / ".dsh"))
    encoded = "--" + str(ROOT).strip("/").replace("/", "-") + "--"
    workspace_sessions = dsh_home / "sessions" / encoded
    if workspace_sessions.is_dir():
        return workspace_sessions
    return dsh_home / "sessions"


def decompress(log: Path) -> str:
    try:
        completed = subprocess.run(
            ["zstd", "-dc", str(log)],
            capture_output=True,
            text=True,
            check=True,
        )
    except FileNotFoundError as exc:
        raise SystemExit("zstd is required to read DSH session logs") from exc
    except subprocess.CalledProcessError as exc:
        raise SystemExit(f"cannot decompress {log}: {exc.stderr.strip()}") from exc
    return completed.stdout


def session_metrics(text: str) -> dict[str, object]:
    events = []
    for line in text.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue

    session_event = next((event for event in events if event.get("type") == "session"), {})
    created_at = session_event.get("createdAt")
    times = [event["time"] for event in events if isinstance(event.get("time"), (int, float))]
    if created_at is None:
        created_at = min(times) if times else None

    usage = {field: 0 for field in TOKEN_FIELDS}
    calls = 0
    for event in events:
        if event.get("type") != "assistant/message":
            continue
        event_usage = event.get("data", {}).get("usage") or {}
        if not event_usage:
            continue
        calls += 1
        for field, source in TOKEN_FIELDS.items():
            usage[field] += int(event_usage.get(source, 0))

    started_at = ""
    duration_s = ""
    if created_at is not None:
        started_at = datetime.fromtimestamp(created_at / 1000, tz=timezone.utc).isoformat().replace("+00:00", "Z")
        if times:
            duration_s = round((max(times) - created_at) / 1000, 1)

    return {
        "session_id": session_event.get("id", ""),
        "started_at": started_at,
        "duration_s": duration_s,
        "llm_calls": calls,
        **usage,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--results",
        type=Path,
        help="results CSV to update (default: next to the manifest)",
    )
    parser.add_argument(
        "--sessions-root",
        type=Path,
        default=None,
        help="DSH sessions directory (default: the current workspace session folder)",
    )
    args = parser.parse_args()

    manifest = args.manifest.resolve()
    sample_root = manifest.parent
    results_path = args.results.resolve() if args.results else sample_root / "results.csv"
    sessions_root = (args.sessions_root or default_sessions_root()).resolve()

    with manifest.open(encoding="utf-8", newline="") as handle:
        manifest_rows = list(csv.DictReader(handle))
    run_paths = {row["run_dir"] for row in manifest_rows}

    session_by_run: dict[str, dict[str, object]] = {}
    log_name = re.compile(r"^session.*\.jsonl\.zstd$")
    for log in sorted(sessions_root.rglob("*.zstd")):
        if not log_name.match(log.name):
            continue
        text = decompress(log)
        matches = [run_path for run_path in run_paths if run_path in text]
        if len(matches) != 1:
            continue
        run_path = matches[0]
        if run_path in session_by_run:
            raise SystemExit(
                f"multiple sessions found for {run_path}: "
                f"{session_by_run[run_path]['session_id']} and {log}"
            )
        session_by_run[run_path] = session_metrics(text)

    with results_path.open(encoding="utf-8", newline="") as handle:
        result_rows = list(csv.DictReader(handle))
    by_run_id = {row["run_id"]: row for row in manifest_rows}

    missing_results = sorted(set(by_run_id) - {row["run_id"] for row in result_rows})
    missing_sessions = sorted(
        row["run_id"]
        for row in manifest_rows
        if row["run_id"] in by_run_id and row["run_dir"] not in session_by_run
    )
    if missing_results or missing_sessions:
        if missing_results:
            print(f"manifest runs missing from results: {missing_results}", file=sys.stderr)
        if missing_sessions:
            print(f"manifest runs without a session log: {missing_sessions}", file=sys.stderr)
        return 1

    for row in result_rows:
        manifest_row = by_run_id.get(row["run_id"])
        if manifest_row is None:
            raise SystemExit(f"result row missing from manifest: {row['run_id']}")
        metrics = session_by_run[manifest_row["run_dir"]]
        for field in FIELDNAMES:
            row.setdefault(field, "")
        row.update({field: metrics.get(field, "") for field in (
            "session_id", "started_at", "duration_s", "llm_calls",
            *TOKEN_FIELDS,
        )})

    with results_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(result_rows)

    print(f"updated {len(result_rows)} rows in {results_path}")
    print(f"matched {len(session_by_run)} session logs under {sessions_root}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
