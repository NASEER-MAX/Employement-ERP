from odoo import api, fields, models


class EmployeeDepartment(models.Model):
    _name = "employee.department"
    _description = "Employee Department"
    _order = "name"

    name = fields.Char(string="Department Name", required=True, index=True)
    description = fields.Text(string="Description")
    employee_ids = fields.One2many(
        "employee.employee", "department_id", string="Employees"
    )
    employee_count = fields.Integer(
        string="Employee Count", compute="_compute_employee_count", store=True
    )

    @api.depends("employee_ids")
    def _compute_employee_count(self):
        for department in self:
            department.employee_count = len(department.employee_ids)
