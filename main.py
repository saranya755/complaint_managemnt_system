import tkinter as tk
from ui.login import open_login

root = tk.Tk()
root.title("Complaint Management System")
root.geometry("400x400")

open_login(root)

root.mainloop()