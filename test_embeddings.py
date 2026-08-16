from src.embeddings  import create_embedding

text="Java supports object-oriented programming."

vector=create_embedding(text)


print("vector Dimensions :",len(vector))

print("FIRST 10 VALUES :")
print(vector[:10])