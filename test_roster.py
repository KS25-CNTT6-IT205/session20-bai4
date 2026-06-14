import unittest
from main import calculate_actual_pay

class TestRosterManagement(unittest.TestCase):

    def test_calculate_actual_pay_active(self):
        player = {
            "player_id": "P01",
            "name": "Faker",
            "role": "Mid Lane",
            "salary": 5000.0,
            "status": "Active"
        }
        expected_pay = 5000.0
        self.assertEqual(calculate_actual_pay(player), expected_pay)

    def test_calculate_actual_pay_benched(self):
        player = {
            "player_id": "P03",
            "name": "Ruler",
            "role": "ADC",
            "salary": 6000.0,
            "status": "Benched"
        }
        expected_pay = 3000.0
        self.assertEqual(calculate_actual_pay(player), expected_pay)
        
    def test_calculate_actual_pay_missing_salary(self):
        player_missing_data = {
            "player_id": "P04",
            "name": "Zeus",
            "status": "Active"
        }
        with self.assertRaises(KeyError):
            calculate_actual_pay(player_missing_data)

unittest.main()