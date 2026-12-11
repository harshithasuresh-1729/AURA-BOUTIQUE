"""
AURA BOUTIQUE - AI Marketing & Content Generation Routes
GET  /api/marketing/insights (Strategic real-time insights from telemetry)
POST /api/marketing/generate-content (Social copywriter)
GET  /api/marketing/channels (Social platform integration status)
"""

from flask import Blueprint, request, jsonify

try:
    from backend.services.analytics_service import get_ai_marketing_insights
    from backend.services.content_service import generate_marketing_content
    from backend.services.campaign_service import get_channel_integration_status
except ImportError:
    from services.analytics_service import get_ai_marketing_insights  # type: ignore # noqa: E402
    from services.content_service import generate_marketing_content  # type: ignore # noqa: E402
    from services.campaign_service import get_channel_integration_status  # type: ignore # noqa: E402

marketing_bp = Blueprint("marketing", __name__)


@marketing_bp.route("/api/marketing/insights", methods=["GET"])
def get_insights():
    insights = get_ai_marketing_insights()
    return jsonify({"success": True, "count": len(insights), "insights": insights})


@marketing_bp.route("/api/marketing/generate-content", methods=["POST"])
def generate_content():
    data = request.get_json() or {}
    result = generate_marketing_content(data)
    return jsonify({"success": True, "content": result})


@marketing_bp.route("/api/marketing/channels", methods=["GET"])
def get_channels():
    channels = get_channel_integration_status()
    return jsonify({"success": True, "channels": channels})
