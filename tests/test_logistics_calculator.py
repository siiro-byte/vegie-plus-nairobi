import copy
import unittest
from tools.logistics_calculator import allocate, calculate, rate_change


def scenario():
    return {'margin_pct': 16, 'stops': [
        {'id': 'A', 'kg': 100, 'm3': 1, 'handling_kes': 100, 'own_stop_kes': 50, 'outsourced_stop_kes': 0},
        {'id': 'B', 'kg': 200, 'm3': 1, 'handling_kes': 200, 'own_stop_kes': 0, 'outsourced_stop_kes': 100}],
        'own': {'payload_kg': 500, 'capacity_m3': 4, 'return_kg': 0, 'return_m3': 0, 'outbound_km': 100, 'return_km': 100, 'km_per_litre': 10, 'fuel_kes_per_litre': 200, 'wear_kes_per_km': 5, 'driver_kes': 300, 'tolls_kes': 100, 'refrigeration_kes': 200, 'other_kes': 0, 'waiting_hours': 2, 'waiting_kes_per_hour': 100, 'return_credit_kes': 0},
        'outsourced': {'payload_kg': 500, 'capacity_m3': 4, 'volumetric_kg_per_m3': 150, 'quote_kes': 4500, 'last_mile_kes': 300, 'waiting_kes': 0, 'refrigeration_kes': 100, 'other_kes': 0}}


class LogisticsTests(unittest.TestCase):
    def test_totals(self):
        r = calculate(scenario())
        self.assertEqual(r['fuel_cost_kes'], 4000)
        self.assertEqual(r['options']['own']['total_cost_kes'], 6150)
        self.assertEqual(r['options']['outsourced']['total_cost_kes'], 5300)
        self.assertEqual(r['lower_cost_capacity_ok_option'], 'outsourced')
        self.assertEqual(r['chargeable_kg_estimate'], 350)

    def test_allocation(self):
        self.assertEqual(allocate(100, [1, 1, 1]), [33.33, 33.34, 33.33])
        self.assertEqual(sum(allocate(100, [1, 1, 1])), 100)

    def test_fee_margin(self):
        row = calculate(scenario())['options']['own']['stops'][0]
        self.assertAlmostEqual(row['candidate_logistics_fee_kes'], row['freight_cost_kes'] / .84, places=2)
        self.assertEqual(row['candidate_handling_fee_kes'], 119.05)

    def test_return_cargo(self):
        p = scenario()
        p['own'].update(return_kg=100, return_m3=1, return_credit_kes=1000)
        self.assertEqual(calculate(p)['options']['own']['total_cost_kes'], 5150)

    def test_capacity(self):
        p = scenario()
        p['outsourced']['payload_kg'] = 200
        r = calculate(p)
        self.assertEqual(r['lower_cost_capacity_ok_option'], 'own')
        self.assertIsNone(r['options']['outsourced']['stops'][0]['candidate_logistics_fee_kes'])
        p['own']['capacity_m3'] = 1
        self.assertIsNone(calculate(p)['lower_cost_capacity_ok_option'])

    def test_invalid_values(self):
        for field, value in [('km_per_litre', 0), ('fuel_kes_per_litre', float('nan')), ('driver_kes', -1), ('tolls_kes', None), ('waiting_hours', True)]:
            p = scenario()
            p['own'][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                calculate(p)
        p = scenario()
        p['margin_pct'] = 100
        with self.assertRaises(ValueError):
            calculate(p)

    def test_missing_and_duplicate(self):
        p = scenario()
        del p['outsourced']['quote_kes']
        with self.assertRaises(KeyError):
            calculate(p)
        p = scenario()
        p['stops'].append(copy.deepcopy(p['stops'][0]))
        with self.assertRaises(ValueError):
            calculate(p)

    def test_invalid_return_credit(self):
        p = scenario()
        p['own']['return_credit_kes'] = 1
        with self.assertRaises(ValueError):
            calculate(p)

    def test_price_change(self):
        self.assertEqual(rate_change(100, 120), {'change': 20, 'change_pct': 20})
        self.assertEqual(rate_change(100, 90), {'change': -10, 'change_pct': -10})
        with self.assertRaises(ValueError):
            rate_change(0, 10)


if __name__ == '__main__':
    unittest.main()
