from app.services.embedding_service import create_embedding

vector = create_embedding(
    "Python AWS SQL Developer"
)

print("Vector Length:", len(vector))
print("First 5 values:", vector[:5])