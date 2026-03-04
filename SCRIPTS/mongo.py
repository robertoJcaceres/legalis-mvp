from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["jurisprudencia"]
collection = db["sentencias"]

print("Total:", collection.count_documents({}))

print("\nPor sentido:")
pipeline = [
    {"$group": {"_id": "$sentido", "total": {"$sum": 1}}}
]

for doc in collection.aggregate(pipeline):
    print(doc)