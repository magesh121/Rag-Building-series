from src.chunker import chunk_text

text="""Java is a high-level programming language.
Java supports object-oriented programming.
Object-oriented programming contains concepts
such as inheritance, polymorphism, abstraction,
and encapsulation.

Inheritance allows one class to acquire the
properties and methods of another class.

Polymorphism allows objects to take multiple forms."""


chunks=chunk_text(text,chunk_size=100,overlap_size= 20)
print("No of Chunks: ",len(chunks))


for i,chunk in  enumerate(chunks):
    print(f"\n -----CHUNK :{i+1}----- ")    
    print(chunk)
