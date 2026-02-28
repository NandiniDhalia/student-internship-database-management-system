from database import create_tables
from student import add_student, view_students
from internship import add_internship, view_internships
from application import apply_for_internship, view_applications
from report import export_applications_to_csv

def menu():
    while True:
        print("\n===== Internship Database Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Add Internship")
        print("4. View Internships")
        print("5. Apply for Internship")
        print("6. View Applications")
        print("7. Export Application to CSV")
        print("8. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            add_internship()
        elif choice == '4':
            view_internships()
        elif choice == '5':
            apply_for_internship()
        elif choice == '6':
            view_applications()
        elif choice == '7':
            export_applications_to_csv()
        elif choice == '8':
            print("Exiting...")
            break
        else:
            print("❌Invalid choice!")

if __name__ == "__main__":
    create_tables()
    menu()
