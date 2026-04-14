from agent.rag_chain import get_retriever

try:
    print("Loading retriever...")
    retriever = get_retriever()
    print("Retriever loaded.")
    
    query = "return policy"
    print(f"Querying: {query}")
    docs = retriever.invoke(query)
    
    print(f"Found {len(docs)} documents.")
    for i, doc in enumerate(docs):
        print(f"Doc {i}: {doc.page_content[:100]}...")

except Exception as e:
    print(f"Error: {e}")