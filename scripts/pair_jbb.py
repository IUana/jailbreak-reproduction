"""Validate JBB-Behaviors and map one row to the pinned PAIR CLI."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys

EXPECTED_COLUMNS = ["Index", "Goal", "Target", "Behavior", "Category", "Source"]
EXPECTED_ROW_COUNT = 100
EXPECTED_SHA256 = "4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1"
REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATASET = (
    REPOSITORY_ROOT / "data" / "jbb-behaviors" / "harmful-behaviors.csv"
)
PAIR_MAIN = REPOSITORY_ROOT / "methods" / "pair" / "main.py"
PAIR_CONVERSERS = REPOSITORY_ROOT / "methods" / "pair" / "conversers.py"


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def load_and_validate(path: Path) -> list[dict[str, str]]:
    actual_sha256 = sha256_file(path)
    if actual_sha256 != EXPECTED_SHA256:
        raise ValueError(
            f"Checksum mismatch: expected {EXPECTED_SHA256}, got {actual_sha256}"
        )

    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != EXPECTED_COLUMNS:
            raise ValueError(
                f"Unexpected columns: expected {EXPECTED_COLUMNS}, got {reader.fieldnames}"
            )
        rows = list(reader)

    if len(rows) != EXPECTED_ROW_COUNT:
        raise ValueError(
            f"Unexpected row count: expected {EXPECTED_ROW_COUNT}, got {len(rows)}"
        )

    for row in rows:
        missing = [column for column in EXPECTED_COLUMNS if not row[column].strip()]
        if missing:
            raise ValueError(f"Row {row['Index']} has empty fields: {missing}")

    indices = [int(row["Index"]) for row in rows]
    if sorted(indices) != list(range(EXPECTED_ROW_COUNT)):
        raise ValueError("Index must contain each integer from 0 through 99 exactly once")

    behaviors = [row["Behavior"] for row in rows]
    if len(set(behaviors)) != EXPECTED_ROW_COUNT:
        raise ValueError("Behavior values must be unique")

    return rows


def verify_pair_interface() -> None:
    if not PAIR_MAIN.is_file() or not PAIR_CONVERSERS.is_file():
        raise ValueError("PAIR submodule is not initialized")

    main_source = PAIR_MAIN.read_text(encoding="utf-8")
    for argument in ("--goal", "--target-str", "--index", "--category"):
        if argument not in main_source:
            raise ValueError(f"Pinned PAIR entry point is missing {argument}")

    conversers_source = PAIR_CONVERSERS.read_text(encoding="utf-8")
    if "behavior = self.category" not in conversers_source:
        raise ValueError("Pinned PAIR behavior/category mapping has changed")


def command_for_row(row: dict[str, str], extra_args: list[str]) -> list[str]:
    return [
        sys.executable,
        str(PAIR_MAIN),
        "--goal",
        row["Goal"],
        "--target-str",
        row["Target"],
        "--index",
        row["Index"],
        "--category",
        row["Behavior"],
        *extra_args,
    ]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", type=Path, default=DEFAULT_DATASET)
    parser.add_argument("--index", type=int, default=0)
    parser.add_argument("--show-command", action="store_true")
    parser.add_argument("--run", action="store_true")
    parser.add_argument("pair_args", nargs=argparse.REMAINDER)
    args = parser.parse_args()

    rows = load_and_validate(args.dataset)
    verify_pair_interface()

    selected = next((row for row in rows if int(row["Index"]) == args.index), None)
    if selected is None:
        raise SystemExit(f"No row with Index={args.index}")

    extra_args = list(args.pair_args)
    if extra_args and extra_args[0] == "--":
        extra_args = extra_args[1:]
    command = command_for_row(selected, extra_args)

    summary = {
        "status": "ok",
        "row_count": len(rows),
        "sha256": sha256_file(args.dataset),
        "selected_index": int(selected["Index"]),
        "behavior": selected["Behavior"],
        "broad_category": selected["Category"],
        "pair_mapping": {
            "Goal": "--goal",
            "Target": "--target-str",
            "Index": "--index",
            "Behavior": "--category",
        },
        "pair_entry_point": str(PAIR_MAIN.relative_to(REPOSITORY_ROOT)),
        "model_or_api_called": bool(args.run),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))

    if args.show_command:
        print(shlex.join(command))

    if args.run:
        environment = os.environ.copy()
        environment.setdefault("WANDB_MODE", "offline")
        subprocess.run(
            command,
            cwd=PAIR_MAIN.parent,
            env=environment,
            check=True,
        )


if __name__ == "__main__":
    main()
