import ollama 
import math

sentences=["Java is an object-oriented programming language.",
    "Java supports object-oriented programming.",
    "I love eating pizza with my friends."
    ]

embeddings=[]
for sentence in sentences:
    response=ollama.embed(model="nomic-embed-text",input=sentence)
    # print(response)


    # this embeddings is the value from the response of nomic-embed-text model we shouldn't change it 
    #but the variable name can be which is in outside
    embeddings.append(response['embeddings'][0])

def cosine_similarity(vec1, vec2):
    dot_product=sum(a*b for a,b in zip(vec1,vec2))
    magnitude_a=math.sqrt(sum(a*a for a in vec1))
    magnitude_b=math.sqrt(sum(b*b for b in vec2))
    return dot_product/(magnitude_a*magnitude_b)

similarity_1=cosine_similarity(embeddings[0],embeddings[1])
similarity_2=cosine_similarity(embeddings[0],embeddings[2])

print("Similarity between a and b is :",similarity_1)
print("Similarity between a and c is :",similarity_2)