from app.database.chroma_client import collection

results = collection.get()

print("Stored Student IDs:")
print(results["ids"])