
import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models.admin import Admin


class AdminDashboard:

    def __init__(self, root):
        self.root = root
        self.admin = Admin()

        self.root.title("Student Internship Management System - Admin")
        self.root.geometry("1100x700")
        self.root.configure(bg="#F4F6F9")

        self.create_dashboard()

    def create_dashboard(self):

        title = tk.Label(
            self.root,
            text="ADMIN DASHBOARD",
            font=("Arial", 23, "bold"),
            bg="#1E3A5F",
            fg="white",
            pady=18
        )
        title.pack(fill="x")

        # Statistics section
        stats_frame = tk.Frame(self.root, bg="#F4F6F9")
        stats_frame.pack(pady=20)

        self.student_count = self.create_card(
            stats_frame, "Total Students", len(self.admin.view_students()), 0
        )

        self.company_count = self.create_card(
            stats_frame, "Total Companies", len(self.admin.view_companies()), 1
        )

        self.internship_count = self.create_card(
            stats_frame, "Total Internships", len(self.admin.view_internships()), 2
        )

        self.application_count = self.create_card(
            stats_frame, "Total Applications", len(self.admin.view_applications()), 3
        )

        # Buttons
        button_frame = tk.Frame(self.root, bg="#F4F6F9")
        button_frame.pack(pady=10)

        buttons = [
            ("Students", self.show_students),
            ("Companies", self.show_companies),
            ("Internships", self.show_internships),
            ("Applications", self.show_applications)
        ]

        for i, (text, command) in enumerate(buttons):
            ttk.Button(
                button_frame,
                text=text,
                command=command,
                width=20
            ).grid(row=0, column=i, padx=8)

        # Data table
        self.table = ttk.Treeview(
            self.root,
            show="headings",
            height=15
        )
        self.table.pack(fill="both", expand=True, padx=25, pady=15)

        # Approve / Reject buttons
        action_frame = tk.Frame(self.root, bg="#F4F6F9")
        action_frame.pack(pady=10)

        ttk.Button(
            action_frame,
            text="Approve Internship",
            command=lambda: self.update_status("Approved")
        ).pack(side="left", padx=10)

        ttk.Button(
            action_frame,
            text="Reject Internship",
            command=lambda: self.update_status("Rejected")
        ).pack(side="left", padx=10)

        self.show_students()

    def create_card(self, parent, title, count, column):

        card = tk.Frame(
            parent,
            bg="white",
            width=220,
            height=100,
            highlightbackground="#D6DCE5",
            highlightthickness=1
        )
        card.grid(row=0, column=column, padx=8)
        card.pack_propagate(False)

        tk.Label(
            card,
            text=title,
            font=("Arial", 11),
            bg="white",
            fg="#555555"
        ).pack(pady=(15, 5))

        tk.Label(
            card,
            text=str(count),
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#1E3A5F"
        ).pack()

        return card

    def display_data(self, columns, data):

        self.table.delete(*self.table.get_children())
        self.table["columns"] = columns

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=150, anchor="center")

        for row in data:
            self.table.insert("", "end", values=tuple(row))

    def show_students(self):

        data = self.admin.view_students()

        # Password hidden
        safe_data = [row[:3] for row in data]

        self.display_data(
            ("Student ID", "Name", "Email"),
            safe_data
        )

    def show_companies(self):

        data = self.admin.view_companies()

        # Password hidden
        safe_data = [row[:3] for row in data]

        self.display_data(
            ("Company ID", "Name", "Email"),
            safe_data
        )
    def show_internships(self):
        self.display_data(
            (
                "Internship ID",
                "Company ID",
                "Title",
                "Description",
                "Location",
                "Stipend",
                "Duration",
                "Deadline",
                "Status"
            ),
            self.admin.view_internships()
        )


    def show_applications(self):

        self.display_data(
            ("Application ID", "Student ID", "Internship ID", "Status"),
            self.admin.view_applications()
        )

    def update_status(self, status):

        selected = self.table.selection()

        if not selected:
            messagebox.showwarning(
                "Selection Required",
                "Please select an internship first."
            )
            return

        values = self.table.item(selected[0], "values")

        try:
            internship_id = int(values[0])
        except (ValueError, IndexError):
            messagebox.showwarning(
                "Invalid Selection",
                "Please select a row from the Internships section."
            )
            return

        result = self.admin.update_internship_status(
            internship_id, status
        )

        if result:
            messagebox.showinfo(
                "Success",
                f"Internship {status} successfully!"
            )
            self.show_internships()
        else:
            messagebox.showerror(
                "Error",
                "Internship status could not be updated."
            )


if __name__ == "__main__":

    root = tk.Tk()
    app = AdminDashboard(root)
    root.mainloop()
