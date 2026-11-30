import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import tkinter as tk
from tkinter import ttk, messagebox

from models.company import Company


class CompanyRegistrationForm:

    def __init__(self, root):
        self.root = root
        self.root.title("Company Registration")
        self.root.geometry("400x400")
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

        if not name or not email or not password:
            messagebox.showerror(
                "Error",
                "Please fill all required fields."
            )
            return

        company = Company(
            name=name,
            email=email,
            password=password
        )

        if not company.register():
            messagebox.showerror(
                "Registration Failed",
                "Invalid details or email already registered."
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
