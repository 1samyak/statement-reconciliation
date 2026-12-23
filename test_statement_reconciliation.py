import unittest
from statement_reconciliation import audit

class AuditTests(unittest.TestCase):
    def test_clean(self):
        result = audit({'statements': [{'type': 'balance_sheet', 'assets': 100, 'liabilities': 60, 'equity': 40}, {'type': 'cash_flow', 'opening': 100, 'operating': 30, 'investing': -10, 'financing': -5, 'other': 1, 'closing': 116}]})
        self.assertEqual(result["issues"], [])
    def test_balance_gap(self):
        result = audit({'statements': [{'type': 'balance_sheet', 'assets': 99, 'liabilities': 60, 'equity': 40}]})
        self.assertEqual(result["issues"][0]["difference"], '-1')
    def test_cash_gap(self):
        result = audit({'statements': [{'type': 'cash_flow', 'opening': 100, 'operating': 30, 'investing': -10, 'financing': -5, 'other': 1, 'closing': 115}]})
        self.assertEqual(result["issues"][0]["difference"], '-1')
    def test_tolerance(self):
        result = audit({'statements': [{'type': 'balance_sheet', 'assets': '100.01', 'liabilities': 60, 'equity': 40}], 'tolerance': '0.01'})
        self.assertEqual(result["issues"], [])
    def test_decimal(self):
        result = audit({'statements': [{'type': 'balance_sheet', 'assets': '0.3', 'liabilities': '0.1', 'equity': '0.2'}]})
        self.assertEqual(result["issues"], [])
    def test_negative_equity(self):
        result = audit({'statements': [{'type': 'balance_sheet', 'assets': 10, 'liabilities': 20, 'equity': -10}]})
        self.assertEqual(result["issues"], [])
    def test_missing(self):
        with self.assertRaises((ValueError, KeyError, TypeError)):
            audit({'statements': [{'type': 'cash_flow', 'opening': 0, 'closing': 0}]})
    def test_bad_tolerance(self):
        with self.assertRaises((ValueError, KeyError, TypeError)):
            audit({'statements': [], 'tolerance': -1})

if __name__ == "__main__":
    unittest.main()
