from src.retriever import retrieve
from src.generator import generate_answer   

def ask(question,top_k=3):
    result=retrieve(question,top_k=top_k)
    documents=result["documents"][0]
    context="\n\n".join(documents)    
    answer=generate_answer(question,context)
    return answer

if __name__ == "__main__":
    question = input("Ask a question: ")

    answer = ask(question)

    print("\nANSWER:")
    print(answer)