"""
AURA BOUTIQUE - Orders API Routes
GET /api/orders
POST /api/orders
PUT /api/orders/<id>/status
"""

import json
import random
from datetime import datetime
from flask import Blueprint, request, jsonify

try:
    from backend.database import get_db_connection
    from backend.models import row_to_dict
except ImportError:
    from database import get_db_connection  # type: ignore # noqa: E402
    from models import row_to_dict  # type: ignore # noqa: E402

orders_bp = Blueprint("orders", __name__)


@orders_bp.route("/api/orders", methods=["GET"])
def get_orders():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()

    orders = []
    for r in rows:
        o = row_to_dict(r)
        orders.append({
            "orderId": o["id"],
            "date": o["created_at"].split("T")[0] if "T" in o["created_at"] else o["created_at"],
            "customer": {
                "name": o["customer_name"],
                "email": o["customer_email"],
                "phone": o["customer_phone"],
                "address": o["customer_address"]
            },
            "items": o.get("items", []),
            "subtotal": o["subtotal"],
            "discount": o["discount"],
            "delivery": o["delivery"],
            "total": o["total"],
            "paymentMethod": o["payment_method"],
            "status": o["status"]
        })

    return jsonify({"success": True, "count": len(orders), "orders": orders})


@orders_bp.route("/api/orders", methods=["POST"])
def create_order():
    data = request.get_json() or {}
    customer_info = data.get("customer") or {}
    items = data.get("items") or []

    if not items:
        return jsonify({"success": False, "error": "Order must contain at least one item."}), 400

    order_id = data.get("orderId") or f"AURA-2026-{random.randint(10000, 99999)}"
    name = customer_info.get("name", "Boutique Patron")
    email = customer_info.get("email", "patron@example.com")
    phone = customer_info.get("phone", "+91 98765 43210")
    address = customer_info.get("address", "Bengaluru, Karnataka")

    subtotal = float(data.get("subtotal") or sum(it.get("price", 0) * it.get("quantity", 1) for it in items))
    discount = float(data.get("discount", 0))
    delivery = float(data.get("delivery", 0))
    total = float(data.get("total") or max(0, subtotal - discount + delivery))
    payment_method = data.get("paymentMethod", "UPI (Google Pay)")
    now_iso = datetime.now().isoformat()

    conn = get_db_connection()
    cursor = conn.cursor()

    # Find or associate customer
    cursor.execute("SELECT id FROM customers WHERE email = ?", (email,))
    cust_row = cursor.fetchone()
    if cust_row:
        customer_id = cust_row["id"]
        cursor.execute("""
            UPDATE customers 
            SET total_orders = total_orders + 1, total_spend = total_spend + ?
            WHERE id = ?
        """, (total, customer_id))
    else:
        customer_id = f"cust-{int(datetime.now().timestamp())}"
        cursor.execute("""
            INSERT INTO customers (
                id, name, email, phone, city, loyalty_tier, segment_id, segment_name,
                preferred_category, total_orders, total_spend, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            customer_id, name, email, phone, "Bengaluru", "Silver Member", 2, "Potential Customers",
            items[0].get("category", "sarees"), 1, total, now_iso
        ))

    # Insert Order
    cursor.execute("""
    INSERT INTO orders (
        id, customer_id, customer_name, customer_email, customer_phone,
        customer_address, items_json, subtotal, discount, delivery, total,
        payment_method, status, created_at
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        order_id, customer_id, name, email, phone,
        address, json.dumps(items), subtotal, discount, delivery, total,
        payment_method, "Processing", now_iso
    ))

    # Log 'purchase_completed' behavior event automatically
    for it in items:
        cursor.execute("""
        INSERT INTO events (
            session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            f"sess_{customer_id}", customer_id, "purchase_completed",
            it.get("id"), it.get("category", "sarees"),
            json.dumps({"order_id": order_id, "amount": total, "payment": payment_method}),
            "Web Checkout", now_iso
        ))

    conn.commit()
    conn.close()

    return jsonify({
        "success": True,
        "message": "Order created successfully",
        "order": {
            "orderId": order_id,
            "total": total,
            "customer": {"name": name, "email": email},
            "paymentMethod": payment_method,
            "status": "Processing"
        }
    }), 201


@orders_bp.route("/api/orders/<order_id>/status", methods=["PUT"])
def update_order_status(order_id):
    data = request.get_json() or {}
    new_status = data.get("status")
    if not new_status:
        return jsonify({"success": False, "error": "status is required"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE orders SET status = ? WHERE id = ?", (new_status, order_id))
    conn.commit()
    conn.close()

    return jsonify({"success": True, "message": f"Order {order_id} updated to {new_status}"})
