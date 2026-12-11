"""
AURA BOUTIQUE - Analytics API Routes
GET /api/analytics (KPIs)
GET /api/analytics/funnel (Marketing conversion funnel)
GET /api/analytics/charts (Chart.js feeds)
GET /api/analytics/products (Product-level telemetry)
GET /api/analytics/cart-abandonment (Abandonment metrics & AI suggestions)
"""

from flask import Blueprint, jsonify

try:
    from backend.services.analytics_service import (
        get_dashboard_kpis,
        get_marketing_funnel,
        get_charts_data,
        get_product_analytics,
        get_cart_abandonment_details,
        get_recommended_marketing_actions
    )
except ImportError:
    from services.analytics_service import (  # type: ignore # noqa: E402
        get_dashboard_kpis,
        get_marketing_funnel,
        get_charts_data,
        get_product_analytics,
        get_cart_abandonment_details,
        get_recommended_marketing_actions
    )

analytics_bp = Blueprint("analytics", __name__)


@analytics_bp.route("/api/analytics", methods=["GET"])
def get_kpis():
    kpis = get_dashboard_kpis()
    return jsonify({"success": True, "kpis": kpis})


@analytics_bp.route("/api/analytics/funnel", methods=["GET"])
def get_funnel():
    funnel = get_marketing_funnel()
    return jsonify({"success": True, "funnel": funnel})


@analytics_bp.route("/api/analytics/charts", methods=["GET"])
def get_charts():
    charts = get_charts_data()
    return jsonify({"success": True, "charts": charts})


@analytics_bp.route("/api/analytics/products", methods=["GET"])
def get_products_analytics():
    data = get_product_analytics()
    return jsonify({"success": True, "count": len(data), "products": data})


@analytics_bp.route("/api/analytics/cart-abandonment", methods=["GET"])
def get_abandonment():
    data = get_cart_abandonment_details()
    return jsonify({"success": True, "cartAbandonment": data})


@analytics_bp.route("/api/analytics/recommended-actions", methods=["GET"])
def get_actions():
    actions = get_recommended_marketing_actions()
    return jsonify({"success": True, "count": len(actions), "actions": actions})

