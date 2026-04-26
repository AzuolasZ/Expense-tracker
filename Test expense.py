import unittest
from main import ExpenseTracker


class TestExpenseTracker(unittest.TestCase):

    def setUp(self):
        # Sukuriam tracker ir isvalom (nes Singleton)
        self.tracker = ExpenseTracker()
        self.tracker.expenses.clear()

    # Testas: ar prideda islaida
    def test_add_expense(self):
        self.tracker.add_expense("Maistas", 10)
        self.assertEqual(len(self.tracker.expenses), 1)

    # Testas: ar teisingai skaiciuoja suma
    def test_total(self):
        self.tracker.add_expense("A", 10)
        self.tracker.add_expense("B", 5)
        self.assertEqual(self.tracker.get_total(), 15)

    # Testas: ar issaugo ir uzkrauna faila
    def test_save_and_load(self):
        self.tracker.add_expense("Test", 20)
        self.tracker.save_to_file("test.csv")

        new_tracker = ExpenseTracker()
        new_tracker.load_from_file("test.csv")

        self.assertEqual(len(new_tracker.expenses), 1)
        self.assertEqual(new_tracker.expenses[0].name, "Test")
        self.assertEqual(new_tracker.expenses[0].amount, 20)

    # Testas: tuscias sarasas
    def test_empty_total(self):
        self.assertEqual(self.tracker.get_total(), 0)


if __name__ == "__main__":
    unittest.main()