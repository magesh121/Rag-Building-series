import chromadb 


DB_PATH="data/chroma_db"

client= chromadb.PersistentClient(path=DB_PATH)

collection=client.get_or_create_collection(name="personal_docs")

def add_chunk(  chunk_id , text , embedding , metadata  ):
    collection.add(ids=[chunk_id],  
                   documents=[text],
                   embeddings=[embedding],
                   metadatas=[metadata]
                   )

def get_collection_count():
    return collection.count()
    
