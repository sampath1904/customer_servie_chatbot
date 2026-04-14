import sqlite3
import os
from datetime import datetime, timedelta

DB_NAME = "orders.db"

def initialize_db():
    
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            status TEXT,
            items TEXT,
            delivery_date TEXT
        )
    """)
    cursor.execute("SELECT count(*) FROM orders")
    if cursor.fetchone()[0] == 0:
        print("--- Inserting sample data ---")
        today = datetime.now()
        date_recent = (today - timedelta(days=10)).strftime("%Y-%m-%d")
        date_old = (today - timedelta(days=45)).strftime("%Y-%m-%d")
        sample_orders = [
            ("ORD-1001", "Delivered", "Wireless Headphones, USB-C Cable", date_old),
            ("ORD-1002", "Shipped", "Gaming Mouse", date_recent),
            ("ORD-1003", "Processing", "Mechanical Keyboard", "Pending"),
            ("ORD-1004", "Cancelled", "Gaming Monitor", "N/A")
        ]
        cursor.executemany("INSERT INTO orders VALUES (?, ?, ?, ?)", sample_orders)
        conn.commit()
    
    conn.close()

def get_order_details(order_id: str):
    """
    Queries the SQLite database for a specific order.
    Returns a dictionary or None.
    """
    try:
        conn = sqlite3.connect(DB_NAME)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM orders WHERE order_id = ?", (order_id.strip().upper(),))
        row = cursor.fetchone()
        
        conn.close()
        
        if row:
            return dict(row)
        return None
    except Exception as e:
        print(f"Database Error: {e}")
        return None
    
def update_order_status(order_id: str, new_status: str) -> bool:
    """
    Updates the status of an existing order in the database.
    Returns True if successful, False otherwise.
    """
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        
        cursor.execute(
            "UPDATE orders SET status = ? WHERE order_id = ?", 
            (new_status, order_id.strip().upper())
        )
        
        rows_affected = cursor.rowcount
        conn.commit()
        conn.close()
        
        return rows_affected > 0
    except Exception as e:
        print(f"Database Update Error: {e}")
        return False

def get_all_active_orders():
    """Fetches all orders and safely formats them as strings for the UI."""
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("SELECT order_id, status FROM orders")
        rows = cursor.fetchall()
        conn.close()
        if rows:
            return [f"{str(row[0])} - {str(row[1])}" for row in rows]
        return[]
        
    except Exception as e:
        print(f"UI Fetch Error: {e}")
        return[]
    
def create_new_order(order_id: str, items: str):
    """
    Inserts a new order into the database.
    """
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        
        today = datetime.now().strftime("%Y-%m-%d")
        
        cursor.execute(
            "INSERT INTO orders (order_id, status, items, delivery_date) VALUES (?, ?, ?, ?)",
            (order_id, "Processing", items, today)
        )
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"Database Insert Error: {e}")
        return False