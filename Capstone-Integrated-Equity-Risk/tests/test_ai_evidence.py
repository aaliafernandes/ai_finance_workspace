import json
import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))
from ai_evidence import human_override, validate
from manual_ai_workflow import compare

class EvidenceGuardTests(unittest.TestCase):
    def setUp(self):
        self.source = 'A documented source sentence about product cost pressure.'
        self.obj = {'source_id':'A', 'quote':self.source, 'claim':'Cost pressure may affect margins.',
                    'driver':'products_gross_margin', 'direction':'down', 'uncertainty':'Not quantified.'}
    def test_exact_source_and_review_required(self):
        proposal = validate(json.dumps(self.obj), 'A', self.source)
        with self.assertRaises(ValueError): human_override(proposal, False, [.35]*5, True)
        with self.assertRaises(ValueError): human_override(proposal, True, [.35]*5, False)
        self.assertEqual(human_override(proposal, True, [.35]*5, True), {'products_gross_margin':[.35]*5})
    def test_fabricated_quote_and_schema_rejected(self):
        self.obj['quote'] = 'A fabricated unsupported quote.'
        with self.assertRaises(ValueError): validate(json.dumps(self.obj), 'A', self.source)
        with self.assertRaises(ValueError): validate('{}', 'A', self.source)
        with self.assertRaises(ValueError): validate('{broken', 'A', self.source)
    def test_invalid_driver_and_numeric_forecast_rejected(self):
        self.obj['driver'] = 'invented_driver'
        with self.assertRaises(ValueError): validate(json.dumps(self.obj), 'A', self.source)
        self.obj['driver'] = 'products_gross_margin'
        self.obj['claim'] = 'Future margin will be 35%.'
        with self.assertRaisesRegex(ValueError, 'numerical'): validate(json.dumps(self.obj), 'A', self.source)
    def test_workflow_requires_approval(self):
        with self.assertRaisesRegex(ValueError, 'human review'):
            compare(json.dumps(self.obj), 'A', self.source, False, True, [.34]*5)
    def test_replacement_not_stacked(self):
        path = [.345, .343, .34, .34, .335]
        result = compare(json.dumps(self.obj), 'A', self.source, True, True, path)
        self.assertEqual(result['reviewed_margin'], path)
        self.assertEqual(result['existing_margin'], [.35, .348, .345, .345, .34])
        self.assertLess(result['after_downside'], result['before_downside'])
