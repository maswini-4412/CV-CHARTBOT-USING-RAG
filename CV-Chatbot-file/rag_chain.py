from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

def create_chain():

    llm = ChatGroq(
        model_name="llama-3.3-70b-versatile"
    )

    return llm 