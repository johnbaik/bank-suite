# Bank Service

A Flask application to manage banks, stored in Microsoft SQL Server. It has:

- a **REST API** (`/api/v1/banks`) with create, read, update and delete,
- **web pages** (`/banks`) to list the banks, see one bank and add a new one with a form,
- a **Python client** (`client/api_client.py`) that calls the API with `requests`.

## Technologies

| | |
|---|---|
| Language | Python 3.12 |
| Web framework | Flask 3 (Jinja templates for the pages) |
| Database | Microsoft SQL Server 2022, accessed with `pyodbc` and plain SQL |
| Tests | pytest |
| Containers | Docker, Docker Compose |

## Run with Docker

Requires Docker with Docker Compose.

From the `bank-service` folder (`cd bank-service` from the repository root):

```bash
cp .env.example .env          # then replace the Change_me passwords, e.g. with the example values next to them
docker compose up -d --build
```

This starts two containers:

- `mssql`: SQL Server, with the database, the app user, the `banks` table and 4 sample banks already created,
- `app`: the Flask application, started once the database is ready.

Open http://localhost:5000. Stop with `docker compose down`, or `docker compose down -v` to also delete the data.

## Run locally

Requires Python 3.12 and the Microsoft ODBC Driver 18 for SQL Server, which `pyodbc` uses to connect.

Install the driver on Ubuntu 24.04 (from any folder):

```bash
curl -sSL -O https://packages.microsoft.com/config/ubuntu/24.04/packages-microsoft-prod.deb
sudo dpkg -i packages-microsoft-prod.deb && rm packages-microsoft-prod.deb
sudo apt-get update && sudo ACCEPT_EULA=Y apt-get install -y msodbcsql18
```

Then, from the `bank-service` folder, start only the database in Docker and the app in a virtual environment.

1. Create `.env` and start the database:

   ```bash
   cp .env.example .env          # then replace the Change_me passwords, e.g. with the example values next to them
   docker compose up -d mssql
   ```

2. Create the virtual environment (once):

   ```bash
   python3 -m venv .venv
   ```

3. Activate it. The prompt then starts with `(.venv)`, and `python`, `pip`, `flask` and `pytest` come from the
   virtual environment. Do this in every new terminal:

   ```bash
   source .venv/bin/activate     # Windows PowerShell: .venv\Scripts\Activate.ps1   Windows cmd: .venv\Scripts\activate.bat
   ```

4. Install the dependencies (once, with the virtual environment active):

   ```bash
   pip install -r requirements-dev.txt
   ```

5. Run the app:

   ```bash
   flask --app bank_service.app run
   ```

   Open http://localhost:5000. The app reads its settings from `.env`. Stop it with `Ctrl+C`.

6. When you are done, deactivate the virtual environment (the `(.venv)` prefix disappears; same command on every
   system):

   ```bash
   deactivate
   ```

## Settings

Read from environment variables, or from `.env` when running locally.

| Setting | Default | Description |
|---|---|---|
| `DB_HOST` | required | SQL Server host (`localhost` locally, `mssql` inside Docker Compose) |
| `DB_PORT` | `1433` | SQL Server port |
| `DB_NAME` | required | Database name |
| `DB_APP_USER` | required | User the app connects with |
| `DB_APP_PASSWORD` | required | Its password |
| `LOG_LEVEL` | `INFO` | `DEBUG`, `INFO`, `WARNING` or `ERROR` |
| `MSSQL_SA_PASSWORD` | | Docker only: password of the SQL Server admin `sa` |

SQL Server rejects weak passwords: use at least 8 characters with upper case, lower case and a digit.

## REST API

| Method | URL | Body | Response |
|---|---|---|---|
| `GET` | `/api/v1/banks` | | `200` + list of banks |
| `GET` | `/api/v1/banks/{id}` | | `200` + bank, `404` |
| `POST` | `/api/v1/banks` | `{"name": "...", "location": "..."}` | `201` + `{"id": 5}` + `Location` header, `400` |
| `PUT` | `/api/v1/banks/{id}` | `{"name": "...", "location": "..."}` | `200` + updated bank, `400`, `404` |
| `DELETE` | `/api/v1/banks/{id}` | | `204`, `404` |

A bank: `{"id": 1, "location": "Athens", "name": "National Bank of Greece"}`.

Errors use the Problem Details format (RFC 7807):

```json
{"detail": "Bank 9 not found", "status": 404, "title": "Not Found", "type": "about:blank"}
```

## Web pages

| URL | Page |
|---|---|
| `/` | redirects to `/banks` |
| `/banks` | all banks; each name links to its details |
| `/banks/{id}` | details of one bank |
| `/banks/new` | form to add a bank; after saving, it goes to the new bank's page |

## API client

With the app running, from the `bank-service` folder with the virtual environment active:

```bash
python client/api_client.py
```

It lists the banks, then creates, reads, updates and deletes one, and prints each request with its status code.
Set `API_BASE_URL` to call another server (default `http://localhost:5000/api/v1`).

## Validation

`name` and `location` are required, must be text (strings), cannot be only spaces, and can have at most 100
characters. The API request body must be a JSON object, e.g. `{"name": "...", "location": "..."}`; a list or `null`
is rejected. An invalid request returns `400` with every problem found; an invalid form is shown again with the
errors and the values typed.

## Error handling

A global exception handler (`middleware/error_handler.py`) turns errors into Problem Details responses (RFC 7807):

- `NotFoundError` → `404`, e.g. `Bank 9 not found`
- `ValidationError` → `400`, with every problem found
- HTTP exceptions → keep their own status code (e.g. `409`, `429`, `503`, etc.)
- any other exception → `500` with a generic message; the error and stack trace go only to the log

Every error is logged with the method and URL.

## Tests

From the `bank-service` folder with the virtual environment active:

```bash
pytest
```

The tests are in `tests/unit` and do not need a database: the repository is replaced with a fake one.

| File | What it tests |
|---|---|
| `test_bank_controller.py` | every API route, through the Flask test client |
| `test_bank_page_controller.py` | every web page, through the Flask test client |
| `test_bank_service.py` | the service, including "not found" |
| `test_bank_repository.py` | how database rows become banks |
| `test_bank_validator.py` | required fields and the 100-character limit |
