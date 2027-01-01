"""Estimate inference time from published Android measurements, without running models."""

import argparse
import csv
import sys

from common import DATA


SNAPSHOT = DATA / "snapshots/local_android_2026-12-29.csv"


def estimate(row, prompt, output):
    if prompt <= 0 or output <= 0:
        raise ValueError("Token counts must be positive")
    if row["status"] != "ok":
        return None
    seconds = prompt / float(row["prefill_tps"]) + output / float(row["decode_tps"])
    prefill = row["prefill_uj_per_token"]
    decode = row["decode_uj_per_token"]
    joules = None
    if prefill and decode:
        joules = (prompt * float(prefill) + output * float(decode)) / 1_000_000
    return seconds, joules


def main():
    with SNAPSHOT.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("device", "model", "runtime", "quant", "backend"):
        parser.add_argument("--" + field, choices=sorted({row[field] for row in rows}), required=field == "device")
    parser.add_argument("--prompt", type=int, default=256)
    parser.add_argument("--output", type=int, default=48)
    args = vars(parser.parse_args())
    prompt = args.pop("prompt")
    output = args.pop("output")
    if min(prompt, output) <= 0:
        parser.error("Token counts must be positive")
    results = []
    for row in rows:
        if any(value and row[key] != value for key, value in args.items()):
            continue
        prediction = estimate(row, prompt, output)
        if prediction is not None:
            seconds, joules = prediction
            results.append((seconds, [row[key] for key in args], joules))
    if not results:
        parser.error("No successful measurements for these filters")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([*args, "prompt_tokens", "output_tokens", "estimated_s", "estimated_net_j"])
    for seconds, labels, joules in sorted(results, key=lambda result: result[0]):
        writer.writerow([*labels, prompt, output, round(seconds, 3), None if joules is None else round(joules, 3)])


if __name__ == "__main__":
    main()
