from app.database.chroma_client import collection
from app.services.embedding_service import create_embedding

student_text = """
Name: Rahul
Skills: Python, AWS, SQL
Projects: Cloud Monitoring System
"""

embedding = create_embedding(student_text)

collection.add(
    ids=["student_1"],
    documents=[student_text],
    embeddings=[embedding]
)

print("Student stored successfully!")