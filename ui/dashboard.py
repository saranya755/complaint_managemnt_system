import tkinter as tk
from tkinter import messagebox
from complaint import create_complaint, get_complaints


def open_dashboard(root, user):
    frame = tk.Frame(root)
    frame.pack(pady=20)

    tk.Label(frame, text=f"Welcome, {user[1]}", font=("Arial", 14, "bold")).pack(pady=10)

    # 🔹 OPEN COMPLAINT FORM
    def open_form():
        win = tk.Toplevel()
        win.title("Raise Complaint")

        tk.Label(win, text="Title").pack()
        title = tk.Entry(win)
        title.pack()

        tk.Label(win, text="Description").pack()
        desc = tk.Entry(win)
        desc.pack()

        # ✅ SUBMIT FUNCTION (inside open_form)
        def submit():
            create_complaint(user[0], title.get(), desc.get())
            messagebox.showinfo("Success", "Complaint submitted successfully!")
            win.destroy()

        tk.Button(win, text="Submit", command=submit).pack(pady=10)

    # 🔹 VIEW COMPLAINTS
    def view():
        win = tk.Toplevel()
        win.title("My Complaints")

        data = get_complaints(user[0])

        if not data:
            tk.Label(win, text="No complaints found").pack()
        else:
            for row in data:
                tk.Label(win, text=f"{row[0]} | {row[1]} | {row[2]}").pack()

    # 🔘 BUTTONS
    tk.Button(frame, text="Raise Complaint", command=open_form).pack(pady=5)
    tk.Button(frame, text="View Complaints", command=view).pack(pady=5)