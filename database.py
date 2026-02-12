import sqlite3


class Database:
    """
    Manages SQLite database connections using the context manager pattern.
    """

    def __init__(self, db_name="books.db"):
        self.db_name = db_name
        self.connection = None

    def __enter__(self):
        """
        Opens connection when entering the 'with' block.
        """
        pass

    def __exit__(self, exc_type, exc_val, exc_tb):
        """
        Closes connection automatically when exiting 'with' block.
        """
        pass