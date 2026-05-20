# RAG Resume Chatbot

## Objective
Build a simple RAG chatbot that answers questions from resume PDF data.

## Tools Used
- Python
- Streamlit
- LangChain
- FAISS
- Groq LLM
- Sentence Transformers

## Workflow
1. Load resume PDF
2. Extract text
3. Split into chunks
4. Generate embeddings
5. Store embeddings in FAISS
6. Retrieve relevant chunks
7. Generate answer using Groq LLM

## Retrieval Strategy
Similarity search is used to retrieve relevant resume chunks from FAISS vector database.

## Sample Questions
- What are the candidate skills?
- Explain projects
- What is education background?

## Out-of-Context Handling
If answer is not present in resume, chatbot returns:
"Information not found in the resume."   