"""
Tool functions for e-commerce customer support agent.
Each tool performs a specific task (calculator, search, database queries, etc.)
"""

from duckduckgo_search import DDGS
from mock_data import ORDERS_DB, PRODUCTS_DB, FAQ_DB


def calculator_tool(operation: str, a: float, b: float) -> str:
    """
    Perform mathematical calculations.
    
    Args:
        operation: One of 'add', 'subtract', 'multiply', 'divide'
        a: First number
        b: Second number
    
    Returns:
        Result of the calculation
    """
    try:
        a = float(a)
        b = float(b)
        
        if operation.lower() in ['add', '+', 'plus']:
            result = a + b
        elif operation.lower() in ['subtract', '-', 'minus']:
            result = a - b
        elif operation.lower() in ['multiply', '*', 'times']:
            result = a * b
        elif operation.lower() in ['divide', '/', 'divided by']:
            if b == 0:
                return "Error: Cannot divide by zero"
            result = a / b
        else:
            return f"Error: Unknown operation '{operation}'"
        
        return f"Result: {result}"
    
    except Exception as e:
        return f"Error in calculation: {str(e)}"


def web_search_tool(query: str) -> str:
    """
    Search the web using DuckDuckGo.
    
    Args:
        query: Search query string
    
    Returns:
        Top search results
    """
    try:
        ddgs = DDGS()
        results = ddgs.text(query, max_results=3)
        
        if not results:
            return "No results found."
        
        output = "Search Results:\n\n"
        for i, result in enumerate(results, 1):
            output += f"{i}. {result['title']}\n"
            output += f"   {result['body']}\n"
            output += f"   URL: {result['href']}\n\n"
        
        return output
    
    except Exception as e:
        return f"Error searching web: {str(e)}"


def order_status_tool(order_id: str) -> str:
    """
    Check order status from database.
    
    Args:
        order_id: Order ID to look up
    
    Returns:
        Order details and status
    """
    try:
        order_id = str(order_id).strip()
        
        if order_id in ORDERS_DB:
            order = ORDERS_DB[order_id]
            
            items_str = ", ".join(order['items'])
            
            response = f"""Order #{order['order_id']} Status:

Customer: {order['customer']}
Items: {items_str}
Total: ₹{order['total']:,}
Status: {order['status']}
Expected Delivery: {order['delivery_date']}
Tracking ID: {order['tracking_id']}"""
            
            return response
        else:
            return f"Order #{order_id} not found in system. Please verify the order number."
    
    except Exception as e:
        return f"Error checking order: {str(e)}"


def product_search_tool(query: str) -> str:
    """
    Search for products in inventory.
    
    Args:
        query: Product name or keyword to search
    
    Returns:
        List of matching products with details
    """
    try:
        query = query.lower()
        matches = []
        
        # Search products
        for product in PRODUCTS_DB:
            if (query in product['name'].lower() or 
                query in product['category'].lower() or
                query in product['description'].lower()):
                matches.append(product)
        
        if not matches:
            return f"No products found matching '{query}'."
        
        # Format response
        response = f"Found {len(matches)} product(s):\n\n"
        for product in matches:
            stock_status = "In Stock" if product['stock'] > 0 else "Out of Stock"
            response += f"• {product['name']}\n"
            response += f"  Price: ₹{product['price']:,}\n"
            response += f"  Category: {product['category']}\n"
            response += f"  Stock: {product['stock']} units ({stock_status})\n"
            response += f"  {product['description']}\n\n"
        
        return response
    
    except Exception as e:
        return f"Error searching products: {str(e)}"


def faq_tool(query: str) -> str:
    """
    Search FAQ database for answers.
    
    Args:
        query: Question or keyword
    
    Returns:
        FAQ answer if found
    """
    try:
        query = query.lower()
        
        # Tier 1: Direct keyword match
        for faq in FAQ_DB:
            if any(keyword in query for keyword in faq['keywords']):
                return f"Answer: {faq['answer']}"
        
        # Tier 2: Question match
        for faq in FAQ_DB:
            if query in faq['question'] or faq['question'] in query:
                return f"Answer: {faq['answer']}"
        
        return "I couldn't find an answer to that question in our FAQ. Please contact customer support for assistance."
    
    except Exception as e:
        return f"Error searching FAQ: {str(e)}"
