"""Reproduce the user's approved manual AI review; not the locked experiment."""
import json
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from manual_ai_workflow import compare

root = Path(__file__).resolve().parents[1]
source = (root / 'data/raw/apple-fy2025-margin-excerpt.txt').read_text(encoding='utf-8').strip()
response = (root / 'data/raw/ai-purdue-gemma-response.txt').read_text(encoding='utf-8')
approved_path = [.345, .343, .34, .34, .335]
result = compare(response, 'APPLE10K-P24', source, True, True, approved_path)
result['approval'] = 'User approved 0.5 percentage-point replacement on December 10, 2026.'
result['provenance'] = 'Gemma raw response; source and user review in docs/ai-comparison-record.md.'
result['scope'] = 'Ordinary AI-reviewed sensitivity, not the Locked Changed-Input Record.'
target = root / 'outputs/ai-reviewed-comparison.json'
target.write_text(json.dumps(result, indent=2) + '\n', encoding='utf-8')
print('AI-reviewed sensitivity saved; decision readiness remains UNVERIFIED.')
