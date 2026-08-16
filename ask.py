from src.retriever import retrieve

query="What is Constructor Injection?"

result=retrieve(query,top_k=3)

print("\n QUESTION :")
print(query)
print("\n RETRIEVED Results: ")
for i, document in enumerate(result["documents"][0]):
    print("\n"+"="*50)
    print(f"RESULT {i+1}")
    print("\n TEXT :")
    print(document)
    print("\n METADATA :")
    print(result["metadatas"][0][i])
    print("\n DISTANCE :")
    print(result["distances"][0][i])