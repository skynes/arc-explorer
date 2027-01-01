"""Rank measured decode throughput within each Android reference device."""

import csv
import io
import math

from common import DATA, ROOT


DATE = "2026-12-29"
DEVICES = {
    "4": "Redmi 9A",
    "6": "Android Snapdragon 695",
    "8": "Galaxy S23",
    "12": "OnePlus 8 Pro",
    "16plus": "OnePlus 15",
}
FIELDS = "device model runtime backend quant prefill_tps decode_tps".split()


def ranking(ram):
    community = ram == "6"
    series = "local_sd695" if community else "local_android"
    quant = "Q4_K_M" if community else "Q4_0"
    source = DATA / "snapshots" / f"{series}_{DATE}.csv"
    selected = []
    with source.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            if row["device"] != DEVICES[ram] or row["status"] != "ok":
                continue
            if (row["runtime"], row["backend"], row["quant"]) != ("llama.cpp", "cpu", quant):
                continue
            if community and row["context"] != "256":
                continue
            speeds = [float(row[field]) for field in ("prefill_tps", "decode_tps")]
            if not all(math.isfinite(speed) and speed > 0 for speed in speeds):
                raise ValueError(f"Invalid throughput: {row}")
            selected.append(row)
    if not selected or len({row["model"] for row in selected}) != len(selected):
        raise ValueError(f"Empty or ambiguous sample for {ram} GB")
    selected.sort(key=lambda row: (-float(row["decode_tps"]), row["model"]))
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["rank", "ram_class_gb", *FIELDS, "source"])
    for rank, row in enumerate(selected, 1):
        writer.writerow([rank, ram.replace("plus", "+"), *[row[field] for field in FIELDS], source.name])
    return output.getvalue()


def destination(ram):
    return ROOT / "results" / f"local_ai_{ram}gb_{DATE}.csv"


if __name__ == "__main__":
    for ram in DEVICES:
        destination(ram).write_bytes(ranking(ram).encode("utf-8"))
