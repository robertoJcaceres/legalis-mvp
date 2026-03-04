import os
import json
import numpy as np
from pymongo import MongoClient
from openai import OpenAI

print("🚀 CHAT_RAG NUEVO EJECUTÁNDOSE")

# ==============================
# MongoDB
# ==============================

client_mongo = MongoClient("mongodb://localhost:27017")
db = client_mongo["jurisprudencia"]
chunks_col = db["sentencias_chunks"]

# ==============================
# OpenAI
# ==============================

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

# ==============================
# Embeddings
# ==============================

def embed(text: str):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return np.array(response.data[0].embedding, dtype=np.float32)

def cosine(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))

# ==============================
# Recuperación
# ==============================

def recuperar_chunks(pregunta):
    enriched_query = f"Consulta jurídica en materia tributaria sobre: {pregunta}"
    query_embedding = embed(enriched_query)

    docs = list(chunks_col.find({}, {"_id": 0}))

    resultados = []

    for doc in docs:
        vector = np.array(doc["embedding"], dtype=np.float32)
        score = cosine(query_embedding, vector)
        resultados.append((score, doc))

    # Ordenamos por score descendente
    resultados.sort(key=lambda x: x[0], reverse=True)

    # Nuevo: máximo un chunk por expediente
    seleccionados = []
    expedientes_vistos = set()

    for score, doc in resultados:
        exp = doc["expediente"]

        if exp not in expedientes_vistos:
            seleccionados.append((score, doc))
            expedientes_vistos.add(exp)

        if len(seleccionados) == 5:
            break

    return seleccionados

# ==============================
# Generación
# ==============================

def generar_respuesta(pregunta, chunks):

    contexto = ""

    for score, doc in chunks:
        contexto += f"\n[Expediente {doc['expediente']}]\n"
        contexto += doc["texto"] + "\n"

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        response_format={"type": "json_object"},
        messages=[
            {
                "role": "system",
                "content": """Eres un abogado especialista en jurisprudencia constitucional tributaria de Guatemala.

Debes responder EXCLUSIVAMENTE en formato JSON con esta estructura exacta:

{
  "criterio": "...",
  "fundamentacion": "...",
  "conclusion": "..."
}

INSTRUCCIONES:
1. Usa únicamente el contexto proporcionado.
2. No inventes normas ni precedentes.
3. Cita el número de expediente dentro del texto cuando corresponda.
4. No agregues ningún texto fuera del JSON.
"""
            },
            {
                "role": "user",
                "content": f"Contexto:\n{contexto}\n\nPregunta:\n{pregunta}"
            }
        ],
        temperature=0.2
    )

    raw = response.choices[0].message.content
    print("DEBUG RAW RESPONSE:", raw)

    data = json.loads(raw)

    formatted = f"""
I. Criterio jurisprudencial aplicable
{data['criterio']}

II. Fundamentación jurídica identificada en las sentencias
{data['fundamentacion']}

III. Conclusión clara y directa
{data['conclusion']}
"""

    return formatted

# ==============================
# Main
# ==============================

def main():
    print("Archivo ejecutado:", __file__)
    pregunta = input("Pregunta: ")

    chunks = recuperar_chunks(pregunta)

    print("\nGenerando respuesta...\n")

    respuesta = generar_respuesta(pregunta, chunks)

    print(respuesta)

if __name__ == "__main__":
    main()