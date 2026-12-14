from odoo.exceptions import ValidationError
from odoo.tests import TransactionCase


class TestEmployeeDepartment(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.department = cls.env["employee.department"].create({
            "name": "Test Engineering",
        })

    def test_annual_salary_is_computed(self):
        employee = self.env["employee.employee"].create({
            "name": "Test Employee",
            "email": "test.employee@example.com",
            "salary": 5000,
            "department_id": self.department.id,
        })
        self.assertEqual(employee.annual_salary, 60000)
        employee.salary = 7000
        self.assertEqual(employee.annual_salary, 84000)

    def test_negative_salary_is_rejected(self):
        with self.assertRaises(ValidationError):
            self.env["employee.employee"].create({
                "name": "Invalid Employee",
                "email": "invalid.employee@example.com",
                "salary": -1,
                "department_id": self.department.id,
            })
