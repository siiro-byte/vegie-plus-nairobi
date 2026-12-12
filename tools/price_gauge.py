"""Offline price and verified net-weight gauge. Python 3.10+; standard library only."""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_CEILING, ROUND_FLOOR, ROUND_HALF_UP
from statistics import median

MARKET_FIELDS = "observation_id,sku,grade,market,channel,merchant,independent_group,observed_date_eat,currency,tax_basis,delivery_basis,price_type,availability,identity_status,verification_status,net_weight_verified,price_kes,net_weight_g,source_ref".split(",")
OUTPUT_FIELDS = "as_of_eat,sku,grade,market,channel,sale_weight_g,source_count,accepted_observations,rejected_observations,exclusions,benchmark_status,median_kes_per_kg,range_low_kes_per_kg,range_high_kes_per_kg,cost_per_pack_kes,minimum_pack_price_kes,target_pack_price_kes,candidate_pack_price_kes,candidate_kes_per_kg,contribution_margin,decision,approval_status,source_refs,cost_evidence_ref,parameter_approval_ref".split(",")
COST_FIELDS = "packaging_cost,handling_cost,net_delivery_cost,credit_reserve,other_cost".split(",")


def number(value, name, positive=False):
    try:
        if isinstance(value, bool):
            raise ValueError(name)
        x = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError(f"Invalid or missing {name}") from None
    if not x.is_finite() or x < 0 or (positive and x == 0):
        raise ValueError(f"Invalid {name}")
    return x


def required(mapping, key):
    value = mapping.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing {key}")
    return value.strip()


def rounded(value, increment, mode):
    return (value / increment).to_integral_value(rounding=mode) * increment


