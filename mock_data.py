"""
Mock databases for e-commerce customer support agent.
In production, replace with real database connections.
"""

# Orders Database (Mock)
ORDERS_DB = {
    "12345": {
        "order_id": "12345",
        "customer": "Rahul Sharma",
        "items": ["iPhone 15 Pro", "AirPods Pro"],
        "total": 135000,
        "status": "Out for Delivery",
        "delivery_date": "2026-01-05",
        "tracking_id": "TRK123456789"
    },
    "67890": {
        "order_id": "67890",
        "customer": "Priya Patel",
        "items": ["MacBook Pro 14-inch"],
        "total": 199000,
        "status": "Processing",
        "delivery_date": "2026-01-08",
        "tracking_id": "TRK987654321"
    },
    "11111": {
        "order_id": "11111",
        "customer": "Amit Kumar",
        "items": ["iPad Air", "Apple Pencil"],
        "total": 65000,
        "status": "Delivered",
        "delivery_date": "2025-12-28",
        "tracking_id": "TRK111222333"
    }
}

# Products Database (Mock)
PRODUCTS_DB = [
    {
        "name": "iPhone 15 Pro",
        "price": 129900,
        "category": "Smartphones",
        "stock": 15,
        "description": "Latest iPhone with A17 Pro chip"
    },
    {
        "name": "MacBook Pro 14-inch",
        "price": 199000,
        "category": "Laptops",
        "stock": 8,
        "description": "M3 Pro chip, 16GB RAM, 512GB SSD"
    },
    {
        "name": "AirPods Pro",
        "price": 24900,
        "category": "Audio",
        "stock": 25,
        "description": "Active Noise Cancellation"
    },
    {
        "name": "iPad Air",
        "price": 59900,
        "category": "Tablets",
        "stock": 12,
        "description": "10.9-inch display, M1 chip"
    },
    {
        "name": "Apple Watch Series 9",
        "price": 41900,
        "category": "Wearables",
        "stock": 20,
        "description": "Always-On Retina display"
    }
]

# FAQ Database (Mock)
FAQ_DB = [
    {
        "question": "return policy",
        "answer": "You can return any item within 30 days of purchase for a full refund. Items must be in original condition with all packaging and accessories.",
        "keywords": ["return", "refund", "exchange"]
    },
    {
        "question": "shipping policy",
        "answer": "We offer free shipping on orders over ₹50,000. Standard delivery takes 3-5 business days. Express delivery (1-2 days) available for ₹500.",
        "keywords": ["shipping", "delivery", "courier"]
    },
    {
        "question": "payment methods",
        "answer": "We accept credit cards, debit cards, UPI, net banking, and cash on delivery. EMI options available on orders above ₹30,000.",
        "keywords": ["payment", "pay", "emi", "card"]
    },
    {
        "question": "warranty",
        "answer": "All Apple products come with 1-year manufacturer warranty. Extended warranty (AppleCare+) available for purchase.",
        "keywords": ["warranty", "guarantee", "applecare"]
    }
]
