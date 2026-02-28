from database import connect_db

def apply_for_internship():
    student_id = int(input("Enter student ID: "))
    internship_id = int(input("Enter internship ID: "))

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO applications (student_id, internship_id) VALUES (?, ?)",
        (student_id, internship_id)
    )

    conn.commit()
    conn.close()
    print("✔Application submitted!")

def view_applications():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT a.application_id, s.name, i.company_name, i.role, a.status
    FROM applications a
    JOIN students s ON a.student_id = s.student_id
    JOIN internships i ON a.internship_id = i.internship_id
    """)

    applications = cursor.fetchall()

    print("\n--- Applications ---")
    for app in applications:
        print(app)

    conn.close()
