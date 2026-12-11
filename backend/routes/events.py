"""
AURA BOUTIQUE - Customer Events Tracking API
POST /api/events (tracks visitor and shopper actions)
GET  /api/events (retrieves recent behavior feed)
"""

import json
from datetime import datetime
from flask import Blueprint, request, jsonify

try:
    from backend.database import get_db_connection
    from backend.models import row_to_dict
except ImportError:
    from database import get_db_connection  # type: ignore # noqa: E402
    from models import row_to_dict  # type: ignore # noqa: E402

events_bp = Blueprint("events", __name__)


@events_bp.route("/api/events", methods=["POST"])
def record_event():
    data = request.get_json() or {}
    event_type = data.get("event_type")
    if not event_type:
        return jsonify({"success": False, "error": "event_type is required"}), 400

    session_id = data.get("session_id")
    customer_id = data.get("customer_id")
    product_id = data.get("product_id")
    category = data.get("category")
    metadata = data.get("metadata", {})
    device = data.get("device", "Desktop")
    timestamp = data.get("timestamp") or datetime.now().isoformat()

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO events (
        session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        session_id, customer_id, event_type, product_id, category,
        json.dumps(metadata), device, timestamp
    ))
    conn.commit()
    event_id = cursor.lastrowid
    conn.close()

    return jsonify({"success": True, "event_id": event_id, "message": f"Event '{event_type}' logged."}), 201


@events_bp.route("/api/events", methods=["GET"])
def get_recent_events():
    limit = int(request.args.get("limit", 50))
    event_type = request.args.get("event_type")

    conn = get_db_connection()
    cursor = conn.cursor()

    if event_type:
        cursor.execute("SELECT * FROM events WHERE event_type = ? ORDER BY id DESC LIMIT ?", (event_type, limit))
    else:
        cursor.execute("SELECT * FROM events ORDER BY id DESC LIMIT ?", (limit,))

    rows = cursor.fetchall()
    conn.close()

    events = [row_to_dict(r) for r in rows]
    return jsonify({"success": True, "count": len(events), "events": events})
