import csv
from database import connect_db

def export_applications_to_csv():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    SELECT s.name, i.company_name, i.role, a.status
    FROM applications a
    JOIN students s ON a.student_id = s.student_id
    JOIN internships i ON a.internship_id = i.internship_id
    """)

    rows = cursor.fetchall()
    conn.close()

    with open("applications_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Student Name", "Company", "Role", "Status"])
        writer.writerows(rows)

    print("✔Report exported as applications_report.csv")
