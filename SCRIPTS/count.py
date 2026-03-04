from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["jurisprudencia"]
collection = db["sentencias"]

total = collection.count_documents({})

print(f"Total de sentencias en la base de datos: {total}")