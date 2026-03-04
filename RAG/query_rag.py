import os
import numpy as np
from pymongo import MongoClient
from openai import OpenAI

# Mongo
client_mongo = MongoClient("mongodb://localhost:27017")
db = client_mongo["jurisprudencia"]
chunks_col = db["sentencias_chunks"]

# OpenAI
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def embed(text: str):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return np.array(response.data[0].embedding, dtype=np.float32)

def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))

def main():
    pregunta = input("Pregunta: ").strip()
    query_embedding = embed(pregunta)

    docs = list(chunks_col.find({}, {"_id": 0}))

    resultados = []

    for doc in docs:
        vector = np.array(doc["embedding"], dtype=np.float32)
        score = cosine(query_embedding, vector)
        resultados.append((score, doc))

    resultados.sort(key=lambda x: x[0], reverse=True)
    top = resultados[:5]

    print("\n🔎 TOP 5 resultados:\n")

    for score, doc in top:
        print(f"Score: {score:.4f}")
        print(f"Expediente: {doc['expediente']}")
        print(f"Chunk ID: {doc['chunk_id']}")
        print(doc["texto"][:500])
        print("PDF:", doc.get("source", {}).get("url_pdf"))
        print("-" * 80)

if __name__ == "__main__":
    main()