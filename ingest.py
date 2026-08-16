from src.loader import load_pdf
from src.recursive_chunker import recursive_split
from src.embeddings import create_embedding
from src.vector_store import add_chunk,get_collection_count

FILE_PATH="data/documents/Constructor and Setter Injection.pdf"

def inget_doc(file_path):
    print("========= LOADING DOCUMENT ==========")
    pages=load_pdf(file_path)
    print("Pages Loaded :",len(pages))
    tot_chunks=0
    for page in pages:
        page_text=page["text"]
        chunks=recursive_split(page_text,chunk_size=500,overlap_size=100)
        print(f"Page { page ['metadata']['page']} : " f"{ len(chunks)} chunks ")
        for chunk_index , chunk in enumerate(chunks):
            embedding=create_embedding(chunk)
            chunk_id=(f"page_" f"{page['metadata']['page']}_" f"chunk_" f"{chunk_index}")
            metadata={"source" : page["metadata"]["source"],
                      "page" : page["metadata"]["page"],
                      "chunk_id" : chunk_id
                      }
            add_chunk(chunk_id=chunk_id,text=chunk,embedding=embedding,metadata=metadata)
            tot_chunks+=1
    print("\n Ingestion Completed ! ")
    print("Chunks added : ",tot_chunks)
    print("Total Stored : ",get_collection_count())

if __name__=="__main__":
    inget_doc(FILE_PATH) 