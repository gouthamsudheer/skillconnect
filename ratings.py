from db import get_connection, get_cursor

def rate_mentor():
    conn = get_connection()
    cur = get_cursor(conn)

    mentor_id = int(input("Mentor ID: "))
    learner_id = int(input("Learner ID: "))
    rating = int(input("Rating (1-5): "))
    feedback = input("Feedback: ")

    if rating < 1 or rating > 5:
        print("Rating must be 1-5")
        return

    cur.execute("""
        INSERT INTO ratings(mentor_id, learner_id, rating, feedback)
        VALUES (%s, %s, %s, %s)
    """, (mentor_id, learner_id, rating, feedback))

    conn.commit()
    print("Rating submitted!")

    cur.close()
    conn.close()
