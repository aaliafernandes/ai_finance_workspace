"""Verify preserved JSON against saved baseline; does not execute finance model."""
import hashlib
import json
from decimal import Decimal as D
from pathlib import Path

root = Path(__file__).resolve().parents[1]
original = root / 'locked-experiment-result.json.json'
preserved = root / 'validation/locked-experiment-result.json'
baseline = json.loads((root / 'outputs/ai-reviewed-comparison.json').read_text(encoding='utf-8'), parse_float=D)
actual = json.loads(preserved.read_text(encoding='utf-8'), parse_float=D)
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
expected_sha = '9e3cb7325b2cbe2f6fd0f99ac985c264b30a2544d0ee6e33f15be512cfa51634'
assert sha(preserved) == expected_sha
if original.exists():
    assert sha(original) == sha(preserved)
old = baseline['reviewed_margin']
new = actual['reviewed_margin']
assert old == [D('.345'), D('.343'), D('.34'), D('.34'), D('.335')]
assert new == [D('.345'), D('.36'), D('.34'), D('.34'), D('.335')]
assert actual['before_downside'] == baseline['before_downside']
assert actual['after_risk']['risk_status'] == 'FAIL'
assert actual['after_risk']['evidence'] == 'UNVERIFIED'
assert D('89.50') <= actual['after_downside'] <= D('91.50')
for title, before, after in (
    ('value_usd_per_share', baseline['after_downside'], actual['after_downside']),
    ('loss_usd', baseline['after_risk']['existing_loss_dollars'], actual['after_risk']['existing_loss_dollars']),
    ('weight_fraction', baseline['after_risk']['max_weight'], actual['after_risk']['max_weight']),
    ('reduction_usd', baseline['after_risk']['reduction_dollars'], actual['after_risk']['reduction_dollars']),
):
    print(f'{title}: baseline={before} actual={after} delta={after-before}')
print('SHA256:', sha(preserved))
print('PASS: preserved SHA-256, saved margin paths, reported statuses and predicted range; no model execution.')
print('Original workspace download:', 'byte-matched' if original.exists() else 'not present; verified preserved SHA-256 only')
print('IMPORTANT: downloaded before_downside is older unreviewed comparison, not the locked baseline.')
