from src.embeddings import create_embedding
from src.vector_store import add_chunk,collection

text = "Java supports object-oriented programming."

embedding=create_embedding(text)

add_chunk(
    chunk_id="JAVA_TEST_01",
    text=text,
    embedding= embedding,
    metadata={
        "source":"JAVA_NOTES.pdf",
        "page":1
    }
)

print("Chunk stored successfully!")

print(  "Total documents:",collection.count())