"""
AURA BOUTIQUE - Customers API Routes
GET /api/customers
GET /api/customers/<id> (enriched with profile insights, segment, and recommendations)
"""

from flask import Blueprint, jsonify

try:
    from backend.database import get_db_connection
    from backend.models import row_to_dict
    from backend.services.recommendation_service import get_recommendations_for_customer
except ImportError:
    from database import get_db_connection  # type: ignore # noqa: E402
    from models import row_to_dict  # type: ignore # noqa: E402
    from services.recommendation_service import get_recommendations_for_customer  # type: ignore # noqa: E402

customers_bp = Blueprint("customers", __name__)


@customers_bp.route("/api/customers", methods=["GET"])
def get_customers():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.*, 
               (SELECT COUNT(*) FROM orders o WHERE o.customer_id = c.id) as order_count_calc,
               (SELECT SUM(total) FROM orders o WHERE o.customer_id = c.id) as total_spent_calc,
               (SELECT MAX(created_at) FROM orders o WHERE o.customer_id = c.id) as last_order_date
        FROM customers c
        ORDER BY c.total_spend DESC
    """)
    rows = cursor.fetchall()
    conn.close()

    customers = []
    for r in rows:
        c = dict(r)
        total_orders = c["total_orders"] or c["order_count_calc"] or 0
        total_spend = c["total_spend"] or c["total_spent_calc"] or 0.0
        aov = round(total_spend / total_orders, 2) if total_orders > 0 else 0.0

        customers.append({
            "id": c["id"],
            "name": c["name"],
            "email": c["email"],
            "phone": c["phone"],
            "city": c["city"],
            "loyaltyTier": c["loyalty_tier"],
            "segmentId": c["segment_id"],
            "segmentName": c["segment_name"] or "Potential Customers",
            "preferredCategory": c["preferred_category"],
            "totalOrders": total_orders,
            "totalSpend": total_spend,
            "formattedSpend": f"₹{int(total_spend):,}",
            "averageOrderValue": f"₹{int(aov):,}",
            "lastPurchase": c["last_order_date"] or "Recent Visitor"
        })

    return jsonify({"success": True, "count": len(customers), "customers": customers})


@customers_bp.route("/api/customers/<customer_id>", methods=["GET"])
def get_customer_detail(customer_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM customers WHERE id = ?", (customer_id,))
    c_row = cursor.fetchone()
    if not c_row:
        conn.close()
        return jsonify({"success": False, "error": "Customer not found"}), 404

    customer = dict(c_row)

    # Customer orders
    cursor.execute("SELECT * FROM orders WHERE customer_id = ? ORDER BY created_at DESC", (customer_id,))
    orders = [row_to_dict(o) for o in cursor.fetchall()]

    # Customer behavior event counts
    cursor.execute("""
        SELECT event_type, COUNT(*) as count
        FROM events
        WHERE customer_id = ?
        GROUP BY event_type
    """, (customer_id,))
    event_counts = {r["event_type"]: r["count"] for r in cursor.fetchall()}

    # Segment strategy
    cursor.execute("SELECT * FROM segments_metadata WHERE cluster_id = ?", (customer.get("segment_id", 0),))
    seg_meta = cursor.fetchone()
    conn.close()

    # Get personalized recommendations for this customer
    recs = get_recommendations_for_customer(customer_id=customer_id, limit=3)
    rec_products = [
        {
            "id": r["product"]["id"],
            "name": r["product"]["name"],
            "price": r["product"]["price"],
            "image": r["product"]["images"][0] if r["product"].get("images") else "",
            "reason": r["primaryReason"]
        } for r in recs
    ]

    total_orders = customer["total_orders"] or len(orders)
    total_spend = customer["total_spend"] or sum(o["total"] for o in orders)
    aov = round(total_spend / total_orders, 2) if total_orders > 0 else 0.0

    strategy_text = seg_meta["recommended_strategy"] if seg_meta else "Engage with personalized seasonal arrivals."
    channel_text = seg_meta["recommended_channel"] if seg_meta else "Instagram & WhatsApp"

    return jsonify({
        "success": True,
        "customer": {
            "id": customer["id"],
            "name": customer["name"],
            "email": customer["email"],
            "phone": customer["phone"],
            "city": customer["city"],
            "loyaltyTier": customer["loyalty_tier"],
            "segmentId": customer["segment_id"],
            "segmentName": customer["segment_name"] or "Potential Customers",
            "preferredCategory": customer["preferred_category"],
            "totalOrders": total_orders,
            "totalSpend": total_spend,
            "formattedSpend": f"₹{int(total_spend):,}",
            "averageOrderValue": f"₹{int(aov):,}",
            "orders": orders,
            "eventActivity": event_counts,
            "recommendedStrategy": strategy_text,
            "preferredChannel": channel_text,
            "recommendedProducts": rec_products
        }
    })
