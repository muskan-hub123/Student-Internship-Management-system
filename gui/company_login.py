import tkinter as tk
from tkinter import ttk, messagebox

from models.company import Company
from gui.company_dashboard import CompanyDashboard
from utils.validators import validate_email


class CompanyLogin:

    def __init__(self, root):
        self.root = root

        self.root.title("Company Login")
        self.root.geometry("400x350")
        self.root.resizable(False, False)

        frame = ttk.Frame(root, padding=30)
        frame.pack(expand=True, fill="both")

        ttk.Label(
            frame,
            text="Company Login",
            font=("Arial", 18, "bold")
        ).pack(pady=15)

        ttk.Label(frame, text="Email:").pack(anchor="w")
        self.email_entry = ttk.Entry(frame, width=35)
        self.email_entry.pack(pady=5)

        ttk.Label(frame, text="Password:").pack(anchor="w")
        self.password_entry = ttk.Entry(frame, width=35, show="*")
        self.password_entry.pack(pady=5)

        ttk.Button(
            frame,
            text="Login",
            command=self.login
        ).pack(fill="x", pady=20)

    def login(self):
        email = self.email_entry.get().strip()
        password = self.password_entry.get()

        if not email:
            messagebox.showerror("Validation Error", "Email is required.")
            self.email_entry.focus_set()
            return
        if not validate_email(email):
            messagebox.showerror("Validation Error", "Please enter a valid email address.")
            self.email_entry.focus_set()
            return
        if not password:
            messagebox.showerror("Validation Error", "Password is required.")
            self.password_entry.focus_set()
            return

        company = Company("", email, password)
        if not company.email_exists(email):
            messagebox.showerror("Login Failed", "No company account was found with this email.")
            return
        if company.login(email, password):
            messagebox.showinfo("Success", "Login successful!")
            self.root.destroy()

            dashboard_root = tk.Tk()
            CompanyDashboard(dashboard_root, company)
            dashboard_root.mainloop()
        else:
            messagebox.showerror(
                "Login Failed",
                "Incorrect password."
            )
