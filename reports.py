from db import get_connection, get_cursor

def top_mentors():
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute("""
        SELECT mentor_id, AVG(rating) as avg_rating
        FROM ratings
        GROUP BY mentor_id
        ORDER BY avg_rating DESC
        LIMIT 5
    """)

    print("\nTop Mentors:")
    for row in cur.fetchall():
        print("Mentor:", row[0], "Avg Rating:", round(row[1],2))

    cur.close()
    conn.close()


def most_requested_skills():
    conn = get_connection()
    cur = get_cursor(conn)

    cur.execute("""
        SELECT skill_id, COUNT(*) as total_requests
        FROM requests
        GROUP BY skill_id
        ORDER BY total_requests DESC
    """)

    print("\nMost Requested Skills:")
    for row in cur.fetchall():
        print("Skill:", row[0], "Requests:", row[1])

    cur.close()
    conn.close()
