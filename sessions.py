from db import get_connection, get_cursor

def create_request():
    conn = get_connection()
    cur = get_cursor(conn)

    learner_id = int(input("Learner ID: "))
    skill_id = int(input("Skill ID: "))

    cur.execute("""
        INSERT INTO requests(learner_id, skill_id, status)
        VALUES (%s, %s, 'Pending')
        RETURNING request_id
    """, (learner_id, skill_id))

    request_id = cur.fetchone()[0]

    # SMART MENTOR SELECTION
    cur.execute("""
        SELECT student_id FROM studentskills
        WHERE skill_id = %s
        ORDER BY 
        CASE proficiency
            WHEN 'Expert' THEN 3
            WHEN 'Intermediate' THEN 2
            WHEN 'Beginner' THEN 1
            ELSE 0
        END DESC
        LIMIT 1
    """, (skill_id,))

    mentor = cur.fetchone()

    if mentor:
        mentor_id = mentor[0]

        cur.execute("""
            UPDATE requests
            SET mentor_id = %s, status = 'Assigned'
            WHERE request_id = %s
        """, (mentor_id, request_id))

        print("Mentor assigned:", mentor_id)
    else:
        print("No mentor found")

    conn.commit()
    cur.close()
    conn.close()
