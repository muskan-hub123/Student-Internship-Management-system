class Company:
    """Store a company's profile, internships, and applicants."""

    def __init__(self, name="", email="", password=""):
        self.name = name.strip()
        self.email = email.strip()
        self.password = password
        self.internships = []
        self.applicants = []

    def register(self):
        """Validate required registration details."""
        if not self.name or not self.email or not self.password:
            print("Please provide company name, email, and password.")
            return False

        print(f"Company {self.name} registered successfully.")
        return True

    def login(self, email=None, password=None):
        """Check the supplied credentials, or the company's stored details."""
        email = self.email if email is None else email.strip()
        password = self.password if password is None else password

        if email == self.email and password == self.password and email and password:
            print(f"Company {self.name} logged in successfully.")
            return True

        print("Invalid email or password.")
        return False

    def update_profile(self, name=None, email=None):
        """Update the company name and/or email."""
        if name is not None and name.strip():
            self.name = name.strip()
        if email is not None and email.strip():
            self.email = email.strip()
        print("Company profile updated successfully.")

    def post_internship(self, title, description):
        """Add an internship to this company's in-memory list."""
        title = title.strip()
        description = description.strip()
        if not title or not description:
            print("Internship title and description are required.")
            return False

        self.internships.append(
            {
                "title": title,
                "description": description,
                "company": self.name,
            }
        )
        print(f"Internship '{title}' posted successfully.")
        return True

    def view_internships(self):
        """Print this company's internships."""
        if not self.internships:
            print("No internships posted yet.")
            return

        for internship in self.internships:
            print(internship)

    def view_applicants(self):
        """Print applicants associated with this company."""
        if not self.applicants:
            print("No applicants yet.")
            return

        for applicant in self.applicants:
            print(applicant)

    def update_application_status(self, applicant_email, status):
        """Accept or reject an applicant, finding them by email."""
        if status not in ("Accepted", "Rejected"):
            print("Status must be Accepted or Rejected.")
            return False

        for applicant in self.applicants:
            if applicant.get("email") == applicant_email:
                applicant["status"] = status
                print(f"Application {status.lower()}.")
                return True

        print("Applicant not found.")
        return False
