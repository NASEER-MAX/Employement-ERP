from odoo import api, fields, models
from odoo.exceptions import ValidationError


class EmployeeEmployee(models.Model):
    _name = "employee.employee"
    _description = "Employee"
    _order = "name"

    name = fields.Char(string="Employee Name", required=True, index=True)
    email = fields.Char(string="Work Email", required=True, index=True)
    phone = fields.Char(string="Phone")
    salary = fields.Float(string="Monthly Salary", required=True, default=0.0)
    annual_salary = fields.Float(
        string="Annual Salary", compute="_compute_annual_salary",
        store=True
    )
    joining_date = fields.Date(string="Joining Date")
    active = fields.Boolean(default=True)
    department_id = fields.Many2one(
        "employee.department", string="Department",
        required=True, ondelete="restrict", index=True
    )

    _sql_constraints = [
        ("employee_email_unique", "UNIQUE(email)", "Work email must be unique.")
    ]

    @api.depends("salary")
    def _compute_annual_salary(self):
        for employee in self:
            employee.annual_salary = employee.salary * 12

    @api.constrains("salary")
    def _check_salary(self):
        for employee in self:
            if employee.salary < 0:
                raise ValidationError("Monthly salary cannot be negative.")
