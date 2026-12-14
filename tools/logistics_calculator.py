"""Offline KES freight costing. All inputs required; zero must be explicit.
Use: python tools/logistics_calculator.py scenario.json
Costs exclude recoverable tax; include nonrecoverable tax in applicable costs.
No routing, live quotes, booking, or approved customer fees.
"""
import json
import math
import sys


def number(obj, key, positive=False):
    value = obj[key]
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{key}: numeric input required")
    if not math.isfinite(value) or value < 0 or (positive and value == 0):
        raise ValueError(f"{key}: invalid amount")
    return float(value)


def money(value):
    if not math.isfinite(value):
        raise ValueError("nonfinite result")
    return round(value, 2)


def allocate(total, weights):
    """Allocate rounded cents by cumulative weight, preserving route total."""
    cents = round(total * 100)
    result, cumulative, previous = [], 0.0, 0
    for i, weight in enumerate(weights):
        cumulative += weight
        end = cents if i == len(weights) - 1 else round(cents * cumulative / sum(weights))
        result.append((end - previous) / 100)
        previous = end
    return result


def calculate(plan):
    """Compare one own-vehicle trip with one equivalent outsourced consignment.
    Each stop is one customer delivery; kg is gross loaded mass incl packaging.
    Volume is packed cubic metres. Density is the carrier's kg/m3 rule (0 if none).
    Quote is verified total freight excluding separately entered extras/handling.
    Return credit is verified net contribution not already included elsewhere.
    Common costs are shared; stop-specific costs are directly attributed.
    Capacity checks cover declared payload and volume, not axle or legal limits.
    """
    stops = plan['stops']
    if not isinstance(stops, list) or not stops:
        raise ValueError('at least one stop required')
    ids = [s['id'] for s in stops]
    if any(not isinstance(i, str) or not i.strip() for i in ids) or len(set(ids)) != len(ids):
        raise ValueError('unique nonempty stop IDs required')
    weights = [number(s, 'kg', True) for s in stops]
    volumes = [number(s, 'm3', True) for s in stops]
    kg, m3 = sum(weights), sum(volumes)
    handling = [number(s, 'handling_kes') for s in stops]
    own_stop = [number(s, 'own_stop_kes') for s in stops]
    out_stop = [number(s, 'outsourced_stop_kes') for s in stops]
    margin = number(plan, 'margin_pct') / 100
    if margin >= 1:
        raise ValueError('margin_pct must be below 100')
    own, out = plan['own'], plan['outsourced']
    payload = number(own, 'payload_kg', True)
    capacity = number(own, 'capacity_m3', True)
    return_kg = number(own, 'return_kg')
    return_m3 = number(own, 'return_m3')
    if (return_kg == 0) != (return_m3 == 0):
        raise ValueError('return cargo mass and volume must agree')
    km = number(own, 'outbound_km', True) + number(own, 'return_km')
    if return_kg and not number(own, 'return_km'):
        raise ValueError('return cargo requires return distance')
    litres = km / number(own, 'km_per_litre', True)
    fuel = litres * number(own, 'fuel_kes_per_litre', True)
    own_shared = fuel + km * number(own, 'wear_kes_per_km') + sum(number(own, k) for k in ('driver_kes', 'tolls_kes', 'refrigeration_kes', 'other_kes')) + number(own, 'waiting_hours') * number(own, 'waiting_kes_per_hour')
    credit = number(own, 'return_credit_kes')
    if credit > own_shared or (credit and not return_kg):
        raise ValueError('return credit requires cargo and cannot exceed shared costs')
    own_shared -= credit
    density = number(out, 'volumetric_kg_per_m3')
    chargeable = [max(w, v * density) for w, v in zip(weights, volumes)]
    out_shared = number(out, 'quote_kes') + sum(number(out, k) for k in ('last_mile_kes', 'waiting_kes', 'refrigeration_kes', 'other_kes'))
    own_ok = max(kg, return_kg) <= payload and max(m3, return_m3) <= capacity
    out_ok = kg <= number(out, 'payload_kg', True) and m3 <= number(out, 'capacity_m3', True)
    result = {'gross_kg': kg, 'packed_m3': m3, 'estimated_fuel_litres': round(litres, 3), 'fuel_cost_kes': money(fuel), 'chargeable_kg_estimate': round(sum(chargeable), 3), 'options': {}}
    for name, shared, direct, basis, feasible in [('own', own_shared, own_stop, weights, own_ok), ('outsourced', out_shared, out_stop, chargeable, out_ok)]:
        shares = allocate(shared, basis)
        rows = []
        for i, stop_id in enumerate(ids):
            freight, handle = money(shares[i] + direct[i]), money(handling[i])
            rows.append({'id': stop_id, 'freight_cost_kes': freight, 'handling_cost_kes': handle, 'candidate_logistics_fee_kes': money(freight / (1 - margin)) if feasible else None, 'candidate_handling_fee_kes': money(handle / (1 - margin)) if feasible else None})
        total = money(sum(r['freight_cost_kes'] + r['handling_cost_kes'] for r in rows))
        result['options'][name] = {'declared_capacity_ok': feasible, 'total_cost_kes': total, 'cost_per_gross_kg_kes': money(total / kg), 'stops': rows}
    viable = [name for name, option in result['options'].items() if option['declared_capacity_ok']]
    result['lower_cost_capacity_ok_option'] = min(viable, key=lambda name: result['options'][name]['total_cost_kes']) if viable else None
    return result


def rate_change(previous, current):
    """Caller must verify equivalent service, unit, currency and quote basis."""
    old = number({'rate': previous}, 'rate', True)
    new = number({'rate': current}, 'rate')
    return {'change': money(new - old), 'change_pct': round((new - old) / old * 100, 4)}


if __name__ == '__main__':
    try:
        if len(sys.argv) != 2:
            raise ValueError('usage: logistics_calculator.py scenario.json')
        with open(sys.argv[1], encoding='utf-8') as source:
            print(json.dumps(calculate(json.load(source)), indent=2, allow_nan=False))
    except (OSError, ValueError, KeyError, TypeError, OverflowError) as exc:
        print(f'HOLD: {exc}', file=sys.stderr)
        sys.exit(2)
