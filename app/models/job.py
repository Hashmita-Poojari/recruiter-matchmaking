class JobPost:
    def __init__(
        self,
        job_id,
        job_title,
        company,
        required_skills,
        description
    ):
        self.job_id = job_id
        self.job_title = job_title
        self.company = company
        self.required_skills = required_skills
        self.description = description