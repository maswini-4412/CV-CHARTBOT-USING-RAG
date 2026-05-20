from langchain_community.vectorstores import FAISS

def create_vector_store(chunks, embeddings):

    vector_db = FAISS.from_texts(chunks, embeddings)

    vector_db.save_local("faiss_index")

    return vector_db


def load_vector_store(embeddings):

    db = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return db 