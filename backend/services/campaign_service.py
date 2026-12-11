"""
AURA BOUTIQUE - Campaign Performance & Multi-Channel Marketing Service
Handles:
- Tracking impressions, clicks, conversions, revenue, spend
- Computing CTR, Conversion Rate, and ROI
- Demo / Sandbox mode with graceful notification when external API credentials are absent
"""

import os
from datetime import datetime

try:
    from backend.database import get_db_connection
except ImportError:
    from database import get_db_connection  # type: ignore # noqa: E402

# Credentials check from environment
INSTAGRAM_TOKEN = os.environ.get("INSTAGRAM_ACCESS_TOKEN", "").strip()
FACEBOOK_TOKEN = os.environ.get("FACEBOOK_ACCESS_TOKEN", "").strip()
WHATSAPP_TOKEN = os.environ.get("WHATSAPP_ACCESS_TOKEN", "").strip()


def get_all_campaigns():
    """Returns all campaigns enriched with computed CTR, Conversion Rate, and ROI."""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM campaigns ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()

    campaigns = []
    for r in rows:
        imp = r["impressions"] or 0
        clk = r["clicks"] or 0
        conv = r["conversions"] or 0
        rev = float(r["revenue"] or 0.0)
        sp = float(r["spend"] or 0.0)

        ctr = round((clk / imp * 100), 2) if imp > 0 else 0.0
        cvr = round((conv / clk * 100), 2) if clk > 0 else 0.0
        roi = round(((rev - sp) / sp * 100), 1) if sp > 0 else 0.0

        campaigns.append({
            "id": r["id"],
            "name": r["name"],
            "platform": r["platform"],
            "targetSegment": r["target_segment"],
            "category": r["category"],
            "productId": r["product_id"],
            "impressions": imp,
            "clicks": clk,
            "conversions": conv,
            "revenue": rev,
            "formattedRevenue": f"₹{int(rev):,}",
            "spend": sp,
            "formattedSpend": f"₹{int(sp):,}",
            "ctr": f"{ctr}%",
            "conversionRate": f"{cvr}%",
            "roi": f"{roi}%",
            "status": r["status"],
            "created_at": r["created_at"]
        })

    return campaigns


def create_campaign(data):
    """Creates a new marketing campaign."""
    conn = get_db_connection()
    cursor = conn.cursor()

    cid = data.get("id") or f"camp-{int(datetime.now().timestamp())}"
    name = data.get("name", "New Boutique Campaign")
    platform = data.get("platform", "Instagram")
    segment = data.get("target_segment", "All Customers")
    category = data.get("category", "sarees")
    product_id = data.get("product_id", "prod-1")
    impressions = int(data.get("impressions", 10000))
    clicks = int(data.get("clicks", 600))
    conversions = int(data.get("conversions", 30))
    spend = float(data.get("spend", 5000.0))
    revenue = float(data.get("revenue", 18000.0))
    status = data.get("status", "Active")
    now_iso = datetime.now().isoformat()

    cursor.execute("""
    INSERT INTO campaigns (
        id, name, platform, target_segment, category, product_id,
        impressions, clicks, conversions, revenue, spend, status, created_at
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        cid, name, platform, segment, category, product_id,
        impressions, clicks, conversions, revenue, spend, status, now_iso
    ))

    conn.commit()
    conn.close()

    return {
        "success": True,
        "campaign_id": cid,
        "message": f"Campaign '{name}' created successfully!"
    }


def get_channel_integration_status():
    """
    Checks if external social media platform APIs have valid credentials.
    Does NOT pretend APIs are configured if credentials are empty.
    """
    return {
        "instagram": {
            "platform": "Instagram Graph API",
            "configured": bool(INSTAGRAM_TOKEN),
            "mode": "Live API" if INSTAGRAM_TOKEN else "Demo / Sandbox Mode",
            "message": "Connected" if INSTAGRAM_TOKEN else "Demo Mode — External platform credentials not configured."
        },
        "facebook": {
            "platform": "Meta Marketing API",
            "configured": bool(FACEBOOK_TOKEN),
            "mode": "Live API" if FACEBOOK_TOKEN else "Demo / Sandbox Mode",
            "message": "Connected" if FACEBOOK_TOKEN else "Demo Mode — External platform credentials not configured."
        },
        "whatsapp": {
            "platform": "WhatsApp Cloud API",
            "configured": bool(WHATSAPP_TOKEN),
            "mode": "Live API" if WHATSAPP_TOKEN else "Demo / Sandbox Mode",
            "message": "Connected" if WHATSAPP_TOKEN else "Demo Mode — External platform credentials not configured."
        }
    }
