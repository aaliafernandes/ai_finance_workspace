"""A reviewed qualitative proposal changes one selected downside driver, once."""
from ai_evidence import human_override, validate
from integrated import DOWNSIDE, calculate, portfolio


def compare(raw, source_id, source_text, approved, verified, reviewer_values):
    proposal = validate(raw, source_id, source_text)
    override = human_override(proposal, approved, reviewer_values, verified)
    if proposal['driver'] != 'products_gross_margin':
        raise ValueError('STOP: only the reviewed product margin link is supported')
    existing = calculate(DOWNSIDE)
    revised = dict(DOWNSIDE)
    revised.update(override)  # replace the existing path; never stack the adjustment twice
    after = calculate(revised)
    base = calculate()
    before_risk = portfolio(base['per_share'], existing['per_share'], evidence=False)
    after_risk = portfolio(base['per_share'], after['per_share'], evidence=False)
    return {'existing_margin': DOWNSIDE['products_gross_margin'],
            'reviewed_margin': reviewer_values, 'before_downside': existing['per_share'],
            'after_downside': after['per_share'], 'change': after['per_share'] - existing['per_share'],
            'before_risk': before_risk, 'after_risk': after_risk,
            'status': 'UNVERIFIED: pending full source, review and decision-use checks'}
