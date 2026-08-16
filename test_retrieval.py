from src.retriever import retrieve

query="What is my favorite food?"

result=retrieve(query,top_k=3)

print("reterived Docs : ")
# for i , doc in enumerate(result["documents"][0]):
#     print("\n "+"="*50)
#     print(f"Result {i+1}")
#     print("Text : ")
#     print(doc)

print("\n Docs")
print(result["documents"])
print("\n meta data")
print(result["metadatas"])
print("\n distance")
print(result["distances"])