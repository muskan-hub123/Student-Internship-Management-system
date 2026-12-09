
import tkinter as tk
from tkinter import messagebox
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.admin import Admin
from gui.admin_dashboard import AdminDashboard


class AdminLogin:

    def __init__(self, root):
        self.root = root
        self.admin = Admin()

        self.root.title("Admin Login")
        self.root.geometry("450x400")
        self.root.configure(bg="#F4F6F9")
        self.root.resizable(False, False)

        tk.Label(
            root,
            text="ADMIN LOGIN",
            font=("Arial", 23, "bold"),
            bg="#1E3A5F",
            fg="white",
            pady=20
        ).pack(fill="x")

        tk.Label(
            root,
            text="Username",
            font=("Arial", 12),
            bg="#F4F6F9"
        ).pack(pady=(30, 5))

        self.username = tk.Entry(root, font=("Arial", 12), width=28)
        self.username.pack()

        tk.Label(
            root,
            text="Password",
            font=("Arial", 12),
            bg="#F4F6F9"
        ).pack(pady=(20, 5))

        self.password = tk.Entry(
            root, font=("Arial", 12), width=28, show="*"
        )
        self.password.pack()

        tk.Button(
            root,
            text="Login",
            font=("Arial", 12, "bold"),
            bg="#1E3A5F",
            fg="white",
            width=18,
            command=self.login
        ).pack(pady=30)

    def login(self):

        username = self.username.get().strip()
        password = self.password.get()

        if not username:
            messagebox.showerror("Validation Error", "Username is required.")
            self.username.focus_set()
            return
        if not password:
            messagebox.showerror("Validation Error", "Password is required.")
            self.password.focus_set()
            return
        if not self.admin.username_exists(username):
            messagebox.showerror("Login Failed", "Admin username not found.")
            return

        if self.admin.login(username, password):

            messagebox.showinfo("Success", "Login Successful!")

            self.root.destroy()

            dashboard_root = tk.Tk()
            AdminDashboard(dashboard_root)
            dashboard_root.mainloop()

        else:
            messagebox.showerror(
                "Login Failed",
                "Incorrect password."
            )


if __name__ == "__main__":

    root = tk.Tk()
    app = AdminLogin(root)
    root.mainloop()
