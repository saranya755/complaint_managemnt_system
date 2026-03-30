from db import get_connection

# 🔐 LOGIN FUNCTION
def login_user(username, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT user_id, name FROM users
        WHERE username=%s AND password_hash=%s
    """, (username, password))

    user = cur.fetchone()
    conn.close()

    return user


# 🆕 REGISTER FUNCTION (SIGNUP)
def register_user(name, email, username, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO users (user_id, name, email, username, password_hash)
        VALUES (gen_random_uuid(), %s, %s, %s, %s)
    """, (name, email, username, password))

    conn.commit()
    conn.close()