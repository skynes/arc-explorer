import csv
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from rank_arc import rankings


class RankingTests(unittest.TestCase):
    def test_protocols_are_independent(self):
        def system(name, standard, adapter):
            return dict(model_id=name, model=name, effort="Max", category="system",
                        standard_pct=standard, adapter_pct=adapter,
                        standard_run_usd="1", adapter_run_usd="1")

        rows = [system("first", "0", "100"), system("second", "95", ""),
                system("third", "", "90"), {"category": "private_2026"}]
        standard, both, adapter = rankings(rows, "agents")
        self.assertNotIn("adapter_rank", standard)
        self.assertEqual((both["standard_rank"], both["adapter_rank"]), (2, 1))
        self.assertNotIn("standard_rank", adapter)

    def test_snapshot_and_routes(self):
        path = ROOT / "data/snapshots/arc_2026_leaderboard_2026-12-29.csv"
        with path.open(encoding="utf-8") as source:
            rows = list(csv.DictReader(source))
        config = json.loads((ROOT / "config/recommended_models.json").read_text(encoding="utf-8"))
        for track in ("reasoning", "agents"):
            ranked = rankings(rows, track)
            with (ROOT / config["rankings"][track]).open(encoding="utf-8") as source:
                actual = list(csv.DictReader(source))
            self.assertEqual(len(actual), len(ranked))
            for record, expected in zip(actual, ranked):
                self.assertEqual({key: value for key, value in record.items() if value},
                                 {key: str(value) for key, value in expected.items() if value != ""})
            route = config["frontier" if track == "reasoning" else "agent-frontier"]
            self.assertEqual(ranked[0]["model_id"], route["arc_model_id"])
            for role in config["routes"][track]:
                route = config[role]
                record = next(row for row in ranked if row["model_id"] == route["arc_model_id"])
                self.assertEqual(record["effort"].lower(), route["reasoning_effort"])
                self.assertEqual(record["model"], route["name"])
                if track == "agents":
                    for protocol in ("standard", "adapter"):
                        self.assertAlmostEqual(float(record[protocol + "_pct"]), route[protocol + "_pct"], places=2)
                else:
                    self.assertAlmostEqual(float(record["arc2_pct"]), route["official_arc_score_pct"], places=2)
