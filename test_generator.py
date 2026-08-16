from src.generator import generate_answer

question ="What is RAG?"

context = """Retrieval-Augmented Generation, commonly called RAG,is a technique that combines information retrieval with a language model.  """
answer=generate_answer(question,context)
print("\n ANSWERS")
print(answer)