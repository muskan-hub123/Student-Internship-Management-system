import tkinter as tk
from tkinter import messagebox
from utils.validators import validate_name, validate_email


class StudentDashboard:

    def __init__(self, root, student):
        self.root = root
        self.student = student

        self.root.title("Student Dashboard")
        self.root.geometry("650x550")
        self.root.configure(bg="#f2f5fa")

        tk.Label(
            root,
            text="Student Dashboard",
            font=("Arial", 25, "bold"),
            bg="#f2f5fa",
            fg="#17365D"
        ).pack(pady=30)

        tk.Label(
            root,
            text=f"Welcome, {student.name}!",
            font=("Arial", 17),
            bg="#f2f5fa",
            fg="#333333"
        ).pack(pady=15)

        tk.Button(
            root,
            text="View Profile",
            width=25,
            command=self.view_profile
        ).pack(pady=10)

        tk.Button(
            root,
            text="Update Profile",
            width=25,
            command=self.update_profile
        ).pack(pady=10)

        tk.Button(
            root,
            text="Available Internships",
            width=25,
            command=self.view_internships
        ).pack(pady=10)

        tk.Button(
            root,
            text="Apply for Internship",
            width=25,
            command=self.apply_internship
        ).pack(pady=10)

        tk.Button(
            root,
            text="My Applications",
            width=25,
            command=self.view_my_applications
        ).pack(pady=10)

        tk.Button(
            root,
            text="Logout",
            width=25,
            bg="#a83232",
            fg="white",
            command=self.logout
        ).pack(pady=25)

    def view_profile(self):
        profile = self.student.view_profile()

        if profile:
            messagebox.showinfo(
                "Student Profile",
                f"Student ID: {profile[0]}\n"
                f"Name: {profile[1]}\n"
                f"Email: {profile[2]}"
            )
        else:
            messagebox.showerror("Error", "Profile not found.")

    def update_profile(self):
        window = tk.Toplevel(self.root)
        window.title("Update Profile")
        window.geometry("350x300")

        tk.Label(window, text="Name").pack(pady=5)

        name_entry = tk.Entry(window, width=30)
        name_entry.insert(0, self.student.name)
        name_entry.pack(pady=5)

        tk.Label(window, text="Email").pack(pady=5)

        email_entry = tk.Entry(window, width=30)
        email_entry.insert(0, self.student.email)
        email_entry.pack(pady=5)

        def save_changes():
            name = name_entry.get().strip()
            email = email_entry.get().strip()

            if not name:
                messagebox.showerror("Validation Error", "Name is required.")
                name_entry.focus_set()
                return
            if not validate_name(name):
                messagebox.showerror("Validation Error", "Please enter a valid name.")
                name_entry.focus_set()
                return
            if not email:
                messagebox.showerror("Validation Error", "Email is required.")
                email_entry.focus_set()
                return
            if not validate_email(email):
                messagebox.showerror("Validation Error", "Please enter a valid email address.")
                email_entry.focus_set()
                return

            if self.student.update_profile(name, email):
                messagebox.showinfo(
                    "Success",
                    "Profile updated successfully!"
                )
                window.destroy()
            else:
                messagebox.showerror(
                    "Error",
                    "Email already exists or profile was not updated."
                )

        tk.Button(
            window,
            text="Save Changes",
            command=save_changes
        ).pack(pady=20)

    
    
    def view_internships(self):
        internships = self.student.view_approved_internships()

        window = tk.Toplevel(self.root)
        window.title("Available Internships")
        window.geometry("700x650")

        tk.Label(
            window,
            text="Available Approved Internships",
            font=("Arial", 18, "bold"),
            fg="#17365D"
        ).pack(pady=15)

        if not internships:
            tk.Label(
                window,
                text="No approved internships available."
            ).pack(pady=20)
            return

        for internship in internships:
            (
                internship_id, company, title, description,
                location, stipend, duration, deadline, status
            ) = internship

            details = tk.LabelFrame(
                window,
                text=f"Internship ID: {internship_id}",
                font=("Arial", 12, "bold"),
                padx=12,
                pady=10
            )
            details.pack(fill="x", padx=20, pady=10)

            info = (
                f"Company: {company}\n"
                f"Title: {title}\n"
                f"Description: {description}\n"
                f"Location: {location or 'Not specified'}\n"
                f"Stipend: {stipend or 'Not specified'}\n"
                f"Duration: {duration or 'Not specified'}\n"
                f"Deadline: {deadline or 'Not specified'}\n"
                f"Status: {status}"
            )

            tk.Label(
                details,
                text=info,
                justify="left",
                anchor="w",
                wraplength=600,
                font=("Arial", 10)
            ).pack(fill="x")

    def apply_internship(self):
        window = tk.Toplevel(self.root)
        window.title("Apply for Internship")
        window.geometry("400x250")

        tk.Label(
            window,
            text="Enter Internship ID",
            font=("Arial", 14, "bold")
        ).pack(pady=20)

        internship_entry = tk.Entry(window, width=25)
        internship_entry.pack(pady=10)

        def submit_application():
            internship_id = internship_entry.get().strip()

            if not internship_id.isdigit():
                messagebox.showerror(
                    "Error",
                    "Please enter a valid Internship ID."
                )
                return

            success, message = self.student.apply_for_internship(
                int(internship_id)
            )

            if success:
                messagebox.showinfo("Success", message)
                window.destroy()
            else:
                messagebox.showerror("Error", message)

        tk.Button(
            window,
            text="Submit Application",
            command=submit_application
        ).pack(pady=20)



    def view_my_applications(self):
        applications = self.student.view_my_applications()

        window = tk.Toplevel(self.root)
        window.title("My Applications")
        window.geometry("650x450")

        tk.Label(
            window,
            text="My Applications",
            font=("Arial", 20, "bold")
        ).pack(pady=20)

        if not applications:
            tk.Label(
                window,
                text="You have not applied for any internship yet."
            ).pack(pady=20)
            return

        for application in applications:
            application_id, title, company, status = application

            tk.Label(
                window,
                text=(
                    f"Application ID: {application_id}\n"
                    f"Internship: {title}\n"
                    f"Company: {company}\n"
                    f"Status: {status}"
                ),
                justify="left",
                wraplength=550
            ).pack(anchor="w", padx=25, pady=10)
    def logout(self):
        self.root.destroy()


if __name__ == "__main__":
    print("Please open dashboard through student login.")