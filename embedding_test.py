import ollama
text="Hello, how are you? I am testing the embedding functionality of the Ollama API."

response=ollama.embed(model="nomic-embed-text",input=text)
embedding=response['embeddings'][0]
print("Embedding dimensions: ",len(embedding))
print("first 10 values:")
print(embedding[:10])