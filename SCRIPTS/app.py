import os
import json
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel
from pymongo import MongoClient
from openai import OpenAI

# ======================================
# CONFIG
# ======================================

app = FastAPI(title="LEGALIS API", version="1.0")

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
MONGODB_URI = os.environ.get("MONGODB_URI")

client_openai = OpenAI(api_key=OPENAI_API_KEY)
client_mongo = MongoClient(MONGODB_URI)
db = client_mongo["jurisprudencia"]
chunks_col = db["sentencias_chunks"]

# ======================================
# MODELS
# ======================================

class QuestionRequest(BaseModel):
    question: str

# ======================================
# EMBEDDINGS
# ======================================

def embed(text: str):
    response = client_openai.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return np.array(response.data[0].embedding, dtype=np.float32)

def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))

# ======================================
# RETRIEVAL
# ======================================

def retrieve_chunks(question: str, top_k: int = 5):
    query_embedding = embed(question)
    docs = list(chunks_col.find({}, {"_id": 0}))

    scored = []

    for doc in docs:
        vector = np.array(doc["embedding"], dtype=np.float32)
        score = cosine(query_embedding, vector)
        scored.append((score, doc))

    scored.sort(key=lambda x: x[0], reverse=True)

    selected = scored[:top_k]

    return selected

# ======================================
# GENERATION
# ======================================

def generate_answer(question: str, chunks):

    context = ""

    for score, doc in chunks:
        context += f"\n[Expediente {doc['expediente']}]\n"
        context += doc["texto"] + "\n"

    response = client_openai.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": """Eres un abogado especialista en jurisprudencia constitucional de Guatemala.

Responde EXCLUSIVAMENTE en JSON con esta estructura:

{
  "criterio": "...",
  "fundamentacion": "...",
  "conclusion": "..."
}

Usa únicamente el contexto proporcionado.
No inventes precedentes.
Cita los números de expediente cuando corresponda.
"""
            },
            {
                "role": "user",
                "content": f"Contexto:\n{context}\n\nPregunta:\n{question}"
            }
        ],
        temperature=0.2
    )

    return json.loads(response.choices[0].message.content)

# ======================================
# ROUTES
# ======================================

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask_question(payload: QuestionRequest):

    chunks = retrieve_chunks(payload.question)
    answer = generate_answer(payload.question, chunks)

    sources = []
    for score, doc in chunks:
        url = doc.get("url_pdf") or doc.get("source", {}).get("url_pdf")
        sources.append({
            "expediente": doc["expediente"],
            "score": round(score, 4),
            "url_pdf": url
        })

    return {
        "question": payload.question,
        "answer": answer,
        "sources": sources
    }