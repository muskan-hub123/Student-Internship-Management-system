
import tkinter as tk
from tkinter import ttk, messagebox

from database.database import init_db


def open_admin():
    try:
        from gui.admin_login import AdminLogin

        root.destroy()
        admin_root = tk.Tk()
        AdminLogin(admin_root)
        admin_root.mainloop()

    except Exception as e:
        messagebox.showerror("Admin Error", str(e))


def open_company():
    try:
        from gui.company_register import CompanyRegistrationForm

        root.destroy()
        company_root = tk.Tk()
        CompanyRegistrationForm(company_root)
        company_root.mainloop()

    except Exception as e:
        messagebox.showerror("Company Error", str(e))




def open_company_login():
    try:
        from gui.company_login import CompanyLogin

        root.destroy()
        company_root = tk.Tk()
        CompanyLogin(company_root)
        company_root.mainloop()

    except Exception as e:
        messagebox.showerror("Company Login Error", str(e))
def open_student_login():
    try:
        from gui.student_login import StudentLogin

        root.destroy()
        student_root = tk.Tk()
        StudentLogin(student_root)
        student_root.mainloop()

    except Exception as e:
        messagebox.showerror("Student Login Error", str(e))


def open_student_register():
    try:
        from gui.student_register import StudentRegister

        root.destroy()
        student_root = tk.Tk()
        StudentRegister(student_root)
        student_root.mainloop()

    except Exception as e:
        messagebox.showerror("Student Registration Error", str(e))


def main():
    global root

    init_db()

    root = tk.Tk()
    root.title("Student Internship Management System")
    root.geometry("500x500")
    root.resizable(False, False)

    frame = ttk.Frame(root, padding=30)
    frame.pack(expand=True)

    ttk.Label(
        frame,
        text="Student Internship Management System",
        font=("Arial", 17, "bold")
    ).pack(pady=25)

    ttk.Button(
        frame,
        text="Admin Login",
        command=open_admin
    ).pack(fill="x", pady=10)

    ttk.Button(
        frame,
        text="Company Registration",
        command=open_company
    ).pack(fill="x", pady=10)

    ttk.Button(
        frame,
        text="Company Login",
        command=open_company_login
    ).pack(fill="x", pady=10)

    ttk.Button(
        frame,
        text="Student Login",
        command=open_student_login
    ).pack(fill="x", pady=10)

    ttk.Button(
        frame,
        text="Student Registration",
        command=open_student_register
    ).pack(fill="x", pady=10)

    root.mainloop()


if __name__ == "__main__":
    main()
