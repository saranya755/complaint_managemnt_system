import tkinter as tk
from tkinter import messagebox
from auth import login_user, register_user


def open_login(root):
    frame = tk.Frame(root)
    frame.pack(pady=50)

    tk.Label(
        frame,
        text="Complaint Management System",
        font=("Arial", 14, "bold")
    ).pack(pady=10)

    # 🔹 LOGIN FIELDS
    tk.Label(frame, text="Username").pack()
    username_entry = tk.Entry(frame)
    username_entry.pack()

    tk.Label(frame, text="Password").pack()
    password_entry = tk.Entry(frame, show="*")
    password_entry.pack()

    # 🔐 LOGIN FUNCTION
    def login():
        username = username_entry.get()
        password = password_entry.get()

        user = login_user(username, password)

        if user:
            messagebox.showinfo("Success", "Login successful")
            frame.destroy()

            # ✅ ADMIN CHECK
            if username == "admin":
                from ui.admin import open_admin_panel
                open_admin_panel(root)
            else:
                from ui.dashboard import open_dashboard
                open_dashboard(root, user)

        else:
            messagebox.showerror("Error", "Invalid credentials")

    tk.Button(frame, text="Login", command=login).pack(pady=10)

    # 🔹 SIGNUP WINDOW
    def open_signup():
        win = tk.Toplevel()
        win.title("Sign Up")

        tk.Label(win, text="Name").pack()
        name_entry = tk.Entry(win)
        name_entry.pack()

        tk.Label(win, text="Email").pack()
        email_entry = tk.Entry(win)
        email_entry.pack()

        tk.Label(win, text="Username").pack()
        username_entry2 = tk.Entry(win)
        username_entry2.pack()

        tk.Label(win, text="Password").pack()
        password_entry2 = tk.Entry(win, show="*")
        password_entry2.pack()

        # 🆕 REGISTER FUNCTION
        def register():
            register_user(
                name_entry.get(),
                email_entry.get(),
                username_entry2.get(),
                password_entry2.get()
            )
            messagebox.showinfo("Success", "Account created!")
            win.destroy()

        tk.Button(win, text="Register", command=register).pack(pady=10)

    # 🔘 SIGNUP BUTTON
    tk.Button(frame, text="Sign Up", command=open_signup).pack(pady=5)