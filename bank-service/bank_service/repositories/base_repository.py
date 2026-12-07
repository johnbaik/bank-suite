from bank_service.database import get_connection


# Parent of all repositories: opens the connection, runs the SQL, commits, always closes.
class BaseRepository:

    # SELECT that returns many rows
    def _fetch_all(self, sql: str, *params) -> list:
        connection = get_connection()
        try:
            return connection.execute(sql, *params).fetchall()
        finally:
            connection.close()

    # SELECT by id, or INSERT ... OUTPUT: returns one row or None
    def _fetch_one(self, sql: str, *params):
        connection = get_connection()
        try:
            row = connection.execute(sql, *params).fetchone()
            connection.commit()
            return row
        finally:
            connection.close()

    # UPDATE / DELETE: returns how many rows changed
    def _execute(self, sql: str, *params) -> int:
        connection = get_connection()
        try:
            changed_rows = connection.execute(sql, *params).rowcount
            connection.commit()
            return changed_rows
        finally:
            connection.close()
