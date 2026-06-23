from students import add_student, view_students
from skills import add_skill, assign_skill
from sessions import create_request

def menu():
    while True:
        print("""
        ===== SkillConnect =====
        1. Add Student
        2. View Students
        3. Add Skill
        4. Assign Skill to Student
        5. Create Request
        0. Exit
        """)

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            add_skill()
        elif choice == "4":
            assign_skill()
        elif choice == "5":
            create_request()
        elif choice == "0":
            break
        else:
            print("Invalid choice")

menu()
