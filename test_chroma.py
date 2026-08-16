import chromadb

client= chromadb.PersistentClient(path="data/chroma_db")

collection=client.get_or_create_collection(name="test_collections")

collection.add(
    ids=["chunk_1"],
    documents=[
        "Java supports object-oriented programming."
    ],
    metadatas=[
        {
            "source": "java_notes.pdf",
            "page": 1
        }
    ]
)

print("Number of documents:",collection.count())