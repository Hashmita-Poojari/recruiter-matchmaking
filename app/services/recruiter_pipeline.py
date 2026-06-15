from app.services.embedding_service import create_embedding
from app.database.chroma_client import collection

from app.services.scoring_engine import (
    calculate_skill_match,
    calculate_final_score
)

from app.services.explanation_service import (
    generate_explanation
)


def run_recruiter_matching(
    job_description,
    top_k=5
):

    job_embedding = create_embedding(
        job_description
    )

    results = collection.query(
        query_embeddings=[job_embedding],
        n_results=top_k
    )

    matches = []

    required_skills = [
        "python",
        "aws",
        "sql"
    ]

    for i in range(
        len(results["ids"][0])
    ):

        metadata = results["metadatas"][0][i]

        student_skills = (
            metadata["skills"]
            .lower()
            .split(",")
        )

        skill_score, matched, missing = (
            calculate_skill_match(
                student_skills,
                required_skills
            )
        )

        similarity_score = (
            100 -
            results["distances"][0][i] * 100
        )

        portfolio_score = (
            metadata["portfolio_score"]
        )

        final_score = (
            calculate_final_score(
                skill_score,
                portfolio_score,
                similarity_score
            )
        )

        explanation = (
            generate_explanation(
                matched,
                missing,
                portfolio_score
            )
        )

        matches.append({
            "student_name":
                metadata["name"],

            "final_score":
                final_score,

            "matched_skills":
                matched,

            "missing_skills":
                missing,

            "explanation":
                explanation
        })

    return matches