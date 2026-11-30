import tkinter as tk
from tkinter import messagebox

from models.student import Student


class StudentRegister:

    def __init__(self, root):
        self.root = root
        self.root.title("Student Registration")
        self.root.geometry("450x500")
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
        password = self.password_entry.get().strip()

        if not name or not email or not password:
            messagebox.showerror(
                "Error", "Please fill all fields."
            )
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
        else:
            messagebox.showerror("Registration Failed", message)


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentRegister(root)
    root.mainloop()