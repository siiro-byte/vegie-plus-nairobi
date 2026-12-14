"""Compare programmes, not people. No automated hiring or accreditation decision."""
import math

WEIGHTS = {'relevance': 30, 'practical': 25, 'recognition': 20, 'attachment': 15, 'outcomes': 10}


def evaluate(scores, accreditation_verified):
    """Scores 0–100 with evidence, None if unknown; no imputation or partial ranking."""
    if not isinstance(accreditation_verified, bool) or set(scores) != set(WEIGHTS):
        raise ValueError('explicit accreditation flag and exact criteria required')
    for name, value in scores.items():
        if value is not None and (isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not 0 <= value <= 100):
            raise ValueError(f'{name}: score must be 0–100 or None')
    missing = [k for k in WEIGHTS if scores[k] is None]
    coverage = sum(w for k, w in WEIGHTS.items() if scores[k] is not None)
    eligible = accreditation_verified and not missing
    return {'status': 'COMPARABLE' if eligible else 'HOLD', 'evidence_coverage_pct': coverage, 'missing_criteria': missing, 'weighted_score': round(sum(scores[k]*w for k, w in WEIGHTS.items())/100, 2) if eligible else None}
