import csv
import statistics
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from compare_external import DATE, compare, lookup, snapshot


class ExternalTests(unittest.TestCase):
    def test_route_evidence(self):
        rows = list(compare())
        with (ROOT / f"results/external_routes_{DATE}.csv").open(encoding="utf-8") as source:
            expected = list(csv.DictReader(source))
        self.assertEqual(expected, [{key: value or "" for key, value in row.items()} for row in rows])
        self.assertIsNone(lookup(rows, role="default")["vending_business_usd"])
        self.assertIsNone(lookup(rows, role="default")["vals_effort_pct"])
        self.assertIsNone(lookup(rows, role="agent-frontier")["vals_effort_pct"])
        self.assertEqual(lookup(rows, role="frontier")["vals_scope"], "subset")
        self.assertEqual(lookup(rows, role="agent-efficient")["hle_tools_pct"], "69.1")
        self.assertIsNone(lookup(rows, role="agent")["hle_tools_pct"])
        with self.assertRaises(ValueError):
            lookup(rows, model="GPT-6.1 Sol")

    def test_livebench(self):
        weights = dict(long_agentic=2, reasoning=1, coding=1.5, browser=1,
                       data_analysis=1, research=1, design=1.5)
        for row in snapshot("livebench_2"):
            score = sum(float(row[key]) * weight for key, weight in weights.items()) / sum(weights.values())
            tasks = sum(int(row["nq_" + key]) for key in weights)
            cost = sum(float(row["usd_" + key]) for key in weights) / tasks
            self.assertEqual(tasks, int(row["tasks"]))
            self.assertAlmostEqual(score, float(row["overall"]), places=5)
            self.assertAlmostEqual(cost, float(row["usd_per_task"]), places=6)
            self.assertAlmostEqual(cost * 100 / score, float(row["usd_per_success"]), places=6)

    def test_vending(self):
        for row in snapshot("vending_bench_3"):
            values = [float(row[f"value_seed_{seed}"]) for seed in range(6)]
            self.assertAlmostEqual(statistics.mean(values), float(row["business_value_usd"]), delta=0.00501)
            self.assertAlmostEqual(statistics.stdev(values) / len(values)**0.5, float(row["se_usd"]), delta=0.00501)
