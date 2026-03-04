import os
from pymongo import MongoClient
from openai import OpenAI

from RAG.text_utils import limpiar_texto, chunk_text

# Mongo
client_mongo = MongoClient("mongodb://localhost:27017")
db = client_mongo["jurisprudencia"]
sentencias = db["sentencias"]
chunks_col = db["sentencias_chunks"]

# OpenAI
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def embed(text: str):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding

def main():
    total = sentencias.count_documents({})
    print(f"Sentencias en base: {total}")

    inserted = 0

    for doc in sentencias.find({}, {"_id": 0}):
        expediente = doc.get("expediente")
        texto = doc.get("texto_completo", "")

        if not expediente or not texto:
            continue

        texto = limpiar_texto(texto)

        chunks = chunk_text(texto, chunk_chars=1200, overlap=200)
        print(f"{expediente}: {len(chunks)} chunks")

        for i, chunk in enumerate(chunks):
            embedding = embed(chunk)

            chunks_col.update_one(
                {"expediente": expediente, "chunk_id": i},
                {"$set": {
                    "expediente": expediente,
                    "chunk_id": i,
                    "texto": chunk,
                    "embedding": embedding,
                    "url_pdf": doc.get("source", {}).get("url_pdf"),
                    "source": doc.get("source", {})
                }},
                upsert=True
            )
            inserted += 1

    print(f"Chunks guardados: {inserted}")
    print("✅ Indexación terminada")

if __name__ == "__main__":
    main()