def gauge(rows, cfg):
    keys = ("sku", "grade", "market", "channel")
    for key in keys:
        required(cfg, key)
    today = date.fromisoformat(required(cfg, "as_of_eat"))
    age = cfg.get("max_age_days")
    if type(age) is not int or age < 0:
        raise ValueError("max_age_days must be an approved nonnegative integer")
    groups = defaultdict(list)
    rejected = Counter()
    seen = set()
    accepted = 0
    for row in rows:
        try:
            if None in row or any(v is None for v in row.values()):
                raise ValueError("malformed_row")
            if any(row.get(k) != cfg[k] for k in keys):
                raise ValueError("incompatible_product_or_market")
            expected = {"currency": "KES", "tax_basis": "net", "delivery_basis": "excluded", "price_type": "regular", "availability": "available", "identity_status": "verified", "verification_status": "verified", "net_weight_verified": "yes"}
            for key, value in expected.items():
                if row.get(key) != value:
                    raise ValueError(key)
            obs = required(row, "observation_id")
            group = required(row, "independent_group")
            required(row, "merchant")
            ref = required(row, "source_ref")
            observed = date.fromisoformat(required(row, "observed_date_eat"))
            elapsed = (today - observed).days
            if elapsed < 0 or elapsed > age:
                raise ValueError("stale_or_future")
            price = number(row.get("price_kes"), "price_kes", True)
            weight = number(row.get("net_weight_g"), "net_weight_g", True)
            if obs in seen:
                raise ValueError("duplicate_observation")
            seen.add(obs)
            groups[group].append((observed, price * 1000 / weight, ref))
            accepted += 1
        except (ValueError, TypeError) as exc:
            rejected[str(exc)] += 1
    values, refs = [], set()
    for entries in groups.values():
        latest = max(x[0] for x in entries)
        current = [x for x in entries if x[0] == latest]
        values.append(median(sorted({x[1] for x in current})))
        refs.update(x[2] for x in current)
    count = len(values)
    benchmark = median(values) if values else None
    out = dict.fromkeys(OUTPUT_FIELDS, "")
    out.update({k: cfg[k] for k in keys})
    out.update(as_of_eat=today.isoformat(), source_count=count, accepted_observations=accepted,
               rejected_observations=sum(rejected.values()), exclusions=json.dumps(rejected, sort_keys=True),
               benchmark_status="qualified" if count >= 3 else "provisional" if count else "unavailable",
               approval_status="owner_review_required", source_refs="; ".join(sorted(refs)))
    if values:
        out.update(median_kes_per_kg=benchmark, range_low_kes_per_kg=min(values), range_high_kes_per_kg=max(values))
    # A benchmark can be calculated without an approved cost/price proposal.
    try:
        if cfg.get("input_status") != "verified" or cfg.get("tax_basis") != "net":
            raise ValueError("verified net-basis costs and weights required")
        out["cost_evidence_ref"] = required(cfg, "cost_evidence_ref")
        out["parameter_approval_ref"] = required(cfg, "parameter_approval_ref")
        cost_day = date.fromisoformat(required(cfg, "cost_observed_date_eat"))
        cost_age = cfg.get("cost_max_age_days")
        if type(cost_age) is not int or cost_age < 0 or not 0 <= (today - cost_day).days <= cost_age:
            raise ValueError("stale_or_future_cost")
        sale = number(cfg.get("sale_weight_g"), "sale_weight_g", True)
        purchase = number(cfg.get("procurement_price_kes"), "procurement_price_kes", True)
        input_weight = number(cfg.get("procurement_weight_g"), "procurement_weight_g", True)
        shrink = number(cfg.get("shrinkage_fraction"), "shrinkage_fraction")
        floor = number(cfg.get("margin_floor_fraction"), "margin_floor_fraction")
        increment = number(cfg.get("rounding_increment_kes"), "rounding_increment_kes", True)
        if shrink >= 1 or floor >= 1 or increment != increment.quantize(Decimal("0.01")):
            raise ValueError("invalid shrinkage, margin or currency increment")
        tolerance = number(cfg.get("rounding_tolerance_kes_per_kg"), "rounding_tolerance_kes_per_kg")
        adjustment = Decimal(str(cfg.get("adjustment_fraction")))
        if not adjustment.is_finite() or adjustment <= -1:
            raise ValueError("invalid adjustment_fraction")
        tier = cfg.get("tier")
        if tier not in ("staple", "specialty") or (tier == "staple" and adjustment >= 0):
            raise ValueError("invalid tier or staple adjustment")
        mode = {"down": ROUND_FLOOR, "up": ROUND_CEILING, "nearest": ROUND_HALF_UP}.get(cfg.get("rounding_mode"))
        if mode is None:
            raise ValueError("approved rounding_mode required")
        cost = purchase * sale / input_weight / (1 - shrink) + sum(number(cfg.get(k), k) for k in COST_FIELDS)
        minimum = rounded(cost / (1 - floor), increment, ROUND_CEILING)
        out.update(sale_weight_g=sale, cost_per_pack_kes=cost, minimum_pack_price_kes=minimum)
    except (ValueError, InvalidOperation, TypeError) as exc:
        out["decision"] = "HOLD_INPUTS: " + str(exc)
        return out
    if count < 3:
        out["decision"] = "HOLD_BENCHMARK"
        return out
    parity = benchmark * sale / 1000
    raw_target = parity * (1 + adjustment)
    target = rounded(raw_target, increment, mode)
    out["target_pack_price_kes"] = target
    if target <= 0 or target < minimum or (tier == "staple" and target >= parity):
        out["decision"] = "HOLD_PRICE_CONFLICT"
        return out
    if abs(target - raw_target) * 1000 / sale > tolerance:
        out["decision"] = "HOLD_WEIGHT_PARITY"
        return out
    out.update(candidate_pack_price_kes=target, candidate_kes_per_kg=target * 1000 / sale,
               contribution_margin=(target - cost) / target, decision="CANDIDATE_ONLY")
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--market-log", required=True)
    parser.add_argument("--config", required=True)
    args = parser.parse_args(argv)
    try:
        with open(args.config, encoding="utf-8") as f:
            cfg = json.load(f, parse_float=Decimal)
        with open(args.market_log, encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != MARKET_FIELDS:
                raise ValueError("Market log header must match MARKET_PRICE_LOG.csv")
            result = gauge(reader, cfg)
        writer = csv.DictWriter(sys.stdout, fieldnames=OUTPUT_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerow(result)
        return 0 if result["decision"] == "CANDIDATE_ONLY" else 2
    except (OSError, ValueError, TypeError, InvalidOperation, AttributeError) as exc:
        print(f"HOLD: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
