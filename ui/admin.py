import tkinter as tk
from db import get_connection
from tkinter import messagebox


def open_admin_panel(root):
    frame = tk.Frame(root)
    frame.pack(pady=20)

    tk.Label(frame, text="Admin Panel", font=("Arial", 16, "bold")).pack()

    def load_complaints():
        win = tk.Toplevel()
        conn = get_connection()
        cur = conn.cursor()

        cur.execute("""
            SELECT c.complaint_id, u.name, c.title, s.status_name
            FROM complaints c
            JOIN users u ON c.user_id = u.user_id
            LEFT JOIN status_updates su ON c.complaint_id = su.complaint_id
            LEFT JOIN status s ON su.status_id = s.status_id
        """)

        rows = cur.fetchall()

        for row in rows:
            comp_id = row[0]

            tk.Label(win, text=f"{row[1]} | {row[2]} | {row[3]}").pack()

            def resolve(c_id=comp_id):
                conn = get_connection()
                cur = conn.cursor()

                cur.execute("""
                    INSERT INTO status_updates (complaint_id, status_id, remarks)
                    VALUES (%s, 3, 'Resolved by admin')
                """, (c_id,))

                conn.commit()
                conn.close()

                messagebox.showinfo("Updated", "Marked as Resolved")

            tk.Button(win, text="Mark Resolved", command=resolve).pack()

        conn.close()

    tk.Button(frame, text="View Complaints", command=load_complaints).pack(pady=10)