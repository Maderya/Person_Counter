from flask import g
import sqlite3


# database
# adjust these two path
DATABASE = 'D:/project/Synapsis_Challenges/app/flaskr/database/database.db'
SCHEMA = 'D:/project/Synapsis_Challenges/app/flaskr/schema/schema.sql'


def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(
            DATABASE,
            detect_types=sqlite3.PARSE_DECLTYPES
        )
        g.db.row_factory = sqlite3.Row
    return g.db

# close db


def close_db(e=None):
    db = g.pop("db", None)

    if db is not None:
        db.close()


# init db
def init_db():
    db = get_db()
    try:
        with open(SCHEMA, 'r') as f:
            db.executescript(f.read())
        print("Database schema loaded successfully from schema.sql.")

    except FileNotFoundError:
        print(f"CRITICAL ERROR: Could not find schema file at {SCHEMA}")
    except sqlite3.Error as e:
        print(f"An error occurred during DB initialization: {e}")


def init_app(app):
    app.teardown_appcontext(close_db)
    with app.app_context():
        init_db()
