# School Student Management API

A REST API for managing student records with FastAPI, SQLAlchemy, and MySQL or SQLite. Use Python 3.10 or newer.

## Docker deployment

Install Docker Desktop and start it. From this project directory, create your local environment file and replace both example passwords with strong values:

```powershell
Copy-Item .env.example .env
```

Build the API image and start the API and MySQL database in the background:

```powershell
docker compose up -d --build
```

The API is available at <http://127.0.0.1:8001>; interactive docs are at <http://127.0.0.1:8001/docs>. Check container status and logs with:

```powershell
docker compose ps
docker compose logs -f api
```

The database is stored in the named `mysql_data` volume and persists when containers are recreated. Stop the containers with `docker compose down`. Avoid `docker compose down -v` if you want to keep the database volume.

The Compose file waits for MySQL's health check before starting the API. The API connects to the database service using its Compose hostname, `db`.

## Local Python setup

From this project directory, create and activate a virtual environment, then install dependencies:

```powershell
py -m venv linux
.\linux\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

By default, the app uses SQLite and creates `school_student_management.db` in this project directory. No database server or environment variables are needed for local development.

To use MySQL outside Docker, set its connection settings before launching. Setting any `MYSQL_*` variable opts into MySQL:

```powershell
$env:MYSQL_HOST = "localhost"
$env:MYSQL_PORT = "3306"
$env:MYSQL_USER = "root"
$env:MYSQL_PASSWORD = "your-mysql-password"
$env:MYSQL_DATABASE = "school_student_management"
```

Create the MySQL database first if needed:

```sql
CREATE DATABASE school_student_management
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;
```

Alternatively, set `DATABASE_URL` to a SQLAlchemy connection URL. It takes precedence over the `MYSQL_*` settings.

## Run the API locally

Run these commands from the project directory (the one containing the `app` folder):

```powershell
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8001
```

When the terminal reports that the server is running, open <http://127.0.0.1:8001/docs>. Keep the terminal open while using the API; stop the server with Ctrl+C.

Tables are created automatically at startup. If startup fails, check the terminal traceback; browser `ERR_CONNECTION_REFUSED` means the API process is not listening at the requested address and port.

## Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/students/` | Add a student |
| GET | `/students/` | List students (`skip`, `limit`) |
| GET | `/students/search/?query=...` | Search by student name or numeric student ID |
| GET | `/students/{student_id}` | Get one student |
| PUT | `/students/{student_id}` | Replace all editable fields |
| DELETE | `/students/{student_id}` | Delete a student |

Example request body:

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

`email` and `address` are optional. PUT requests require all editable fields.
