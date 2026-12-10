"""Prepare the identical, non-sensitive prompt for two independent AI systems."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ai_evidence import prompt

root = Path(__file__).resolve().parents[1]
excerpt = (root / 'data/raw/apple-fy2025-margin-excerpt.txt').read_text(encoding='utf-8').strip()
target = root / 'docs/ai-comparison-prompt.txt'
target.write_text(prompt('APPLE10K-P24', excerpt) + '\n', encoding='utf-8')
print('Prepared docs/ai-comparison-prompt.txt; no model was called.')
