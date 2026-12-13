"""Offline seven-day price outlook; no network, storage, or price release."""
import argparse
import json
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


KEYS = ("sku", "grade", "market", "channel", "merchant", "unit", "price_basis")


def money(n):
    return str(n.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def outlook(data):
    try:
        series = data["series"]
        if any(not isinstance(series[k], str) or not series[k].strip() for k in KEYS):
            raise ValueError("missing series metadata")
        if series["currency"] != "KES" or series["price_type"] != "regular":
            raise ValueError("only comparable regular KES prices")
        asof = date.fromisoformat(data["as_of_eat"])
        prices = {}
        for row in data["observations"]:
            if row["series"] != series or row["status"] != "verified" or row["unit_verified"] is not True:
                raise ValueError("incomparable or unverified observation")
            if not isinstance(row["source_ref"], str) or not row["source_ref"].strip():
                raise ValueError("missing source reference")
            day = date.fromisoformat(row["date_eat"])
            p = Decimal(str(row["price_kes"]))
            if not p.is_finite() or p <= 0 or day > asof or day in prices:
                raise ValueError("invalid, future or duplicate observation")
            prices[day] = p
        dates = [asof - timedelta(days=7*i) for i in range(5, -1, -1)]
        result = {"series": series, "as_of_eat": asof.isoformat(), "target_date_eat": (asof+timedelta(days=7)).isoformat(), "status": "HOLD", "approval": "RESEARCH_ONLY"}
        if dates[-1] in prices and dates[-2] in prices:
            change = (prices[dates[-1]]/prices[dates[-2]]-1)*100
            magnitude = abs(change)
            result["weekly_observed_change_pct"] = money(change)
            result["alert"] = ("MAJOR_" if magnitude >= 20 else "SIGNIFICANT_") + ("RISE" if change > 0 else "DROP") if magnitude >= 10 else "BELOW_THRESHOLD"
        if not all(d in prices for d in dates):
            result["reason"] = "Need six exact weekly observations ending on as-of date; no imputation"
            return result
        p = [prices[d] for d in dates]
        actual = p[2:]
        naive = p[1:-1]
        trend = [2*p[i]-p[i-1] for i in range(1,5)]
        nmae = sum(abs(a-b) for a,b in zip(actual,naive))/4
        tmae = sum(abs(a-b) for a,b in zip(actual,trend))/4
        candidate = 2*p[-1]-p[-2]
        use_trend = min(trend+[candidate]) > 0 and tmae < nmae
        point = candidate if use_trend else p[-1]
        result.update(status="EXPLORATORY", method="weekly_trend" if use_trend else "last_observation", baseline_price_kes=money(p[-1]), projected_price_kes=money(point), projected_change_pct=money((point/p[-1]-1)*100), naive_mae_kes=money(nmae), trend_mae_kes=money(tmae), validation_folds=4, limitation="Small historical comparison; not calibrated, no probability interval or validated live forecast. Operator must verify sources and causes.")
        return result
    except (KeyError, TypeError, ValueError, InvalidOperation, OverflowError, AttributeError) as exc:
        return {"status": "HOLD", "reason": str(exc), "approval": "RESEARCH_ONLY"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="Verified single-series JSON file outside Git")
    args = parser.parse_args()
    try:
        with open(args.input, encoding="utf-8") as f:
            result = outlook(json.load(f))
    except (OSError, ValueError) as exc:
        result = {"status": "HOLD", "reason": str(exc), "approval": "RESEARCH_ONLY"}
    print(json.dumps(result, indent=2))
    return 2 if result["status"] == "HOLD" else 0


if __name__ == "__main__":
    raise SystemExit(main())
