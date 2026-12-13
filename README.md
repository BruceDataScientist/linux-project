# School Student Management API

A REST API for managing student records with FastAPI, SQLAlchemy, and MySQL.
Use Python 3.10 or newer.

## Project structure

```text
school_student_management/
├── app/
│   ├── __init__.py
│   ├── main.py       # HTTP endpoints
│   ├── database.py   # MySQL engine and database sessions
│   ├── models.py     # SQLAlchemy table model
│   ├── schemas.py    # Request and response validation
│   └── crud.py       # One function per database operation
├── requirements.txt
└── README.md
```

## Setup

1. Create a MySQL database:

   ```sql
   CREATE DATABASE school_student_management
     CHARACTER SET utf8mb4
     COLLATE utf8mb4_unicode_ci;
   ```

2. From the project directory, create and activate a virtual environment, then install dependencies:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

3. Configure the MySQL connection in PowerShell. Use your own MySQL username and password:

   ```powershell
   $env:MYSQL_HOST = "localhost"
   $env:MYSQL_PORT = "3306"
   $env:MYSQL_USER = "root"
   $env:MYSQL_PASSWORD = "your-mysql-password"
   $env:MYSQL_DATABASE = "school_student_management"
   ```

   The environment variables must be set again in each new terminal, or configured persistently in your environment.

4. Start the API:

   ```powershell
   uvicorn app.main:app --reload
   ```

   The tables are created automatically when the application starts. The API is at `http://127.0.0.1:8000`; interactive documentation is at `http://127.0.0.1:8000/docs`.

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/students/` | Add a student |
| GET | `/students/` | Get students (supports `skip` and `limit`) |
| GET | `/students/search/?query=...` | Search by student name or numeric student ID |
| GET | `/students/{student_id}` | Get one student |
| PUT | `/students/{student_id}` | Replace all editable fields for a student |
| DELETE | `/students/{student_id}` | Delete a student |

### Example request body

```json
{
  "student_name": "Avery Smith",
  "date_of_birth": "2012-04-15",
  "gender": "Female",
  "class_name": "7",
  "section": "A",
  "parent_name": "Jordan Smith",
  "contact_number": "+1 555 123 4567",
  "email": "jordan@example.com",
  "address": "123 Main Street"
}
```

`email` and `address` are optional. The API validates email addresses, phone number formatting, required text, and future dates of birth. PUT requests require all editable fields; send a complete request body.

## Cumulative Git branches

Each operation is introduced on its own branch. Every branch starts from the previous branch, so the latest branch contains all earlier operations:

1. `feature/student-foundation` — project setup, database, model, and schemas
2. `feature/student-create` — add a student
3. `feature/student-list` — list students
4. `feature/student-get` — get a student by ID
5. `feature/student-update` — update a student
6. `feature/student-delete` — delete a student
7. `feature/student-search` — search by name or student ID

Push a branch when you want it on GitHub:

```powershell
git push -u origin feature/student-create
```

Replace the branch name with the one you want to push. The search branch is the complete API and includes all prior operations.
