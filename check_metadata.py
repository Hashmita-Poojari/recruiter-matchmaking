from app.database.chroma_client import collection

results = collection.get()

for meta in results["metadatas"]:
    print(meta)