
import tkinter as tk
from tkinter import ttk, messagebox
from utils.validators import validate_internship


class CompanyDashboard:

    def __init__(self, root, company):
        self.root = root
        self.company = company

        self.root.title(f"Company Dashboard - {company.name}")
        self.root.geometry("950x650")
        self.root.minsize(750, 500)

        self.page = ttk.Frame(root, padding=15)
        self.page.pack(fill="both", expand=True)

        header = ttk.Frame(self.page)
        header.pack(fill="x", pady=(0, 15))

        ttk.Label(
            header,
            text=f"Welcome, {company.name}",
            font=("Arial", 18, "bold")
        ).pack(anchor="w")

        ttk.Label(
            header,
            text=company.email
        ).pack(anchor="w")

        self.tabs = ttk.Notebook(self.page)
        self.tabs.pack(fill="both", expand=True)

        self._build_overview_tab()
        self._build_internships_tab()
        self._build_applicants_tab()

        self.refresh_data()

    def _build_overview_tab(self):
        tab = ttk.Frame(self.tabs, padding=20)
        self.tabs.add(tab, text="Overview")

        ttk.Label(
            tab,
            text="Company Overview",
            font=("Arial", 16, "bold")
        ).pack(anchor="w", pady=10)

        self.internship_count = ttk.Label(
            tab, text="Total Internships: 0"
        )
        self.internship_count.pack(anchor="w", pady=10)

        self.applicant_count = ttk.Label(
            tab, text="Total Applicants: 0"
        )
        self.applicant_count.pack(anchor="w", pady=10)

        ttk.Button(
            tab,
            text="Refresh Dashboard",
            command=self.refresh_data
        ).pack(anchor="w", pady=15)

    def _build_internships_tab(self):
        tab = ttk.Frame(self.tabs, padding=15)
        self.tabs.add(tab, text="My Internships")

        form = ttk.LabelFrame(
            tab, text="Post New Internship", padding=10
        )
        form.pack(fill="x", pady=10)

        self.title_entry = self._add_field(
            form, "Internship Title:", 0
        )
        self.description_entry = self._add_field(
            form, "Description:", 1
        )
        self.location_entry = self._add_field(
            form, "Location:", 2
        )
        self.stipend_entry = self._add_field(
            form, "Stipend:", 3
        )
        self.duration_entry = self._add_field(
            form, "Duration:", 4
        )
        self.deadline_entry = self._add_field(
            form, "Deadline:", 5
        )

        action_frame = ttk.Frame(form)
        action_frame.grid(row=6, column=1, pady=10, sticky="w")

        ttk.Button(
            action_frame,
            text="Post Internship",
            command=self.post_internship
        ).pack(side="left", padx=(0, 8))

        ttk.Button(
            action_frame,
            text="Edit Selected",
            command=self.edit_selected_internship
        ).pack(side="left")

        table_frame = ttk.Frame(tab)
        table_frame.pack(fill="both", expand=True, pady=10)

        columns = (
            "id", "title", "location", "stipend",
            "duration", "deadline", "status"
        )

        self.internship_tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        headings = {
            "id": "ID",
            "title": "Title",
            "location": "Location",
            "stipend": "Stipend",
            "duration": "Duration",
            "deadline": "Deadline",
            "status": "Status"
        }

        for col, heading in headings.items():
            self.internship_tree.heading(col, text=heading)
            self.internship_tree.column(col, width=110)

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.internship_tree.yview
        )
        self.internship_tree.configure(
            yscrollcommand=scrollbar.set
        )

        self.internship_tree.pack(
            side="left", fill="both", expand=True
        )
        scrollbar.pack(side="right", fill="y")

    def _build_applicants_tab(self):
        tab = ttk.Frame(self.tabs, padding=15)
        self.tabs.add(tab, text="Applicants")

        ttk.Label(
            tab,
            text="Student Applications",
            font=("Arial", 15, "bold")
        ).pack(anchor="w", pady=10)

        columns = (
            "application_id",
            "student_name",
            "student_email",
            "internship_title",
            "status"
        )

        self.applicant_tree = ttk.Treeview(
            tab,
            columns=columns,
            show="headings"
        )

        headings = {
            "application_id": "Application ID",
            "student_name": "Student Name",
            "student_email": "Student Email",
            "internship_title": "Internship",
            "status": "Status"
        }

        for col, heading in headings.items():
            self.applicant_tree.heading(col, text=heading)
            self.applicant_tree.column(col, width=150)

        self.applicant_tree.pack(
            fill="both", expand=True, pady=10
        )

        controls = ttk.Frame(tab)
        controls.pack(fill="x", pady=10)

        ttk.Label(
            controls, text="New Status:"
        ).pack(side="left", padx=5)

        self.status_var = tk.StringVar(value="Accepted")

        status_box = ttk.Combobox(
            controls,
            textvariable=self.status_var,
            values=["Pending", "Accepted", "Rejected"],
            state="readonly",
            width=15
        )
        status_box.pack(side="left", padx=5)

        ttk.Button(
            controls,
            text="Update Selected Application",
            command=self.update_selected_applicant
        ).pack(side="left", padx=10)

    def _add_field(self, parent, label, row):
        ttk.Label(
            parent, text=label
        ).grid(row=row, column=0, sticky="w", padx=5, pady=4)

        entry = ttk.Entry(parent, width=40)
        entry.grid(row=row, column=1, sticky="w", padx=5, pady=4)

        return entry

    def post_internship(self):
        title = self.title_entry.get().strip()
        description = self.description_entry.get().strip()
        location = self.location_entry.get().strip()
        stipend = self.stipend_entry.get().strip()
        duration = self.duration_entry.get().strip()
        deadline = self.deadline_entry.get().strip()

        valid, validation_message = validate_internship(
            title, description, stipend, deadline,
            location, duration
        )
        if not valid:
            messagebox.showerror("Validation Error", validation_message)
            return

        success = self.company.post_internship(
            title,
            description,
            location or None,
            stipend or None,
            duration or None,
            deadline or None
        )

        if success:
            messagebox.showinfo(
                "Success",
                "Internship posted successfully!"
            )

            for entry in (
                self.title_entry,
                self.description_entry,
                self.location_entry,
                self.stipend_entry,
                self.duration_entry,
                self.deadline_entry
            ):
                entry.delete(0, tk.END)

            self.refresh_data()

        else:
            messagebox.showerror(
                "Error",
                "Could not post internship."
            )

    def edit_selected_internship(self):
        selected = self.internship_tree.selection()
        if not selected:
            messagebox.showwarning(
                "Select Internship",
                "Please select one of your internships to edit."
            )
            return

        values = self.internship_tree.item(selected[0], "values")
        internship_id = int(values[0])

        internship = next(
            (
                item for item in self.company.get_company_internships()
                if item["internship_id"] == internship_id
            ),
            None
        )
        if internship is None:
            messagebox.showerror(
                "Not Found",
                "The selected internship could not be found."
            )
            return

        window = tk.Toplevel(self.root)
        window.title("Edit Internship")
        window.geometry("520x480")
        window.transient(self.root)
        window.grab_set()

        fields = [
            ("Title", "title"),
            ("Description", "description"),
            ("Location", "location"),
            ("Stipend", "stipend"),
            ("Duration", "duration"),
            ("Deadline (YYYY-MM-DD)", "deadline")
        ]
        entries = {}

        for row, (label, key) in enumerate(fields):
            ttk.Label(window, text=label + ":").grid(
                row=row, column=0, padx=12, pady=9, sticky="w"
            )
            entry = ttk.Entry(window, width=42)
            entry.grid(row=row, column=1, padx=12, pady=9, sticky="ew")
            entry.insert(0, internship.get(key) or "")
            entries[key] = entry

        def save_changes():
            updated = {
                key: entry.get().strip()
                for key, entry in entries.items()
            }
            valid, message = validate_internship(
                updated["title"],
                updated["description"],
                updated["stipend"],
                updated["deadline"],
                updated["location"],
                updated["duration"]
            )
            if not valid:
                messagebox.showerror("Validation Error", message, parent=window)
                return

            success = self.company.update_internship(
                internship_id,
                updated["title"],
                updated["description"],
                updated["location"],
                updated["stipend"],
                updated["duration"],
                updated["deadline"]
            )
            if success:
                messagebox.showinfo(
                    "Success", "Internship updated successfully!", parent=window
                )
                window.destroy()
                self.refresh_data()
            else:
                messagebox.showerror(
                    "Update Failed",
                    "Could not update this internship. Please try again.",
                    parent=window
                )

        ttk.Button(
            window, text="Save Changes", command=save_changes
        ).grid(row=len(fields), column=1, padx=12, pady=18, sticky="e")

    def refresh_data(self):
        internships = self.company.get_company_internships()
        applicants = self.company.get_applicants()

        self.internship_count.config(
            text=f"Total Internships: {len(internships)}"
        )

        self.applicant_count.config(
            text=f"Total Applicants: {len(applicants)}"
        )

        for item in self.internship_tree.get_children():
            self.internship_tree.delete(item)

        for internship in internships:
            self.internship_tree.insert(
                "",
                "end",
                values=(
                    internship["internship_id"],
                    internship["title"],
                    internship.get("location") or "",
                    internship.get("stipend") or "",
                    internship.get("duration") or "",
                    internship.get("deadline") or "",
                    internship.get("status") or "Pending"
                )
            )

        for item in self.applicant_tree.get_children():
            self.applicant_tree.delete(item)

        for applicant in applicants:
            self.applicant_tree.insert(
                "",
                "end",
                iid=str(applicant["application_id"]),
                values=(
                    applicant["application_id"],
                    applicant["student_name"],
                    applicant["student_email"],
                    applicant["internship_title"],
                    applicant["status"]
                )
            )

    def update_selected_applicant(self):
        selected = self.applicant_tree.selection()

        if not selected:
            messagebox.showwarning(
                "Warning",
                "Please select an applicant first."
            )
            return

        application_id = int(selected[0])
        new_status = self.status_var.get()

        success = self.company.update_application_status(
            application_id,
            new_status
        )

        if success:
            messagebox.showinfo(
                "Success",
                "Application status updated!"
            )
            self.refresh_data()
        else:
            messagebox.showerror(
                "Error",
                "Could not update application status."
            )


def run_dashboard(company):
    root = tk.Tk()
    CompanyDashboard(root, company)
    root.mainloop()

