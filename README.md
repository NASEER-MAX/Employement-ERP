# Employee & Department ERP — Odoo 19

Training addon demonstrating Odoo models, ORM, relationships, computed fields, constraints, security, XML views and tests.

## Run on Windows
1. Install Docker Desktop and start it.
2. Extract this ZIP.
3. Open Command Prompt in the extracted folder.
4. Run `docker compose up -d`.
5. Open http://localhost:8069.
6. Create a database (master password: `admin`; database name: `employee_erp`).
7. In Apps, update the Apps List and install **Employee & Department ERP**.

The addon is mounted from `./addons`. Demo data is loaded when you select the demo-data option while creating the database.

## Useful commands
- `docker compose ps`
- `docker compose logs -f odoo`
- `docker compose restart odoo`
- `docker compose down`
- `docker compose down -v` (deletes database volume; destructive)

## Included
- Employee and Department models
- Many2one / One2many relationship
- List, form and search views
- Stored annual-salary computed field
- Negative-salary validation
- Unique email SQL constraint
- User and manager groups with ACLs
- Demo records and automated tests

This is a learning project, not a production HR/payroll system.
