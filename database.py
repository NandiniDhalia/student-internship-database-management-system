import sqlite3

def connect_db():
    conn = sqlite3.connect("internship.db")
    return conn

def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        student_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE,
        course TEXT,
        year INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS internships (
        internship_id INTEGER PRIMARY KEY AUTOINCREMENT,
        company_name TEXT,
        role TEXT,
        stipend INTEGER,
        duration TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS applications (
        application_id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        internship_id INTEGER,
        status TEXT DEFAULT 'Applied',
        FOREIGN KEY(student_id) REFERENCES students(student_id),
        FOREIGN KEY(internship_id) REFERENCES internships(internship_id)
    )
    """)

    conn.commit()
    conn.close()
