import sqlite3
import os

DB_PATH = os.path.join("data", "jobs.db")


class Database:
    def __init__(self):
        os.makedirs("data", exist_ok=True)

        self.connection = sqlite3.connect(DB_PATH)
        self.cursor = self.connection.cursor()

        self.create_tables()

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (

            id TEXT PRIMARY KEY,

            command TEXT NOT NULL,

            state TEXT NOT NULL,

            attempts INTEGER DEFAULT 0,

            max_retries INTEGER DEFAULT 3,

            created_at TEXT,

            updated_at TEXT,

            run_at REAL DEFAULT 0

        )
        """)

        self.connection.commit()

    def close(self):
        self.connection.close()