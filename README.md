# Library Management System

Library Desk is a web app for a small library. Staff can manage books and members. They can check out copies, return them and see which loans are overdue.

## How it works

The browser shows HTML pages made with Jinja2. The pages use Bootstrap and a small amount of CSS and JavaScript. Flask handles forms and sends SQL through mysql-connector-python. MySQL stores the data in seven tables. The app uses MySQL 8.0.16 or newer.

The dashboard shows library totals. The catalog supports search and sorting. Each book can have more than one author. The inventory page shows available copies. Book and member pages show borrowing history.

| File or folder | Purpose |
| --- | --- |
| `app.py` | Flask entry point |
| `config.py` and `.env.example` | Local database and Flask settings |
| `application/` | Flask routes and SQL |
| `templates/` and `static/` | Web pages and styles |
| `database/` | Table definitions, sample rows and SQL checks |
| `tests/` | Python tests |
| `documentation/` | Database design and test results |

## Local configuration

The project uses a local `.env` file for the MySQL login and Flask secret key. The default database name is `library_management`. Flask starts with `python app.py` and serves the app at `http://127.0.0.1:5000`.

The schema script creates the database and its tables. The seed script adds 15 fictional records to each table in an empty database. It uses the demo member email `demo.member01@example.com` to detect an earlier seed. The verification script reports the row counts and checks the database rules.

## Test results

MySQL Connector logged in to MySQL 8.0.46. The database had 15 rows in each table and zero nullable columns. The main pages loaded real data. All eight tests passed, including the three MySQL tests.

[Architecture](documentation/architecture.md) · [Database schema](documentation/database_schema.md) · [BCNF](documentation/normalization.md) · [Functional requirements](documentation/functional_requirements.md) · [Test results](documentation/testing.md)
