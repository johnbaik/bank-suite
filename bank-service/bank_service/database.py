import os

import pyodbc


# Opens a new SQL Server connection using the DB_* environment variables
def get_connection() -> pyodbc.Connection:
    connection_string = (
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={os.environ['DB_HOST']},{os.environ.get('DB_PORT', '1433')};"
        f"DATABASE={os.environ['DB_NAME']};"
        f"UID={os.environ['DB_APP_USER']};"
        f"PWD={os.environ['DB_APP_PASSWORD']};"
        "TrustServerCertificate=yes;"  # self-signed certificate in Docker
    )
    return pyodbc.connect(connection_string)
