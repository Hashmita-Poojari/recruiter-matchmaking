from app.services.candidate_search import search_candidates

job_description = """
Python Developer Intern
Skills: Python, AWS, SQL
"""

results = search_candidates(
    job_description,
    top_n=5
)

print("\nTop Candidates:\n")

for rank, candidate in enumerate(results, start=1):
    print(
        f"{rank}. "
        f"{candidate['student_id']} "
        f"({candidate['similarity_score']}%)"
    )