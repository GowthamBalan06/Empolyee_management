import unittest
from app import Employee


class TestEmployee(unittest.TestCase):

    def setUp(self):
        self.employee = Employee(101, "Arun", 25000)

    def test_employee_id(self):
        self.assertEqual(
            self.employee.get_details()["id"], 101
        )

    def test_employee_name(self):
        self.assertEqual(
            self.employee.get_details()["name"], "Arun"
        )

    def test_annual_salary(self):
        self.assertEqual(
            self.employee.calculate_annual_salary(), 300000
        )


if __name__ == "__main__":
    unittest.main()
