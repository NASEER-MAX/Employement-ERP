{
    "name": "Employee & Department ERP",
    "version": "19.0.1.0.0",
    "summary": "Manage employees and departments",
    "description": "Training addon for Odoo models, ORM, views and security.",
    "category": "Human Resources",
    "author": "Naseer",
    "license": "LGPL-3",
    "depends": ["base", "web"],
    "data": [
        "security/employee_department_security.xml",
        "security/ir.model.access.csv",
        "views/department_views.xml",
        "views/employee_views.xml",
        "views/menus.xml"
    ],
    "demo": ["demo/employee_department_demo.xml"],
    "assets": {
        "web.assets_backend": [
            "employee_department_erp/static/src/js/employee_erp_dashboard.js",
            "employee_department_erp/static/src/xml/employee_erp_dashboard.xml",
            "employee_department_erp/static/src/scss/employee_erp_dashboard.scss",
        ],
    },
    "application": True,
    "installable": True
}
