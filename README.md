# RAG Building Series

A from-scratch journey to understand and build Retrieval-Augmented Generation (RAG) systems.

## Current Stage

### Basic RAG

The current implementation supports:

- PDF document loading
- Text extraction using PyMuPDF
- Recursive text chunking
- Text embeddings using `nomic-embed-text`
- Vector storage using ChromaDB
- Semantic retrieval
- Local LLM generation using Qwen 2.5 through Ollama

## Architecture

PDF
↓
Document Loader
↓
Text Chunking
↓
Embeddings
↓
ChromaDB
↓
Semantic Retrieval
↓
Context Construction
↓
Qwen 2.5
↓
Answer

## Tech Stack

- Python
- PyMuPDF
- ChromaDB
- Ollama
- Qwen 2.5
- nomic-embed-text

## ⚙️ Setup

### 1. Install Python dependencies

```bash
pip install -r requirements.txt
```
2. Install Ollama models
```bash
ollama pull qwen2.5
ollama pull nomic-embed-text
```
4. Add your documents

Place your PDF files inside:

data/documents/

4. Run ingestion
```bash
python ingest.py
```
5. Ask questions
```bash
python rag.py
```

## Project Structure

```text
rag-building-series/
│
├── data/
│   ├── chroma_db/
│   └── documents/
│
├── src/
│   ├── loader.py
│   ├── recursive_chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── generator.py
│
├── ingest.py
├── rag.py
├── test_loader.py
├── test_generator.py
├── evaluation.py
├── requirements.txt
├── .gitignore
└── README.md
