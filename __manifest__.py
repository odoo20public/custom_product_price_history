{
    "name": "Sales & Purchase Price History",
    "version": "20.0.1.0.0",
    "category": "Sales/Purchase",
    "summary": "Track historical sales and purchase prices by product",
    "description": """
Product Sales & Purchase Price History
======================================
- Displays the latest confirmed previous unit price on sales and purchase order lines.
- Opens confirmed sales and purchase price history popups directly from order lines.
    """,
    "author": "Custom Development",
    "license": "LGPL-3",
    "depends": ["sale_management", "purchase"],
    "data": [
        "views/purchase_order_line.xml",
        "views/sale_order_line_views.xml",
    ],
    "installable": True,
    "application": False,
}