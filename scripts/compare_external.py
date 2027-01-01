"""Join five dated external snapshots without converting them into a composite score."""

import csv
import sys

from common import CONFIG, DATA, read_json


DATE = "2026-12-29"


def snapshot(name):
    path = DATA / "snapshots" / f"{name}_{DATE}.csv"
    with path.open(encoding="utf-8", newline="") as source:
        return [{key: value or None for key, value in row.items()} for row in csv.DictReader(source)]


def lookup(rows, **criteria):
    matches = [row for row in rows if all(row[key] == value for key, value in criteria.items())]
    if len(matches) > 1:
        raise ValueError(f"Ambiguous external result: {criteria}")
    return matches[0] if matches else {}


def compare():
    config = read_json(CONFIG / "recommended_models.json")
    live = snapshot("livebench_2")
    vending = snapshot("vending_bench_3")
    diamond = snapshot("hle_diamond")
    vals = snapshot("vals_index_2_3")
    efforts = snapshot("vals_effort")
    analysis = snapshot("artificial_analysis")
    for row in analysis:
        row["effort"] = (row["variant"] or "").split(",")[0].lower()
    for track, roles in config["routes"].items():
        for role in roles:
            route = config[role]
            model = route["name"]
            effort = route["reasoning_effort"]
            identifier = route["openrouter_id"].split("/")[1]
            live_row = lookup(live, model=identifier)
            business = lookup(vending, model=model, effort=effort)
            exam = lookup(diamond, model=model, effort=effort, view=effort)
            work = lookup(efforts, model=model, effort=effort)
            index = lookup(analysis, model=model, effort=effort)
            yield {
                "track": track, "role": role, "model": model, "effort": effort,
                "livebench_model_only": live_row.get("overall"),
                "vals_model_only_pct": lookup(vals, model=model).get("accuracy_pct"),
                "vals_effort_pct": work.get("score_pct"), "vals_scope": work.get("scope"),
                "vending_business_usd": business.get("business_value_usd"),
                "hle_closed_pct": exam.get("accuracy_pct"),
                "hle_tools_pct": exam.get("with_tools_pct"),
                "aa_variant": index.get("variant"), "aa_index": index.get("index"),
                "aa_usd_per_task": index.get("usd_per_task"),
            }


if __name__ == "__main__":
    results = list(compare())
    sys.stdout.reconfigure(encoding="utf-8")
    writer = csv.DictWriter(sys.stdout, fieldnames=results[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(results)
