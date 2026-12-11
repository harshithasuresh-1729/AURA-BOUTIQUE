"""
AURA BOUTIQUE - Marketing Campaigns API Routes
GET  /api/campaigns (returns campaigns with CTR, CVR, ROI)
POST /api/campaigns (creates a new campaign)
"""

from flask import Blueprint, request, jsonify

try:
    from backend.services.campaign_service import get_all_campaigns, create_campaign
except ImportError:
    from services.campaign_service import get_all_campaigns, create_campaign  # type: ignore # noqa: E402

campaigns_bp = Blueprint("campaigns", __name__)


@campaigns_bp.route("/api/campaigns", methods=["GET"])
def get_campaigns():
    campaigns = get_all_campaigns()
    return jsonify({"success": True, "count": len(campaigns), "campaigns": campaigns})


@campaigns_bp.route("/api/campaigns", methods=["POST"])
def post_campaign():
    data = request.get_json() or {}
    res = create_campaign(data)
    return jsonify(res), 201
