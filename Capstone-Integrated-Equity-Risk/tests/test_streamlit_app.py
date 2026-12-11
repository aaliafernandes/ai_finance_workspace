"""Exercise actual UI review gates; no locked experiment or user approval is inferred."""
import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]


class AppInteractionTests(unittest.TestCase):
    def test_review_gate_and_scenario_output(self):
        app = AppTest.from_file(str(ROOT / 'app/streamlit_app.py'), default_timeout=30).run()
        self.assertFalse(app.exception)
        raw = (ROOT / 'data/raw/ai-purdue-gemma-response.txt').read_text(encoding='utf-8')
        app.text_area[0].set_value(raw)
        next(b for b in app.button if b.label == 'Validate review and compare scenarios').click().run()
        self.assertTrue(app.error)
        self.assertTrue(all(item.value.count('STOP:') <= 1 for item in app.error))
        app.checkbox[0].check()
        app.checkbox[1].check()
        next(b for b in app.button if b.label == 'Validate review and compare scenarios').click().run()
        self.assertFalse(app.exception)
        self.assertEqual(app.metric[-2].value, 'USD 90.33')
        self.assertEqual(app.metric[-1].value, 'USD 89.27')
        self.assertTrue(app.metric[-1].delta.startswith('-1.06'))
        self.assertTrue(any('Valuation eligibility: FAIL' in x.value for x in app.error))
        self.assertTrue(any('Scenario risk compliance: FAIL' in x.value for x in app.error))
        self.assertTrue(any('Evidence readiness: UNVERIFIED' in x.value for x in app.warning))
        next(x for x in app.number_input if x.label == 'FY2026 product gross margin (%)').set_value(30.0).run()
        self.assertEqual(len(app.metric), 11)  # changing inputs invalidates old comparison
        next(b for b in app.button if b.label == 'Reset to approved case').click().run()
        self.assertEqual(next(x for x in app.number_input if x.label == 'FY2026 product gross margin (%)').value, 34.5)
        self.assertEqual(app.text_area[0].value, '')
        self.assertFalse(app.checkbox[0].value)
        self.assertFalse(app.checkbox[1].value)
        self.assertEqual(len(app.metric), 11)
        app.text_area[0].set_value('{invalid')
        app.checkbox[0].check()
        app.checkbox[1].check()
        next(b for b in app.button if b.label == 'Validate review and compare scenarios').click().run()
        self.assertTrue(any('STOP:' in x.value for x in app.error))
        self.assertEqual(len(app.metric), 11)  # no stale reviewed comparison

    def test_price_contradiction_and_reset(self):
        app = AppTest.from_file(str(ROOT / 'app/streamlit_app.py'), default_timeout=30).run()
        next(x for x in app.number_input if x.label == 'Portfolio reference price (USD/share)').set_value(268.0).run()
        self.assertTrue(any('reference prices disagree' in x.value for x in app.error))
        self.assertTrue(all(item.value.count('STOP:') <= 1 for item in app.error))
        self.assertEqual(len(app.metric), 0)
        next(b for b in app.button if b.label == 'Reset to approved case').click().run()
        self.assertFalse(app.exception)
        self.assertEqual(next(x for x in app.number_input if x.label == 'Portfolio reference price (USD/share)').value, 269.05)
        self.assertEqual(app.text_area[0].value, '')
        self.assertFalse(app.checkbox[0].value)
        self.assertFalse(app.checkbox[1].value)

    def test_rendering_and_evidence_load_do_not_approve(self):
        app = AppTest.from_file(str(ROOT / 'app/streamlit_app.py'), default_timeout=30).run()
        self.assertFalse(app.exception)
        text = '\n'.join(x.value for x in app.markdown)
        self.assertNotIn('DeltaGenerator', text)
        self.assertNotIn('$', text)
        self.assertIn('USD 10 million', text)
        self.assertIn('USD 200,000', text)
        self.assertIn('USD 50,000', text)
        self.assertIn('Additional-purchase eligibility: **BLOCKED**', text)
        self.assertIn('Committee assessment: **CONDITIONAL**', text)
        self.assertIn('Reference price', [x.label for x in app.metric])
        self.assertEqual(list(app.dataframe[0].value.columns), ['Scenario', 'Value / share', 'Enterprise value', 'WACC', 'Terminal growth', 'Terminal ROIC', 'Operating reserve'])
        for label in ('Load saved Gemma response', 'Load validated Claude JSON'):
            next(b for b in app.button if b.label == label).click().run()
            self.assertTrue(app.text_area[0].value.startswith('{'))
            self.assertFalse(app.checkbox[0].value)
            self.assertFalse(app.checkbox[1].value)
            next(b for b in app.button if b.label == 'Validate review and compare scenarios').click().run()
            self.assertTrue(any('STOP:' in x.value for x in app.error))


if __name__ == '__main__':
    unittest.main()
