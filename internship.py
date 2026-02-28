from database import connect_db

def add_internship():
    company = input("Enter company name: ")
    role = input("Enter role: ")
    stipend = int(input("Enter stipend: "))
    duration = input("Enter duration: ")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO internships (company_name, role, stipend, duration) VALUES (?, ?, ?, ?)",
        (company, role, stipend, duration)
    )

    conn.commit()
    conn.close()
    print("✔Internship added successfully!")

def view_internships():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM internships")
    internships = cursor.fetchall()

    print("\n--- Internship List ---")
    for i in internships:
        print(i)

    conn.close()
