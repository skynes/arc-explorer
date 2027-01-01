import csv
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from rank_local import DEVICES, destination, ranking


class DeviceRankingTests(unittest.TestCase):
    def test_published_tables(self):
        for ram, count in {"4": 5, "6": 3, "8": 6, "12": 6, "16plus": 6}.items():
            with self.subTest(ram=ram):
                text = ranking(ram)
                self.assertEqual(destination(ram).read_text(encoding="utf-8"), text)
                rows = list(csv.DictReader(text.splitlines()))
                self.assertEqual(len(rows), count)
                self.assertEqual({row["device"] for row in rows}, {DEVICES[ram]})
                self.assertEqual({row["quant"] for row in rows}, {"Q4_K_M" if ram == "6" else "Q4_0"})
                speeds = [float(row["decode_tps"]) for row in rows]
                self.assertEqual(speeds, sorted(speeds, reverse=True))

    def test_exclusions(self):
        self.assertNotIn("qwen3-4b", ranking("4"))
        self.assertNotIn("tinyllama", ranking("6"))
        self.assertNotIn("Q8_0", ranking("6"))
        self.assertIn("gemma-2-2b-it", ranking("6").splitlines()[1])
