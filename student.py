from database import connect_db

def add_student():
    name = input("Enter name: ")
    email = input("Enter email: ")
    course = input("Enter course: ")
    year = int(input("Enter year: "))

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO students (name, email, course, year) VALUES (?, ?, ?, ?)",
            (name, email, course, year)
        )
        conn.commit()
        print("✔Student added successfully!")
    except:
        print("❌Email already exists!")
    
    conn.close()

def view_students():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    print("\n--- Student List ---")
    for s in students:
        print(s)

    conn.close()
