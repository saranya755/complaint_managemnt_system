from db import get_connection
import uuid

def create_complaint(user_id, title, description):
    conn = get_connection()
    cur = conn.cursor()

    complaint_id = str(uuid.uuid4())

    # Insert complaint
    cur.execute("""
        INSERT INTO complaints
        (complaint_id, user_id, department_id, priority_id, title, description)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (complaint_id, user_id, 1, 1, title, description))

    # ✅ ADD THIS PART (NEW)
    cur.execute("""
        INSERT INTO status_updates (complaint_id, status_id, remarks)
        VALUES (%s, 1, 'Complaint submitted')
    """, (complaint_id,))

    conn.commit()
    conn.close()


def get_complaints(user_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT c.title, c.description, 
               COALESCE(s.status_name, 'Pending')
        FROM complaints c
        LEFT JOIN status_updates su ON c.complaint_id = su.complaint_id
        LEFT JOIN status s ON su.status_id = s.status_id
        WHERE c.user_id = %s
    """, (user_id,))

    data = cur.fetchall()
    conn.close()

    return data