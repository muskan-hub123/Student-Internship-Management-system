import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import tkinter as tk
from tkinter import ttk, messagebox

from models.company import Company
from utils.validators import validate_name, validate_email, validate_password


class CompanyRegistrationForm:

    def __init__(self, root):
        self.root = root
        self.root.title("Company Registration")
        self.root.geometry("400x450")
        self.root.resizable(False, False)

        self.company = None

        form = ttk.Frame(root, padding=25)
        form.pack(fill="both", expand=True)

        ttk.Label(
            form,
            text="Company Registration",
            font=("Arial", 17, "bold")
        ).pack(pady=15)

        ttk.Label(form, text="Company Name").pack(anchor="w")
        self.name_entry = ttk.Entry(form, width=35)
        self.name_entry.pack(pady=5)

        ttk.Label(form, text="Email").pack(anchor="w")
        self.email_entry = ttk.Entry(form, width=35)
        self.email_entry.pack(pady=5)

        ttk.Label(form, text="Password").pack(anchor="w")
        self.password_entry = ttk.Entry(
            form, width=35, show="*"
        )
        self.password_entry.pack(pady=5)

        ttk.Label(form, text="Confirm Password").pack(anchor="w")
        self.confirm_password_entry = ttk.Entry(
            form, width=35, show="*"
        )
        self.confirm_password_entry.pack(pady=5)

        ttk.Button(
            form,
            text="Register",
            command=self.register
        ).pack(pady=20)

        self.name_entry.focus_set()

    def register(self):
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        if not name:
            messagebox.showerror("Validation Error", "Company name is required.")
            self.name_entry.focus_set()
            return
        if not validate_name(name):
            messagebox.showerror("Validation Error", "Company name must contain at least 2 letters and may include spaces, hyphens or apostrophes.")
            self.name_entry.focus_set()
            return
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
        if not validate_password(password):
            messagebox.showerror("Validation Error", "Password must be at least 8 characters and include at least one letter and one number.")
            self.password_entry.focus_set()
            return
        if not confirm_password:
            messagebox.showerror("Validation Error", "Please confirm your password.")
            self.confirm_password_entry.focus_set()
            return
        if password != confirm_password:
            messagebox.showerror("Validation Error", "Passwords do not match.")
            self.confirm_password_entry.focus_set()
            return

        company = Company(
            name=name,
            email=email,
            password=password
        )

        if company.email_exists(email):
            messagebox.showerror(
                "Registration Failed",
                "This email is already registered."
            )
            self.email_entry.focus_set()
            return

        if not company.register():
            messagebox.showerror(
                "Registration Failed",
                "Company registration could not be completed. Please check your details."
            )
            return

        self.company = company

        messagebox.showinfo(
            "Success",
            "Company registered successfully!"
        )

        self.root.destroy()

        from gui.company_dashboard import run_dashboard
        run_dashboard(company)


def main():
    root = tk.Tk()
    CompanyRegistrationForm(root)
    root.mainloop()


if __name__ == "__main__":
    main()
