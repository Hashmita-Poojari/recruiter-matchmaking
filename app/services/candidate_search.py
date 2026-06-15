from app.database.chroma_client import collection
from app.services.embedding_service import create_embedding

def search_candidates(job_description, top_n=5):
    """
    Search for the most relevant students
    based on a job description.
    """

    job_embedding = create_embedding(job_description)

    results = collection.query(
        query_embeddings=[job_embedding],
        n_results=top_n
    )

    candidates = []

    for i in range(len(results["ids"][0])):
        student_id = results["ids"][0][i]
        distance = results["distances"][0][i]

        similarity = round((1 - distance) * 100, 2)

        candidates.append({
            "student_id": student_id,
            "similarity_score": similarity
        })

    return candidates