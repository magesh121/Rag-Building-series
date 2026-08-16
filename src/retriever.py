from src.embeddings import create_embedding
from src.vector_store import collection


def retrieve(query,top_k=3):

    query_embedding=create_embedding(query)

    result=collection.query(query_embeddings=[query_embedding],n_results=top_k)

    return result