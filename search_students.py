from app.database.chroma_client import collection
from app.services.embedding_service import create_embedding

job_description = """
Python Developer Intern
Skills: Python, AWS, SQL
"""

job_embedding = create_embedding(job_description)

results = collection.query(
    query_embeddings=[job_embedding],
    n_results=4
)

print("\nTop Matches:\n")

for i, student_id in enumerate(results["ids"][0]):
    distance = results["distances"][0][i]

    similarity = round((1 - distance) * 100, 2)

    print(f"Rank {i+1}")
    print("Student:", student_id)
    print("Similarity:", similarity, "%")
    print("-" * 30)