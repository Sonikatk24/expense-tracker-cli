import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from expense_tracker import connect, add_expense, summary_by_category, list_expenses


class TrackerTests(unittest.TestCase):
    def setUp(self):
        self.conn = connect(":memory:")

    def test_add_and_list(self):
        add_expense(self.conn, 120.5, "food", "lunch", "2026-11-03")
        self.assertEqual(len(list_expenses(self.conn)), 1)

    def test_rejects_non_positive_amount(self):
        with self.assertRaises(ValueError):
            add_expense(self.conn, 0, "food")

    def test_rejects_unknown_category(self):
        with self.assertRaises(ValueError):
            add_expense(self.conn, 10, "holiday")

    def test_summary_totals(self):
        add_expense(self.conn, 100, "food", spent_on="2026-11-01")
        add_expense(self.conn, 50, "food", spent_on="2026-11-02")
        add_expense(self.conn, 300, "travel", spent_on="2026-10-02")
        self.assertEqual(summary_by_category(self.conn, "2026-11"), [("food", 150.0, 2)])


if __name__ == "__main__":
    unittest.main()
