# Todo application (Django + PostgreSQL)

## Activity 1 – Environment
```bash
python3 -m venv venv && source venv/bin/activate     # Windows: venv\Scripts\activate
pip install -r requirements.txt
```
Create the database and user (psql or pgAdmin as a PostgreSQL administrator).
Choose a strong local password in place of `your-local-password`:
```sql
CREATE USER todo_user WITH PASSWORD 'your-local-password';
CREATE DATABASE todo_db OWNER todo_user;
ALTER USER todo_user CREATEDB;   -- lets `manage.py test` create a test database
```
Set the password in the environment before running Django; it is deliberately
not stored in the repository. In PowerShell, use the same password chosen above:
```powershell
$env:POSTGRES_PASSWORD = "your-local-password"
```
Settings read `POSTGRES_DB/USER/PASSWORD/HOST/PORT` from environment variables;
the database name, user, host, and port default to `todo_db`, `todo_user`,
`localhost`, and `5432`.

## Run
```bash
python manage.py migrate
python manage.py runserver        # http://127.0.0.1:8000/tasks/
python manage.py test             # automated CRUD checks
```
Optional: `python manage.py createsuperuser` to inspect data at /admin/.

## Verify persistence (Activities 2, 5, 6)
```bash
psql -U todo_user -h localhost todo_db -c "SELECT * FROM tasks_todo ORDER BY id;"
```
Or `python manage.py shell` → `from tasks.models import Todo; Todo.objects.values()`.

## Routes
`/tasks/` · `/tasks/<int:pk>/` · `/tasks/new/` · `/tasks/<int:pk>/edit/` · `/tasks/<int:pk>/delete/`
