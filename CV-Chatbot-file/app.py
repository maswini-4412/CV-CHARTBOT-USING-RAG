import streamlit as st

from pdf_loader import load_pdf
from text_splitter import split_text
from embeddings import load_embeddings
from vector_store import create_vector_store, load_vector_store
from rag_chain import create_chain

# Streamlit title
st.title("RAG Resume Chatbot")

# Load PDF text
pdf_text = load_pdf("resume.pdf")

# Split text into chunks
chunks = split_text(pdf_text)

# Load embeddings model
embeddings = load_embeddings()

# Create vector database
create_vector_store(chunks, embeddings)

# Load vector database
db = load_vector_store(embeddings)

# Load Groq model
chain = create_chain()

# User input
query = st.text_input("Ask question from resume")

if query:

    # Retrieve relevant chunks
    docs = db.similarity_search(query)

    # Combine retrieved text
    context = "\n".join([doc.page_content for doc in docs])

    prompt = f"""
    You are a resume chatbot.

    Answer only from the given resume context.

    If the answer is not available in the context, say:
    "Information not found in the resume." 

    Context:
    {context}

    Question:
    {query} 
    """

    # Generate response
    response = chain.invoke(prompt)

    # Display answer
    st.write(response.content)


    