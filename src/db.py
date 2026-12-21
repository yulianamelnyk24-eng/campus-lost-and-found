
import sqlite3


def get_connection(db_path="campus_lost_found.db"):
    db = sqlite3.connect(db_path)
    db.execute("PRAGMA foreign_keys = ON")
    db.row_factory = sqlite3.Row
    return db


def create_database(db_path="campus_lost_found.db"):
    db = get_connection(db_path)

    db.executescript("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        university_email TEXT NOT NULL UNIQUE
    );

    CREATE TABLE IF NOT EXISTS administrators (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        university_email TEXT NOT NULL UNIQUE
    );

    CREATE TABLE IF NOT EXISTS found_items (
        id INTEGER PRIMARY KEY,
        description TEXT NOT NULL,
        student_id INTEGER NOT NULL
    REFERENCES students(id)
       );

    CREATE TABLE IF NOT EXISTS claims (
        id INTEGER PRIMARY KEY,
        student_id INTEGER NOT NULL
            REFERENCES students(id),
        found_item_id INTEGER NOT NULL
            REFERENCES found_items(id),
        administrator_id INTEGER
            REFERENCES administrators(id),
        supporting_information TEXT NOT NULL,
        status TEXT NOT NULL
            CHECK (status IN (
                'Submitted',
                'Approved',
                'Rejected',
                'Withdrawn'
            ))
    );

    -- BR-2: each found item can have at most one approved claim
    CREATE UNIQUE INDEX IF NOT EXISTS one_approved_claim_per_item
    ON claims (found_item_id)
    WHERE status = 'Approved';
    """)

    # Demo data
    db.execute("""
        INSERT OR IGNORE INTO students (id, name, university_email)
        VALUES (1, 'Alex Morgan', 'alex@example.test')
    """)

    db.execute("""
        INSERT OR IGNORE INTO administrators (id, name, university_email)
        VALUES (1, 'Taylor Reed', 'taylor@example.test')
    """)

    db.execute("""
        INSERT OR IGNORE INTO found_items
    (id, description, student_id)
        VALUES (1, 'Black backpack found in the library', 1)
    """)

    db.commit()
    db.close()


if __name__ == "__main__":
    create_database()
    print("Database created successfully.")