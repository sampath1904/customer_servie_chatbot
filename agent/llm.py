from langchain_groq import ChatGroq
from config import Config
import os

def get_llm():
    if not Config.GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY not found in environment variables.")
        
    return ChatGroq(
        temperature=0,
        model_name=Config.MODEL_NAME,
        groq_api_key=Config.GROQ_API_KEY
    )