"""
AURA BOUTIQUE - Recommendations & AI Style Assistant Routes
GET  /api/recommendations/<customer_id>
GET  /api/recommendations
POST /api/chatbot
"""

from flask import Blueprint, request, jsonify

try:
    from backend.services.recommendation_service import (
        get_recommendations_for_customer,
        answer_chatbot_query
    )
except ImportError:
    from services.recommendation_service import (  # type: ignore # noqa: E402
        get_recommendations_for_customer,
        answer_chatbot_query
    )

recommendations_bp = Blueprint("recommendations", __name__)


@recommendations_bp.route("/api/recommendations/<customer_id>", methods=["GET"])
def get_customer_recs(customer_id):
    limit = int(request.args.get("limit", 4))
    recs = get_recommendations_for_customer(customer_id=customer_id, limit=limit)
    return jsonify({
        "success": True,
        "customer_id": customer_id,
        "recommendations": recs
    })


@recommendations_bp.route("/api/recommendations", methods=["GET"])
def get_session_recs():
    session_id = request.args.get("session_id")
    limit = int(request.args.get("limit", 4))
    recs = get_recommendations_for_customer(session_id=session_id, limit=limit)
    return jsonify({
        "success": True,
        "session_id": session_id,
        "recommendations": recs
    })


@recommendations_bp.route("/api/chatbot", methods=["POST"])
def chat():
    data = request.get_json() or {}
    query = data.get("query", "").strip()
    if not query:
        return jsonify({"success": False, "error": "Query text is required"}), 400

    customer_id = data.get("customer_id")
    session_id = data.get("session_id")

    res = answer_chatbot_query(query, customer_id=customer_id, session_id=session_id)
    return jsonify({"success": True, **res})
