# Django To-do List

A small Django app with task creation, completion toggling, deletion, and a SQLite database.

## Run locally

1. Create and activate a virtual environment:

   **Windows (PowerShell)**
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create the database tables:
   ```bash
   python manage.py makemigrations tasks
   python manage.py migrate
   ```

4. Start the development server:
   ```bash
   python manage.py runserver
   ```

5. Open http://127.0.0.1:8000/ in your browser.

## Features
- Add a task
- Mark a task complete or active
- Delete a task
- View total, remaining, and completed task counts
- SQLite persistence

For deployment, set `DEBUG = False`, configure `ALLOWED_HOSTS`, use a secure `SECRET_KEY`, and configure static-file serving.
