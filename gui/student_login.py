import tkinter as tk
from tkinter import messagebox

from models.student import Student
from gui.student_dashboard import StudentDashboard
from utils.validators import validate_email


class StudentLogin:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Login")
        self.root.geometry("450x400")
        self.root.configure(bg="#f2f5fa")

        tk.Label(
            root,
            text="Student Login",
            font=("Arial", 22, "bold"),
            bg="#f2f5fa",
            fg="#17365D"
        ).pack(pady=30)

        tk.Label(
            root,
            text="Email",
            bg="#f2f5fa"
        ).pack()

        self.email_entry = tk.Entry(root, width=35)
        self.email_entry.pack(pady=10)

        tk.Label(
            root,
            text="Password",
            bg="#f2f5fa"
        ).pack()

        self.password_entry = tk.Entry(
            root, width=35, show="*"
        )
        self.password_entry.pack(pady=10)

        tk.Button(
            root,
            text="Login",
            command=self.login_student,
            bg="#17365D",
            fg="white",
            width=20
        ).pack(pady=25)

    def login_student(self):

        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()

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

        student = Student()

        try:
            if not student.email_exists(email):
                messagebox.showerror("Login Failed", "No student account was found with this email.")
                return
            if student.login(email, password):

                messagebox.showinfo(
                    "Login Successful",
                    f"Welcome, {student.name}!"
                )

                self.root.destroy()

                dashboard_root = tk.Tk()
                StudentDashboard(dashboard_root, student)
                dashboard_root.mainloop()

            else:
                messagebox.showerror(
                    "Login Failed",
                    "Incorrect password."
                )

        except Exception as error:
            messagebox.showerror(
                "Error",
                str(error)
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentLogin(root)
    root.mainloop()