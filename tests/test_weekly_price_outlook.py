import unittest
from datetime import date, timedelta
from tools.weekly_price_outlook import outlook


def sample(prices):
    asof = date(2026, 12, 13)
    series = dict(sku="synthetic", grade="A", market="test", channel="wholesale", merchant="test", unit="kg", price_basis="net item-only", currency="KES", price_type="regular")
    return dict(as_of_eat=asof.isoformat(), series=series, observations=[dict(series=series.copy(), date_eat=(asof-timedelta(days=7*(len(prices)-1-i))).isoformat(), price_kes=p, status="verified", unit_verified=True, source_ref="SYNTHETIC_TEST_ONLY") for i,p in enumerate(prices)])


class WeeklyTest(unittest.TestCase):
    def test_linear(self):
        r=outlook(sample([50,60,70,80,90,100])); self.assertEqual(r["method"],"weekly_trend"); self.assertEqual(r["projected_price_kes"],"110.00"); self.assertEqual(r["trend_mae_kes"],"0.00")
    def test_flat(self):
        r=outlook(sample([100]*6)); self.assertEqual(r["method"],"last_observation"); self.assertEqual(r["alert"],"BELOW_THRESHOLD")
    def test_major_drop(self):
        self.assertEqual(outlook(sample([100,100,100,100,100,70]))["alert"],"MAJOR_DROP")
    def test_boundary(self):
        for val,alert in [(80,"MAJOR_DROP"),(90,"SIGNIFICANT_DROP"),(110,"SIGNIFICANT_RISE"),(120,"MAJOR_RISE"),(109.99,"BELOW_THRESHOLD")]:
            self.assertEqual(outlook(sample([100]*5+[val]))["alert"],alert)
    def test_missing(self):
        self.assertEqual(outlook(sample([100,80]))["status"],"HOLD")
    def test_invalid(self):
        for val in [0,-1,"NaN","Infinity"]:
            self.assertEqual(outlook(sample([100]*5+[val]))["status"],"HOLD")
    def test_mixed_series(self):
        d=sample([100]*6); d["observations"][0]["series"]["grade"]="B"; self.assertEqual(outlook(d)["status"],"HOLD")
    def test_unverified(self):
        d=sample([100]*6); d["observations"][0]["status"]="unverified"; self.assertEqual(outlook(d)["status"],"HOLD")
    def test_duplicate(self):
        d=sample([100]*6); d["observations"].append(d["observations"][0]); self.assertEqual(outlook(d)["status"],"HOLD")
    def test_promo(self):
        d=sample([100]*6); d["series"]["price_type"]="offer"; self.assertEqual(outlook(d)["status"],"HOLD")
    def test_future(self):
        d=sample([100]*6); d["observations"][-1]["date_eat"]="2026-12-14"; self.assertEqual(outlook(d)["status"],"HOLD")


if __name__ == "__main__":
    unittest.main()
