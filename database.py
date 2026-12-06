
import sqlite3

def connect_db():
    return sqlite3.connect("pc_care.db")

def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS computers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            computer_name TEXT NOT NULL,
            brand TEXT NOT NULL,
            model TEXT,
            processor TEXT,
            ram TEXT,
            storage TEXT,
            status TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS maintenance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            computer_id INTEGER NOT NULL,
            maintenance_date TEXT,
            maintenance_type TEXT,
            technician TEXT,
            description TEXT,
            cost REAL DEFAULT 0,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    print("PC Care Database created successfully!")
