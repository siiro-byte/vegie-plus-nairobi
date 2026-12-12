"""Synthetic fixtures only; never actual observations or approved commercial rates."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from decimal import Decimal as D
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from price_gauge import gauge, MARKET_FIELDS, OUTPUT_FIELDS


def row(i, price, grams, **changes):
    r = dict(zip(MARKET_FIELDS, [str(i), "test", "A", "Nairobi", "retail", f"seller{i}", f"group{i}", "2026-12-12", "KES", "net", "excluded", "regular", "available", "verified", "verified", "yes", str(price), str(grams), f"synthetic-{i}"]))
    return dict(r, **changes)


def config(**changes):
    c = dict(sku="test", grade="A", market="Nairobi", channel="retail", as_of_eat="2026-12-13", max_age_days=7, input_status="verified", tax_basis="net", cost_evidence_ref="synthetic-cost", cost_observed_date_eat="2026-12-12", cost_max_age_days=7, parameter_approval_ref="synthetic-parameters", sale_weight_g=500, procurement_price_kes=100, procurement_weight_g=1000, shrinkage_fraction="0.05", margin_floor_fraction="0.20", rounding_increment_kes="0.01", rounding_tolerance_kes_per_kg=0, rounding_mode="down", tier="staple", adjustment_fraction="-0.05", packaging_cost=3, handling_cost=2, net_delivery_cost=2, credit_reserve=0, other_cost=0)
    return dict(c, **changes)


class TestGauge(unittest.TestCase):
    def setUp(self):
        self.rows = [row(1, 100, 500), row(2, 180, 1000), row(3, 135, 750)]

    def test_normalization_and_pack(self):
        a = gauge(self.rows, config())
        self.assertEqual(a["median_kes_per_kg"], D(180))
        self.assertEqual(a["candidate_pack_price_kes"], D("85.50"))
        self.assertEqual(a["candidate_kes_per_kg"], D(171))
        self.assertGreaterEqual(a["contribution_margin"], D("0.20"))
        self.assertEqual(a["approval_status"], "owner_review_required")

    def test_weight_parity(self):
        a = gauge(self.rows, config(sale_weight_g=1000))
        self.assertEqual(a["candidate_pack_price_kes"], D(171))

    def test_exclusions(self):
        invalid = [dict(price_type="promotion"), dict(net_weight_verified="no"), dict(net_weight_g="0"), dict(observed_date_eat="2026-11-01"), dict(observed_date_eat="2026-12-14"), dict(grade="B"), dict(channel="wholesale"), dict(identity_status="unknown"), dict(verification_status="unverified"), dict(delivery_basis="included"), dict(availability="unknown"), dict(currency="USD"), dict(tax_basis="unknown"), dict(price_kes="NaN")]
        a = gauge(self.rows + [row(i+10, 1, 1000, **c) for i, c in enumerate(invalid)], config())
        self.assertEqual(a["source_count"], 3)
        self.assertEqual(a["rejected_observations"], len(invalid))
        self.assertEqual(a["median_kes_per_kg"], D(180))

    def test_independence_and_latest(self):
        a = gauge(self.rows + [row(4, 1, 1000, independent_group="group1", observed_date_eat="2026-12-11"), row(5, 200, 1000, independent_group="group1"), self.rows[0]], config())
        self.assertEqual(a["source_count"], 3)
        self.assertEqual(a["median_kes_per_kg"], D(180))
        self.assertEqual(a["rejected_observations"], 1)

    def test_provisional_and_no_sources(self):
        for n in (0, 1, 2):
            a = gauge(self.rows[:n], config())
            self.assertEqual(a["decision"], "HOLD_BENCHMARK")
            self.assertEqual(a["candidate_pack_price_kes"], "")

    def test_margin_conflict(self):
        a = gauge(self.rows, config(procurement_price_kes=200))
        self.assertEqual(a["decision"], "HOLD_PRICE_CONFLICT")
        self.assertEqual(a["candidate_pack_price_kes"], "")

    def test_invalid_inputs(self):
        for changes in (dict(shrinkage_fraction=1), dict(margin_floor_fraction=1), dict(packaging_cost=None), dict(sale_weight_g=0), dict(input_status="unverified"), dict(parameter_approval_ref=""), dict(tax_basis="unknown"), dict(adjustment_fraction=0), dict(rounding_increment_kes="0.001"), dict(procurement_weight_g="Infinity"), dict(cost_observed_date_eat="2026-11-01")):
            with self.subTest(changes=changes):
                a = gauge(self.rows, config(**changes))
                self.assertTrue(a["decision"].startswith("HOLD_INPUTS"))
                self.assertEqual(a["candidate_pack_price_kes"], "")

    def test_rounding_parity_conflict(self):
        a = gauge(self.rows, config(adjustment_fraction="-0.001", rounding_mode="up", rounding_increment_kes=1))
        self.assertEqual(a["decision"], "HOLD_PRICE_CONFLICT")

    def test_weight_rounding_tolerance(self):
        a = gauge(self.rows, config(rounding_increment_kes=1))
        self.assertEqual(a["decision"], "HOLD_WEIGHT_PARITY")
        a = gauge(self.rows, config(rounding_increment_kes=1, rounding_tolerance_kes_per_kg=1))
        self.assertEqual(a["candidate_kes_per_kg"], D(170))

    def test_specialty(self):
        a = gauge(self.rows, config(tier="specialty", adjustment_fraction="0.1"))
        self.assertEqual(a["candidate_pack_price_kes"], D(99))

    def test_cli_and_blank_schemas(self):
        for name, header in (("MARKET_PRICE_LOG.csv", MARKET_FIELDS), ("PRICE_GAUGE_OUTPUT.csv", OUTPUT_FIELDS)):
            with open(ROOT / "pricing" / name, newline="") as f:
                self.assertEqual(list(csv.reader(f)), [header])
        with tempfile.TemporaryDirectory() as tmp:
            m, c = Path(tmp) / "market.csv", Path(tmp) / "config.json"
            with m.open("w", newline="") as f:
                w = csv.DictWriter(f, fieldnames=MARKET_FIELDS)
                w.writeheader()
                w.writerows(self.rows)
            c.write_text(json.dumps(config()), encoding="utf-8")
            cmd = [sys.executable, str(ROOT / "tools" / "price_gauge.py"), "--market-log", str(m), "--config", str(c)]
            result = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(list(csv.DictReader(result.stdout.splitlines()))[0]["candidate_pack_price_kes"], "85.50")
            c.write_text(json.dumps(config(procurement_price_kes=200)), encoding="utf-8")
            result = subprocess.run(cmd, capture_output=True, text=True)
            self.assertEqual(result.returncode, 2)
            self.assertIn("HOLD_PRICE_CONFLICT", result.stdout)


if __name__ == "__main__":
    unittest.main()
