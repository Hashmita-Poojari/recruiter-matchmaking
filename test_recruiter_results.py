from app.services.recruiter_pipeline import (
    run_recruiter_matching
)

results = run_recruiter_matching(
    "Python AWS SQL Developer",
    top_k=5
)

for result in results:

    print("\n================")

    print(
        "Student:",
        result["student_name"]
    )

    print(
        "Final Score:",
        result["final_score"]
    )

    print(
        "Matched Skills:",
        result["matched_skills"]
    )

    print(
        "Missing Skills:",
        result["missing_skills"]
    )

    print(
        "Explanation:",
        result["explanation"]
    )