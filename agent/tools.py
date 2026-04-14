from langchain_core.tools import tool
from pydantic import BaseModel, Field
from agent.rag_chain import get_retriever
from utils.database import get_order_details, update_order_status, create_new_order
from datetime import datetime
import random

class PolicySearchInput(BaseModel):
    query: str = Field(description="A short, exact search term (e.g., 'Lifetime VIP Warranty' or 'restocking fee').")

@tool("search_return_policy", args_schema=PolicySearchInput)
def search_return_policy(query: str):
    """
    Retrieves information from the official Return Policy document.
    """
    try:
        retriever = get_retriever()
        docs = retriever.invoke(query)
        if not docs:
            return "No relevant policy information found."
        return "\n\n".join([doc.page_content for doc in docs])
    except Exception as e:
        return f"Error searching policy: {e}"

@tool
def check_order_status(order_id: str):
    """
    Retrieves order details (status, items, dates) for a given Order ID.
    """
    order = get_order_details(order_id)
    if order:
        return (f"Order Found:\n"
                f"- Status: {order['status']}\n"
                f"- Items: {order['items']}\n"
                f"- Delivery Date: {order['delivery_date']}")
    else:
        return f"Order {order_id} not found in the database. Please verify the ID."

@tool
def process_return(order_id: str):
    """
    Initiates a return if the order is within the 30-day return window.
    """
    order = get_order_details(order_id)
    
    if not order:
        return f"Cannot process return: Order {order_id} not found."
    
    try:
        delivery_date = datetime.strptime(order['delivery_date'], "%Y-%m-%d")
        today = datetime.now()
        days_since_delivery = (today - delivery_date).days
        
        if days_since_delivery > 30:
            return f"DENIED: Order {order_id} was delivered {days_since_delivery} days ago. Our policy only allows returns within 30 days."
    except ValueError:
        return "Could not determine delivery date for this order."
    
    if order['status'] == "Return Initiated":
        return f"Order {order_id} already has a return in progress."
    if order['status'] == "Cancelled":
        return f"Cannot return a cancelled order ({order_id})."
        
    success = update_order_status(order_id, "Return Initiated")
    
    if success:
        return f"SUCCESS: Order {order_id} status updated to 'Return Initiated'."
    else:
        return f"FAILED: Could not update order {order_id}. System error."

@tool
def place_new_order(item_name: str):
    """
    Places a new order for a specific item.
    Use this only when the user explicitly expresses intent to buy an item.
    """
    new_id = f"ORD-{random.randint(5000, 9999)}"
    success = create_new_order(new_id, item_name)
    if success:
        return f"SUCCESS: Order {new_id} for '{item_name}' has been placed successfully and is now Processing."
    else:
        return "FAILED: System error while placing order."

@tool
def cancel_order(order_id: str):
    """
    Cancels an existing order if it has not been shipped yet.
    """
    order = get_order_details(order_id)
    
    if not order:
        return f"Cannot cancel: Order {order_id} not found."
    
    # Business Logic: Cannot cancel Shipped or Delivered items
    if order['status'] in ["Shipped", "Delivered"]:
        return f"FAILED: Order {order_id} is already '{order['status']}' and cannot be cancelled."
    
    if order['status'] == "Cancelled":
        return f"Order {order_id} is already cancelled."
        
    # Perform the update
    success = update_order_status(order_id, "Cancelled")
    
    if success:
        return f"SUCCESS: Order {order_id} has been cancelled."
    else:
        return "FAILED: System error while cancelling order."

def get_tools():
    return[search_return_policy, check_order_status, process_return, place_new_order, cancel_order]