This project develops an AI-powered customer support agent for Global Electronics Co. using an Agentic Workflow architecture.
The system is built with LangGraph and powered by the Llama-3.3-70b model through Groq’s high-speed inference engine.
It supports dynamic, order-specific customer interactions beyond traditional rule-based chatbots.
A Human-in-the-Loop (HITL) mechanism ensures sensitive actions like returns and cancellations require human approval.
The agent uses Retrieval-Augmented Generation (RAG) with FAISS semantic search for accurate policy-based responses.
A persistent SQLite database enables secure CRUD operations on customer orders and records.
Security features include parameterized SQL queries to prevent SQL injection attacks.
The architecture follows a modular and scalable design suitable for multiple customer support channels.
The system reliably enforces business rules such as the 30-day return policy while maintaining natural conversations.
This solution improves operational efficiency, reduces Average Handling Time (AHT), and enhances customer support reliability.
