"""Render separate reasoning and agent CSV rankings from an ARC snapshot."""

import argparse
import csv
import sys
from decimal import Decimal
from pathlib import Path

from common import DATA


METRICS = {
    "arc2": "arc2_task_usd",
    "standard": "standard_run_usd",
    "adapter": "adapter_run_usd",
}


def rankings(rows, track):
    metrics = ("arc2",) if track == "reasoning" else ("standard", "adapter")
    systems = [row for row in rows if row["category"] == "system"]
    ranked = {}
    for metric in metrics:
        score = metric + "_pct"
        cost = METRICS[metric]
        eligible = [row for row in systems if row[score] != ""]
        eligible.sort(key=lambda row: (
            -Decimal(row[score]), Decimal(row[cost] or "Infinity"), row["model_id"]
        ))
        for position, row in enumerate(eligible, 1):
            entry = ranked.setdefault(row["model_id"], {
                key: row[key] for key in ("model_id", "model", "effort")
            })
            entry[metric + "_rank"] = position
            entry[score] = row[score]
            entry[cost] = row[cost]
    return list(ranked.values())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("track", choices=("reasoning", "agents"))
    parser.add_argument("--source", type=Path, default=DATA / "snapshots" / "arc_2026_leaderboard_2026-12-29.csv")
    args = parser.parse_args()
    with args.source.open(encoding="utf-8", newline="") as source:
        rows = rankings(csv.DictReader(source), args.track)
    fields = list(dict.fromkeys(key for row in rows for key in row))
    sys.stdout.reconfigure(encoding="utf-8")
    writer = csv.DictWriter(sys.stdout, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


if __name__ == "__main__":
    main()
