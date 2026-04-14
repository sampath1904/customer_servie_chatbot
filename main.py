import streamlit as st
from langchain_core.messages import HumanMessage
from agent.graph import app_graph
from config import Config
from utils.database import initialize_db, get_all_active_orders

if "db_initialized" not in st.session_state:
    initialize_db()
    st.session_state.db_initialized = True

st.set_page_config(page_title="Global Electronics Support", page_icon="🤖")
st.title("🤖 AI Support Agent")

# Sidebar
with st.sidebar:
    st.header("Debug / Info")
    st.info("System: SQLite Database Connected ✅")
    st.write("**Active Orders (Live DB):**")
    orders = get_all_active_orders()
    if orders:
        st.code("\n".join(orders))
    else:
        st.code("No orders found.")
    
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

if not Config.GROQ_API_KEY:
    st.error("⚠️ GROQ_API_KEY not found! Check your .env file.")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages=[]

# Display Chat
for msg in st.session_state.messages:
    if msg.type == "human":
        with st.chat_message("user"):
            st.markdown(msg.content)
    elif msg.type == "ai" and msg.content: # Skip tool calls that have no content
        with st.chat_message("assistant"):
            st.markdown(msg.content)
# Handle Input
if prompt := st.chat_input("Ask about returns, orders, or cancellations..."):
    # 1. Add User Message
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Generate Response
    with st.chat_message("assistant"):
        with st.spinner("Processing..."):
            try:
                # Invoke Graph
                result = app_graph.invoke(
                    {"messages": st.session_state.messages}
                )
                updated_messages = result["messages"]
                st.session_state.messages = updated_messages

                last_msg = updated_messages[-1]
                if last_msg.type == "tool" and len(updated_messages) > 1:
                    st.markdown(updated_messages[-2].content)
                else:
                    st.markdown(last_msg.content)
                    
            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
    st.rerun()