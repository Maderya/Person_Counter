from flask import Flask, render_template, Response, g
import sqlite3
import time

# database
DATABASE = 'D:/project/Synapsis_Challenges/app/flaskr/database/database.db'

# connect or/ and create DB
def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(
            DATABASE,
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        # Allows accessing columns by name instead of index
        g.db.row_factory = sqlite3.Row
    return g.db

# close db


def close_db(e=None):
    db = g.pop("db", None)

    if db is not None:
        db.Close()


def init_db():
    """Create the table in the database file."""
    db = get_db()

    # Use a 'try/except' block to handle errors in case the file is locked or corrupt
    try:
        # Cursor executes SQL commands
        with db:  # 'with db' acts as a transaction block, ensuring changes are committed
            db.execute("""
                CREATE TABLE IF NOT EXISTS ObjectCounts (
                    id INTEGER PRIMARY KEY CHECK (id = 1), -- Forces only one row for the latest count
                    count_inside INTEGER NOT NULL,
                    count_outside INTEGER NOT NULL
                );
            """)
            print(f"Database table 'ObjectCounts' initialized or already exists.")

            # Ensure the single row exists (UPSERT pattern for the first run)
            db.execute("""
                INSERT OR IGNORE INTO ObjectCounts (id, count, timestamp) VALUES (1, 0, datetime('now'));
            """)

    except sqlite3.Error as e:
        print(f"An error occurred during DB initialization: {e}")
