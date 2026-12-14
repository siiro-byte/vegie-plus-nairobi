import unittest
from tools.workforce_cost_calculator import calculate as cost
from tools.curriculum_evaluator import evaluate, WEIGHTS
from tools.staffing_capacity_calculator import calculate as staff


def pay():
    return dict(basic_pay=30000, housing=5000, overtime=1000, other_cash_pay=0, employer_nssf=1500, employer_ahl=500, employer_other_statutory=100, wiba=200, other_benefits=300, training_equipment=400, employee_paye=2000, employee_nssf=1500, employee_sha=900, employee_ahl=500, other_employee_deductions=100, headcount=2)


class HRTests(unittest.TestCase):
    def test_cost(self):
        r = cost(pay())
        self.assertEqual(r['gross_cash_per_worker'], 36000)
        self.assertEqual(r['net_cash_per_worker'], 31000)
        self.assertEqual(r['monthly_employer_cost'], 78000)
        self.assertEqual(r['annualised_employer_cost'], 936000)

    def test_cost_missing(self):
        p = pay(); del p['wiba']
        with self.assertRaises(KeyError): cost(p)

    def test_cost_invalid(self):
        for k, v in [('headcount', 1.5), ('headcount', 0), ('basic_pay', -1), ('housing', float('nan')), ('employee_paye', 999999), ('wiba', True)]:
            p = pay(); p[k] = v
            with self.subTest(k=k, v=v), self.assertRaises(ValueError): cost(p)

    def test_curriculum(self):
        self.assertEqual(evaluate(dict.fromkeys(WEIGHTS, 80), True)['weighted_score'], 80)
        s = dict.fromkeys(WEIGHTS, 0); s['relevance'] = 100
        self.assertEqual(evaluate(s, True)['weighted_score'], 30)

    def test_curriculum_hold(self):
        s = dict.fromkeys(WEIGHTS, 80); s['outcomes'] = None
        self.assertIsNone(evaluate(s, True)['weighted_score'])
        self.assertEqual(evaluate(s, True)['evidence_coverage_pct'], 90)
        self.assertEqual(evaluate(dict.fromkeys(WEIGHTS, 100), False)['status'], 'HOLD')

    def test_curriculum_invalid(self):
        s = dict.fromkeys(WEIGHTS, 80); s['practical'] = 101
        with self.assertRaises(ValueError): evaluate(s, True)
        with self.assertRaises(ValueError): evaluate({}, True)

    def test_staff(self):
        r = staff([{'quantity': 100, 'minutes_per_unit': 5}], 480, 60, .8, 1)
        self.assertEqual(r['estimated_workers'], 2)
        self.assertEqual(r['productive_minutes_per_worker'], 336)
        self.assertEqual(r['spare_productive_minutes'], 172)

    def test_staff_minimum(self):
        self.assertEqual(staff([{'quantity': 0, 'minutes_per_unit': 5}], 480, 60, 1, 2)['estimated_workers'], 2)

    def test_staff_invalid(self):
        t = [{'quantity': 100, 'minutes_per_unit': 5}]
        for s, e, u, c in [(480,480,1,1),(480,0,0,1),(480,0,1.1,1),(480,0,1,1.5)]:
            with self.subTest(s=s,e=e,u=u,c=c), self.assertRaises(ValueError): staff(t,s,e,u,c)
        with self.assertRaises(ValueError): staff([],480,0,1,1)
        with self.assertRaises(ValueError): staff([{'quantity': -1,'minutes_per_unit': 5}],480,0,1,1)


if __name__ == '__main__':
    unittest.main()
