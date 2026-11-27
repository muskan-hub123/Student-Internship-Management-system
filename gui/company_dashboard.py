import sys
from pathlib import Path
import tkinter as tk
from tkinter import messagebox, ttk

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from models.company import Company


class CompanyDashboard:
    def __init__(self, root, company):
        self.root = root
        self.company = company

        self.root.title(f"Company Dashboard - {company.name}")
        self.root.geometry("900x620")
        self.root.minsize(720, 500)

        page = ttk.Frame(root, padding=18)
        page.pack(fill="both", expand=True)

        header = ttk.Frame(page)
        header.pack(fill="x", pady=(0, 16))
        ttk.Label(
            header,
            text=f"Welcome, {company.name}",
            font=("TkDefaultFont", 18, "bold"),
        ).pack(anchor="w")
        ttk.Label(header, text=company.email).pack(anchor="w", pady=(4, 0))

        self.tabs = ttk.Notebook(page)
        self.tabs.pack(fill="both", expand=True)
        self._build_overview_tab()
        self._build_internships_tab()
        self._build_applicants_tab()
        self.refresh_data()

    def _build_overview_tab(self):
        tab = ttk.Frame(self.tabs, padding=18)
        self.tabs.add(tab, text="Overview")

        ttk.Label(
            tab, text="Company overview", font=("TkDefaultFont", 14, "bold")
        ).pack(anchor="w", pady=(0, 12))
        self.internship_count = ttk.Label(tab)
        self.internship_count.pack(anchor="w", pady=4)
        self.applicant_count = ttk.Label(tab)
        self.applicant_count.pack(anchor="w", pady=4)
        ttk.Button(tab, text="Refresh", command=self.refresh_data).pack(
            anchor="w", pady=(14, 0)
        )

    def _build_internships_tab(self):
        tab = ttk.Frame(self.tabs, padding=12)
        self.tabs.add(tab, text="Internships")

        form = ttk.LabelFrame(tab, text="Post an internship", padding=10)
        form.pack(fill="x", pady=(0, 12))
        form.columnconfigure(1, weight=1)

        ttk.Label(form, text="Title").grid(row=0, column=0, sticky="w", padx=(0, 8))
        self.title_entry = ttk.Entry(form)
        self.title_entry.grid(row=0, column=1, sticky="ew", pady=4)

        ttk.Label(form, text="Description").grid(
            row=1, column=0, sticky="nw", padx=(0, 8), pady=4
        )
        self.description_text = tk.Text(form, height=4, wrap="word")
        self.description_text.grid(row=1, column=1, sticky="ew", pady=4)

        ttk.Button(form, text="Post internship", command=self.post_internship).grid(
            row=2, column=1, sticky="e", pady=(8, 0)
        )

        listing = ttk.LabelFrame(tab, text="Posted internships", padding=8)
        listing.pack(fill="both", expand=True)
        self.internship_tree = ttk.Treeview(
            listing, columns=("title", "description"), show="headings"
        )
        self.internship_tree.heading("title", text="Title")
        self.internship_tree.heading("description", text="Description")
        self.internship_tree.column("title", width=200, anchor="w")
        self.internship_tree.column("description", width=500, anchor="w")
        self.internship_tree.pack(fill="both", expand=True)

    def _build_applicants_tab(self):
        tab = ttk.Frame(self.tabs, padding=12)
        self.tabs.add(tab, text="Applicants")

        self.applicant_tree = ttk.Treeview(
            tab, columns=("name", "email", "status"), show="headings"
        )
        for column, heading, width in (
            ("name", "Applicant", 180),
            ("email", "Email", 300),
            ("status", "Status", 140),
        ):
            self.applicant_tree.heading(column, text=heading)
            self.applicant_tree.column(column, width=width, anchor="w")
        self.applicant_tree.pack(fill="both", expand=True)

        actions = ttk.Frame(tab)
        actions.pack(fill="x", pady=(10, 0))
        ttk.Button(
            actions,
            text="Accept selected",
            command=lambda: self.update_selected_applicant("Accepted"),
        ).pack(side="left", padx=(0, 8))
        ttk.Button(
            actions,
            text="Reject selected",
            command=lambda: self.update_selected_applicant("Rejected"),
        ).pack(side="left")

    def post_internship(self):
        title = self.title_entry.get().strip()
        description = self.description_text.get("1.0", "end").strip()
        if not title or not description:
            messagebox.showerror(
                "Missing information",
                "Enter both an internship title and description.",
                parent=self.root,
            )
            return

        if not self.company.post_internship(title, description):
            messagebox.showerror(
                "Could not post internship",
                "Check that the title and description are not empty.",
                parent=self.root,
            )
            return

        self.title_entry.delete(0, tk.END)
        self.description_text.delete("1.0", tk.END)
        self.refresh_data()
        self.tabs.select(1)

    def update_selected_applicant(self, status):
        selection = self.applicant_tree.selection()
        if not selection:
            messagebox.showwarning(
                "No applicant selected",
                "Select an applicant first.",
                parent=self.root,
            )
            return

        values = self.applicant_tree.item(selection[0], "values")
        email = values[1]
        if not email:
            messagebox.showerror(
                "Missing email",
                "This applicant has no email address, so their status cannot be updated.",
                parent=self.root,
            )
            return

        if self.company.update_application_status(email, status):
            self.refresh_data()
        else:
            messagebox.showerror(
                "Could not update application",
                "The applicant was not found or the status is invalid.",
                parent=self.root,
            )

    def refresh_data(self):
        self.internship_count.configure(
            text=f"Internships posted: {len(self.company.internships)}"
        )
        self.applicant_count.configure(
            text=f"Applicants: {len(self.company.applicants)}"
        )

        for item in self.internship_tree.get_children():
            self.internship_tree.delete(item)
        for internship in self.company.internships:
            self.internship_tree.insert(
                "",
                "end",
                values=(
                    internship.get("title", ""),
                    internship.get("description", ""),
                ),
            )

        for item in self.applicant_tree.get_children():
            self.applicant_tree.delete(item)
        for applicant in self.company.applicants:
            self.applicant_tree.insert(
                "",
                "end",
                values=(
                    applicant.get("name", ""),
                    applicant.get("email", ""),
                    applicant.get("status", "Pending"),
                ),
            )


def run_dashboard(company):
    root = tk.Tk()
    CompanyDashboard(root, company)
    root.mainloop()


def main():
    demo_company = Company(name="Your Company", email="company@example.com")
    run_dashboard(demo_company)


if __name__ == "__main__":
    main()
