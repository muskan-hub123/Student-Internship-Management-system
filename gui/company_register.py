import sys
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models.company import Company


class CompanyRegistrationForm:
    def __init__(self, root):
        self.root = root
        self.root.title("Company Registration")
        self.root.resizable(False, False)
        self.company = None

        form = ttk.Frame(root, padding=20)
        form.grid()

        ttk.Label(form, text="Register your company", font=("TkDefaultFont", 16, "bold")).grid(
            row=0, column=0, columnspan=2, pady=(0, 16)
        )

        ttk.Label(form, text="Company name").grid(row=1, column=0, sticky="w", pady=5)
        self.name_entry = ttk.Entry(form, width=32)
        self.name_entry.grid(row=1, column=1, pady=5)

        ttk.Label(form, text="Email").grid(row=2, column=0, sticky="w", pady=5)
        self.email_entry = ttk.Entry(form, width=32)
        self.email_entry.grid(row=2, column=1, pady=5)

        ttk.Label(form, text="Password").grid(row=3, column=0, sticky="w", pady=5)
        self.password_entry = ttk.Entry(form, width=32, show="*")
        self.password_entry.grid(row=3, column=1, pady=5)

        ttk.Button(form, text="Register", command=self.register).grid(
            row=4, column=0, columnspan=2, sticky="ew", pady=(14, 0)
        )

        self.name_entry.focus_set()

    def register(self):
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.password_entry.get()

        if not name or not email or not password:
            messagebox.showerror(
                "Registration error",
                "Please provide a company name, email, and password.",
                parent=self.root,
            )
            return

        company = Company(name=name, email=email, password=password)
        if not company.register():
            messagebox.showerror(
                "Registration error",
                "The company could not be registered.",
                parent=self.root,
            )
            return

        self.company = company
        messagebox.showinfo(
            "Registration successful",
            f"{name} has been registered successfully.",
            parent=self.root,
        )
        self.password_entry.delete(0, tk.END)
        # Register ke baad Dashboard kholo
        self.root.destroy()
        from gui.company_dashboard import CompanyDashboard
        root2 = tk.Tk()
        CompanyDashboard(root2, company)
        root2.mainloop()


def main():
    root = tk.Tk()
    CompanyRegistrationForm(root)
    root.mainloop()


if __name__ == "__main__":
    main()