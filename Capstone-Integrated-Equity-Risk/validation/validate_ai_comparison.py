"""Validate supplied raw responses; preserve strict failure separately from extraction."""
import json
import sys
from pathlib import Path
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / 'src'))
from ai_evidence import validate

source = (root / 'data/raw/apple-fy2025-margin-excerpt.txt').read_text(encoding='utf-8').strip()
gemma = (root / 'data/raw/ai-purdue-gemma-response.txt').read_text(encoding='utf-8')
claude_raw = (root / 'data/raw/ai-claude-sonnet-response.txt').read_text(encoding='utf-8')
claude_extracted = (root / 'data/processed/ai-claude-extracted.json').read_text(encoding='utf-8')
assert validate(gemma, 'APPLE10K-P24', source)['driver'] == 'products_gross_margin'
try:
    validate(claude_raw, 'APPLE10K-P24', source)
    raise AssertionError('Raw Claude response unexpectedly passed strict JSON')
except json.JSONDecodeError:
    pass
start = claude_raw.index('{')
assert json.loads(claude_raw[start:]) == json.loads(claude_extracted)
assert validate(claude_extracted, 'APPLE10K-P24', source)['driver'] == 'products_gross_margin'
print('PASS: Gemma raw; Claude raw strict JSON fails; labeled Claude extraction matches raw JSON and passes schema/quote checks.')
print('These checks do not establish future margin forecasts or complete human review.')
