import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from config import Config

def get_retriever():
    if not os.path.exists(Config.PDF_PATH):
        raise FileNotFoundError(f"PDF not found at {Config.PDF_PATH}")

    # Check if index exists
    if os.path.exists(Config.FAISS_INDEX_PATH):
        embeddings = HuggingFaceEmbeddings(model_name=Config.EMBEDDING_MODEL)
        vector_store = FAISS.load_local(
            Config.FAISS_INDEX_PATH, 
            embeddings,
            allow_dangerous_deserialization=True # Trusted local source
        )
        return vector_store.as_retriever()

    # Create index
    loader = PyPDFLoader(Config.PDF_PATH)
    docs = loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(docs)
    
    embeddings = HuggingFaceEmbeddings(model_name=Config.EMBEDDING_MODEL)
    vector_store = FAISS.from_documents(splits, embeddings)
    
    # Save index
    os.makedirs(os.path.dirname(Config.FAISS_INDEX_PATH), exist_ok=True)
    vector_store.save_local(Config.FAISS_INDEX_PATH)
    
    return vector_store.as_retriever()