from app.database.chroma_client import collection
from app.services.embedding_service import create_embedding

students = [
    {
        "id": "student_1",
        "name": "Rahul",
        "skills": "Python,AWS,SQL",
        "portfolio_score": 85,
        "project": "Cloud Monitoring System"
    },
    {
        "id": "student_2",
        "name": "Priya",
        "skills": "Python,Machine Learning,SQL",
        "portfolio_score": 90,
        "project": "AI Chatbot"
    },
    {
        "id": "student_3",
        "name": "Amit",
        "skills": "Java,Spring Boot,MySQL",
        "portfolio_score": 75,
        "project": "E-Commerce Platform"
    },
    {
        "id": "student_4",
        "name": "Sneha",
        "skills": "Python,AWS,DevOps",
        "portfolio_score": 88,
        "project": "Cloud Dashboard"
    }
]

for student in students:

    text = f"""
    Name: {student['name']}
    Skills: {student['skills']}
    Project: {student['project']}
    """

    embedding = create_embedding(text)

    collection.upsert(
        ids=[student["id"]],
        documents=[text],
        embeddings=[embedding],
        metadatas=[
            {
                "name": student["name"],
                "skills": student["skills"],
                "portfolio_score": student["portfolio_score"],
                "project": student["project"]
            }
        ]
    )

print("Students stored successfully!")