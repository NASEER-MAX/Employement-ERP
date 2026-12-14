/** @odoo-module **/

import { Component, onWillStart, useState } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class EmployeeErpDashboard extends Component {
    static template = "employee_department_erp.EmployeeErpDashboard";

    setup() {
        this.orm = useService("orm");
        this.action = useService("action");
        this.user = useService("user");
        this.state = useState({
            loading: true,
            error: null,
            totalEmployees: 0,
            totalDepartments: 0,
            employees: [],
            departments: [],
            isManager: false,
        });
        onWillStart(() => this.loadDashboard());
    }

    async loadDashboard() {
        this.state.loading = true;
        this.state.error = null;
        try {
            this.state.isManager = await this.user.hasGroup(
                "employee_department_erp.group_employee_manager"
            );
            const [totalEmployees, totalDepartments, employees, departments] = await Promise.all([
                this.orm.searchCount("employee.employee", [["active", "=", true]]),
                this.orm.searchCount("employee.department", []),
                this.orm.searchRead(
                    "employee.employee",
                    [["active", "=", true]],
                    ["name", "email", "department_id", "joining_date"],
                    { order: "joining_date desc, id desc", limit: 6 }
                ),
                this.orm.searchRead(
                    "employee.department",
                    [],
                    ["name", "employee_count"],
                    { order: "name asc", limit: 8 }
                ),
            ]);
            this.state.totalEmployees = totalEmployees;
            this.state.totalDepartments = totalDepartments;
            this.state.employees = employees;
            this.state.departments = departments;
        } catch (error) {
            console.error("Unable to load Employee ERP dashboard", error);
            this.state.error = error.message || "Dashboard data could not be loaded. Check your access and try again.";
        } finally {
            this.state.loading = false;
        }
    }

    openEmployees() {
        this.action.doAction("employee_department_erp.action_employee_employee");
    }

    openDepartments() {
        this.action.doAction("employee_department_erp.action_employee_department");
    }

    createEmployee() {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: "New Employee",
            res_model: "employee.employee",
            views: [[false, "form"]],
            target: "current",
        });
    }

    createDepartment() {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: "New Department",
            res_model: "employee.department",
            views: [[false, "form"]],
            target: "current",
        });
    }

    openEmployee(employee) {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: employee.name,
            res_model: "employee.employee",
            res_id: employee.id,
            views: [[false, "form"]],
            target: "current",
        });
    }

    openDepartment(department) {
        this.action.doAction({
            type: "ir.actions.act_window",
            name: department.name,
            res_model: "employee.department",
            res_id: department.id,
            views: [[false, "form"]],
            target: "current",
        });
    }
}

registry.category("actions").add("employee_department_erp.dashboard", EmployeeErpDashboard);
