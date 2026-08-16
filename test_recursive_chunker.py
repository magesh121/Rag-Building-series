from src.recursive_chunker import recursive_split   

text = """
Java is a high-level programming language.

Java supports object-oriented programming.

Object-oriented programming contains concepts
such as inheritance, polymorphism, abstraction,
and encapsulation.

Inheritance allows one class to acquire the
properties and methods of another class.

Polymorphism allows objects to take multiple forms.
"""

chunks=recursive_split(text,chunk_size=150,overlap_size=30)

print("Number of Chunks :", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\n {'='*20}")
    print(f"CHUNK ====>  {i+1}")
    print(f"\n {'='*20}")
    print(chunk)