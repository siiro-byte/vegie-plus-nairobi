"""Estimate staffing per role and comparable shift; no roster or hiring approval."""
import math


def number(value, name, positive=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value < 0 or (positive and value == 0):
        raise ValueError(f'{name}: invalid number')
    return value


def calculate(tasks, shift_minutes, nonproductive_minutes, utilisation, minimum_coverage):
    """Tasks: quantity and minutes_per_unit; workload for one role, one shift."""
    shift = number(shift_minutes, 'shift_minutes', True)
    excluded = number(nonproductive_minutes, 'nonproductive_minutes')
    util = number(utilisation, 'utilisation', True)
    coverage = number(minimum_coverage, 'minimum_coverage')
    if excluded >= shift or util > 1 or int(coverage) != coverage or not isinstance(tasks, list) or not tasks:
        raise ValueError('invalid shift, utilisation, coverage or tasks')
    work = sum(number(t['quantity'], 'quantity') * number(t['minutes_per_unit'], 'minutes_per_unit', True) for t in tasks)
    effective = (shift-excluded)*util
    if not math.isfinite(work) or not math.isfinite(work/effective):
        raise ValueError('nonfinite workload')
    required = max(int(coverage), math.ceil(work/effective))
    return {'workload_minutes': round(work, 2), 'productive_minutes_per_worker': round(effective, 2), 'estimated_workers': required, 'spare_productive_minutes': round(required*effective-work, 2)}
