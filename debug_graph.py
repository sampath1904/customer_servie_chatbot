from agent.graph import app_graph
from langchain_core.messages import HumanMessage

print("Invoking graph...")
try:
    result = app_graph.invoke(
        {"messages": [HumanMessage(content="What is your return policy?")]},
        config={"recursion_limit": 5}
    )
    print("Final Result:", result["messages"][-1].content)
except Exception as e:
    print("Graph Failed:", e)