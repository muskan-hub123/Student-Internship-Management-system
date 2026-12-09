import tkinter as tk
from tkinter import messagebox

from models.student import Student


class StudentRegister:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Registration")
        self.root.geometry("450x550")
        self.root.configure(bg="#f2f5fa")

        tk.Label(
            root,
            text="Student Registration",
            font=("Arial", 22, "bold"),
            bg="#f2f5fa",
            fg="#17365D"
        ).pack(pady=25)

        tk.Label(root, text="Full Name", bg="#f2f5fa").pack()
        self.name_entry = tk.Entry(root, width=35)
        self.name_entry.pack(pady=8)

        tk.Label(root, text="Email", bg="#f2f5fa").pack()
        self.email_entry = tk.Entry(root, width=35)
        self.email_entry.pack(pady=8)

        tk.Label(root, text="Password", bg="#f2f5fa").pack()
        self.password_entry = tk.Entry(
            root, width=35, show="*"
        )
        self.password_entry.pack(pady=8)

        tk.Label(root, text="Confirm Password", bg="#f2f5fa").pack()
        self.confirm_password_entry = tk.Entry(
            root, width=35, show="*"
        )
        self.confirm_password_entry.pack(pady=8)

        tk.Button(
            root,
            text="Register",
            command=self.register_student,
            bg="#17365D",
            fg="white",
            width=20
        ).pack(pady=25)

    def register_student(self):
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.password_entry.get()
        confirm_password = self.confirm_password_entry.get()

        if not name:
            messagebox.showerror("Validation Error", "Full name is required.")
            self.name_entry.focus_set()
            return
        if not email:
            messagebox.showerror("Validation Error", "Email is required.")
            self.email_entry.focus_set()
            return
        if not password:
            messagebox.showerror("Validation Error", "Password is required.")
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

        student = Student(
            name=name,
            email=email,
            password=password
        )

        success, message = student.register()

        if success:
            messagebox.showinfo("Success", message)
            self.name_entry.delete(0, tk.END)
            self.email_entry.delete(0, tk.END)
            self.password_entry.delete(0, tk.END)
            self.confirm_password_entry.delete(0, tk.END)
        else:
            messagebox.showerror("Registration Failed", message)


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentRegister(root)
    root.mainloop()