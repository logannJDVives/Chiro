import sqlite3
from pathlib import Path


class Database:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self._init_db()

    def get_connection(self) -> sqlite3.Connection:
        """Opens connection with sqlite"""
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def _init_db(self) -> None:
        """creates the tables if they don't exist."""
        with self.get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS leden (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    naam TEXT NOT NULL,
                    groep TEXT NOT NULL,
                    geboortedatum TEXT,
                    telefoon_ouder TEXT
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS aanwezigheden (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    lid_id INTEGER NOT NULL,
                    datum TEXT NOT NULL,
                    activiteit TEXT NOT NULL,
                    aanwezig INTEGER NOT NULL,
                    FOREIGN KEY (lid_id) REFERENCES leden(id)
                )
            """)