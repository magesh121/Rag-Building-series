from src.loader import load_pdf

file_path="data/documents/Constructor and Setter Injection.pdf"

pages=load_pdf(file_path)

print("No of pages: ",len(pages))

for page in pages[:2]:
    print("\n"+"="*50)
    print("sources :",page["metadata"]["source"])
    print("page :",page["metadata"]["page"])

    print("\n Text:")
    print(page["text"][:500])
