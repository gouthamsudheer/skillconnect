from db import get_connection, get_cursor

def add_skill():
    conn = get_connection()
    cur = get_cursor(conn)

    name = input("Skill name: ")
    desc = input("Description: ")

    cur.execute("""
        INSERT INTO skills(skill_name, description)
        VALUES (%s, %s)
    """, (name, desc))

    conn.commit()
    print("Skill added!")

    cur.close()
    conn.close()

def assign_skill():
    conn = get_connection()
    cur = get_cursor(conn)

    student_id = int(input("Student ID: "))
    skill_id = int(input("Skill ID: "))
    proficiency = input("Proficiency (Beginner/Intermediate/Expert): ")

    cur.execute("""
        INSERT INTO studentskills(student_id, skill_id, proficiency)
        VALUES (%s, %s, %s)
    """, (student_id, skill_id, proficiency))

    conn.commit()
    print("Skill assigned!")

    cur.close()
    conn.close()
