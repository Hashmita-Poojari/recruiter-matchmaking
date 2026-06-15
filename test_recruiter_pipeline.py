from app.services.recruiter_pipeline import run_recruiter_matching

job_description = """
Python Developer Intern

Required Skills:
Python
AWS
SQL
"""

results = run_recruiter_matching(
    job_description,
    top_k=5
)

print("\nRecruiter Results\n")

for rank, candidate in enumerate(results, start=1):

    print(
        f"{rank}. "
        f"{candidate['student_id']} "
        f"({candidate['similarity_score']}%)"
    )