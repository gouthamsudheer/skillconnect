from db import get_connection, get_cursor

def add_student():
    conn = get_connection()
    cur = get_cursor(conn)

    name = input("Name: ")
    dept = input("Department: ")
    year = int(input("Year (1-4): "))
    email = input("Email: ")

    cur.execute("""
        INSERT INTO students(name, department, year, email)
        VALUES (%s, %s, %s, %s)
    """, (name, dept, year, email))

    conn.commit()
    print("Student added successfully!")

    cur.close()
    conn.close()

def view_students():
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute("""
        SELECT 
            s.student_id,
            s.name,
            s.department,
            sk.skill_id,
            sk.skill_name,
            ss.proficiency
        FROM students s
        LEFT JOIN studentskills ss ON s.student_id = ss.student_id
        LEFT JOIN skills sk ON ss.skill_id = sk.skill_id
        ORDER BY s.student_id;
    """)

    rows = cur.fetchall()

    print("\n--- STUDENTS WITH SKILLS ---")
    for row in rows:
        print(f"""
Student ID : {row[0]}
Name       : {row[1]}
Department : {row[2]}
Skill ID   : {row[3]}
Skill      : {row[4]}
Level      : {row[5]}
----------------------------""")

    cur.close()
    conn.close()
