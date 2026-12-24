import unittest
from study import compare, load, pairs, report, REGIONS, QUARTERS


class TestStudy(unittest.TestCase):
    def setUp(self):
        self.all = pairs(load())
        self.local = [r for r in self.all if r['region'] != 'AUSTRALIA']

    def test_coverage(self):
        self.assertEqual(len(self.local),128)
        self.assertEqual(len(self.all),144)
        self.assertEqual(self.all[-1]['quarter'],'2026Q2')

    def test_act_source_example(self):
        r = next(r for r in self.local if r['quarter']=='2026Q1' and r['region']=='ACT')
        self.assertEqual([r[k] for k in ('prior_first','current_first','prior_next','current_next')],
                         [1004300,1018000,1008300,995000])
        self.assertEqual(r['change_revision'],-27000)
        self.assertEqual(r['reversal'],1)

    def test_zero(self):
        self.assertEqual(compare('q','x',100,100,100,99)['reversal'],0)

    def test_prior_only(self):
        self.assertEqual(compare('q','x',100,101,102,101)['reversal'],1)

    def test_identity(self):
        for r in self.all:
            self.assertEqual(r['change_revision'],r['current_revision']-r['prior_revision'])

    def test_reversal_counts(self):
        self.assertEqual(sum(r['reversal'] for r in self.local),34)
        missed = sum(r['reversal'] and (r['current_next']-r['prior_first'])*(r['current_first']-r['prior_first'])>=0 for r in self.local)
        self.assertEqual(missed,12)
        self.assertIn('national direction: 9',report(self.all))

    def test_threshold(self):
        for group, expected in [(self.local[:96],(96,29,52,10)),(self.local[96:],(32,5,27,5))]:
            keep = [r for r in group if abs(r['first_pct'])>1]
            self.assertEqual((len(group),sum(r['reversal'] for r in group),len(keep),sum(r['reversal'] for r in keep)),expected)
