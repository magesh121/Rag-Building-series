import ollama

MODEL_NAME="qwen2.5"

def generate_answer(question , context):


    prompt=f"""You are a helpful assistant. Answer the question using ONLY the information provided in the context below. If the answer 
                cannot be found in the context, say:
                "I don't know based on the provided documents." Do not use outside knowledge.
                CONTEXT:
                --------------------
                {context}
                --------------------
                QUESTION:
                {question}
                ANSWER:
"""

    response=ollama.generate(model=MODEL_NAME,prompt=prompt)
    return response["response"]
