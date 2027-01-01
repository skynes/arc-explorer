import csv
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from compare_local import SNAPSHOT, estimate


class LocalTests(unittest.TestCase):
    def test_snapshot(self):
        with SNAPSHOT.open(encoding="utf-8", newline="") as source:
            rows = list(csv.DictReader(source))
        keys = {tuple(row[field] for field in ("device", "model", "runtime", "backend", "quant")) for row in rows}
        self.assertEqual(len(keys), 252)
        self.assertEqual(len(rows), len(keys))
        self.assertEqual(sum(estimate(row, 256, 48) is not None for row in rows), 208)

    def test_time_and_energy(self):
        row = dict(status="ok", prefill_tps="128", decode_tps="16",
                   prefill_uj_per_token="1000", decode_uj_per_token="2000")
        self.assertEqual(estimate(row, 256, 48), (5, 0.352))
        row["decode_uj_per_token"] = ""
        self.assertEqual(estimate(row, 256, 48), (5, None))
        self.assertIsNone(estimate({"status": "failed"}, 256, 48))
        with self.assertRaises(ValueError):
            estimate(row, 0, 48)
