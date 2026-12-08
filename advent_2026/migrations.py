from sqlite_utils import Migrations, Database

migrations = Migrations("aoc")

@migrations()
def create_attempt_table(db: Database):
    db.execute("""
        CREATE TABLE attempt(
            id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
            aoc_user_id TEXT NOT NULL,
            year INTEGER NOT NULL,
            day INTEGER NOT NULL,
            part TEXT NOT NULL,
            completed_at TEXT,
            runtime_ms NUMERIC,
            answer TEXT,
            check_failed INTEGER,
            is_correct INTEGER
        );
    """)

@migrations()
def attempt_add_begin_at(db: Database):
    db.execute("""
        ALTER TABLE attempt ADD begin_at TEXT;
    """)