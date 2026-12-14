"""Monthly KES employer-cost scenario; caller verifies all rates and applicability."""
import math


def amount(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0:
        raise ValueError(f'{name}: finite nonnegative number required')
    return value


def calculate(plan):
    """All inputs required. Contributions are explicit amounts, not statutory rates."""
    fields = ('basic_pay', 'housing', 'overtime', 'other_cash_pay', 'employer_nssf', 'employer_ahl', 'employer_other_statutory', 'wiba', 'other_benefits', 'training_equipment', 'employee_paye', 'employee_nssf', 'employee_sha', 'employee_ahl', 'other_employee_deductions')
    a = {k: amount(plan[k], k) for k in fields}
    headcount = amount(plan['headcount'], 'headcount')
    if headcount < 1 or int(headcount) != headcount:
        raise ValueError('headcount must be a positive integer')
    gross = sum(a[k] for k in fields[:4])
    deductions = sum(a[k] for k in fields[10:])
    if deductions > gross:
        raise ValueError('deductions exceed gross cash pay')
    employer_extra = sum(a[k] for k in fields[4:10])
    total = gross + employer_extra
    if not all(math.isfinite(x) for x in (gross, deductions, total, total * headcount, total * headcount * 12)):
        raise ValueError('nonfinite result')
    return {'gross_cash_per_worker': round(gross, 2), 'employee_deductions_per_worker': round(deductions, 2), 'net_cash_per_worker': round(gross-deductions, 2), 'employer_extra_per_worker': round(employer_extra, 2), 'monthly_employer_cost': round(total*headcount, 2), 'annualised_employer_cost': round(total*headcount*12, 2)}
