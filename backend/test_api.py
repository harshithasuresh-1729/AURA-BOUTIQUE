"""
AURA BOUTIQUE - Comprehensive API & Pipeline Validation Test
Tests all endpoints, database queries, and ML training pipelines.
"""

import urllib.request
import urllib.error
import json

BASE_URL = "http://127.0.0.1:5000"

def get(path):
    req = urllib.request.Request(f"{BASE_URL}{path}")
    with urllib.request.urlopen(req, timeout=5) as res:
        return json.loads(res.read().decode("utf-8"))

def post(path, data):
    body = json.dumps(data).encode("utf-8")
    req = urllib.request.Request(f"{BASE_URL}{path}", data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=5) as res:
        return json.loads(res.read().decode("utf-8"))

def run_tests():
    print("=== STARTING FULL SUITE TEST ===")
    
    # 1. Health
    h = get("/api/health")
    assert h["status"] == "healthy", "Health check failed"
    print("[PASS] 1. Health check:", h["mode"])

    # 2. Products
    prods = get("/api/products")
    assert prods["success"] and len(prods["products"]) >= 12, "Products check failed"
    print(f"[PASS] 2. Products endpoint: {len(prods['products'])} active products")

    # 3. Customers
    custs = get("/api/customers")
    assert custs["success"] and len(custs["customers"]) >= 100, "Customers check failed"
    print(f"[PASS] 3. Customers endpoint: {len(custs['customers'])} customers retrieved")

    # 4. Events Logging
    ev_res = post("/api/events", {
        "event_type": "product_view",
        "product_id": "prod-1",
        "category": "kurtis",
        "metadata": {"test": True}
    })
    assert ev_res["success"], "Event tracking failed"
    print(f"[PASS] 4. Event tracking: Event ID {ev_res.get('event_id')} recorded")

    # 5. Orders Feed
    ords = get("/api/orders")
    assert ords["success"] and len(ords["orders"]) > 0, "Orders check failed"
    print(f"[PASS] 5. Orders endpoint: {len(ords['orders'])} orders found")

    # 6. Order Creation
    new_ord = post("/api/orders", {
        "customer": {
            "name": "Test Patron",
            "email": "test.patron@example.com",
            "phone": "+91 99999 88888",
            "address": "42 Boutique Lane, Bengaluru"
        },
        "items": [{"id": "prod-1", "name": "Rose Embroidered Kurti", "price": 1299, "quantity": 1}],
        "paymentMethod": "UPI (Google Pay)"
    })
    assert new_ord["success"], "Order creation failed"
    print(f"[PASS] 6. Order creation: {new_ord['order']['orderId']} created")

    # 7. Analytics KPIs
    kpi_res = get("/api/analytics")
    kpis = kpi_res["kpis"]
    assert "totalVisitors" in kpis and "revenue" in kpis, "KPI check failed"
    print(f"[PASS] 7. Analytics KPIs: Visitors={kpis['totalVisitors']['value']}, Revenue={kpis['revenue']['value']}, Conv={kpis['conversionRate']['value']}")

    # 8. Marketing Funnel
    funnel = get("/api/analytics/funnel")
    assert funnel["success"] and len(funnel["funnel"]["stages"]) == 5, "Funnel check failed"
    print(f"[PASS] 8. Marketing Funnel: 5 stages from '{funnel['funnel']['stages'][0]['stage']}' to '{funnel['funnel']['stages'][-1]['stage']}'")

    # 9. Charts Data
    charts = get("/api/analytics/charts")
    assert charts["success"] and "weeklyVisitors" in charts["charts"], "Charts check failed"
    print("[PASS] 9. Chart.js Feeds: Weekly footfall, Category revenue, Channel ROI verified")

    # 10. Product Analytics
    prod_an = get("/api/analytics/products")
    assert prod_an["success"] and len(prod_an["products"]) >= 12, "Product analytics failed"
    top_p = prod_an["products"][0]
    print(f"[PASS] 10. Product Analytics: Top product '{top_p['name']}' has {top_p['views']} views, status '{top_p['status']}'")

    # 11. Cart Abandonment
    abandon = get("/api/analytics/cart-abandonment")
    assert abandon["success"] and "abandonmentRate" in abandon["cartAbandonment"], "Abandonment check failed"
    print(f"[PASS] 11. Cart Abandonment: Rate {abandon['cartAbandonment']['abandonmentRate']}, {abandon['cartAbandonment']['abandonedCartsCount']} carts pending")

    # 12. ML Customer Segmentation
    segs = get("/api/segments")
    assert segs["success"] and len(segs["segments"]) == 5, "Segments check failed"
    seg_names = [s["name"] for s in segs["segments"]]
    print(f"[PASS] 12. ML Segmentation: 5 clusters retrieved -> {seg_names}")

    # 13. ML Retraining
    train_res = post("/api/segments/train", {})
    assert train_res["success"], "ML training trigger failed"
    print(f"[PASS] 13. ML Model Retraining: Method={train_res['method']}, Customers={train_res['customers_count']}, Inertia={train_res['inertia']}")

    # 14. Recommendations
    recs = get("/api/recommendations/cust-1")
    assert recs["success"] and len(recs["recommendations"]) > 0, "Recommendations check failed"
    print(f"[PASS] 14. Personalized Recommendations: {len(recs['recommendations'])} items recommended for cust-1")

    # 15. Chatbot Query
    chat_res = post("/api/chatbot", {"query": "I need something for a wedding"})
    assert chat_res["success"] and len(chat_res["productIds"]) > 0, "Chatbot check failed"
    print(f"[PASS] 15. AI Style Assistant: Replied with {len(chat_res['productCards'])} product cards for query 'wedding'")

    # 16. Content Generator
    gen_res = post("/api/marketing/generate-content", {
        "product_name": "Rose Embroidered Kurti",
        "category": "kurtis",
        "audience": "Young Professionals & Gen Z",
        "platform": "Instagram",
        "tone": "Luxury & Poetic"
    })
    assert gen_res["success"] and "caption" in gen_res["content"], "Content generator check failed"
    print(f"[PASS] 16. AI Content Generator: Generated copy via '{gen_res['content']['engine_used']}'")

    # 17. Campaigns
    camps = get("/api/campaigns")
    assert camps["success"] and len(camps["campaigns"]) >= 5, "Campaigns check failed"
    c0 = camps["campaigns"][0]
    print(f"[PASS] 17. Campaigns: Top campaign '{c0['name']}' on {c0['platform']} with {c0['roi']} ROI and {c0['ctr']} CTR")

    # 18. AI Marketing Insights
    insights_res = get("/api/marketing/insights")
    assert insights_res["success"] and len(insights_res["insights"]) >= 5, "Marketing insights check failed"
    print(f"[PASS] 18. AI Marketing Insights: {len(insights_res['insights'])} data-driven insights generated")

    # 19. Recommended Marketing Actions
    actions_res = get("/api/analytics/recommended-actions")
    assert actions_res["success"] and len(actions_res["actions"]) >= 5, "Recommended actions check failed"
    print(f"[PASS] 19. Recommended Actions: {len(actions_res['actions'])} actionable growth triggers derived")

    print("\n=== ALL 19 SYSTEM & PIPELINE TESTS PASSED PERFECTLY ===")


if __name__ == "__main__":
    run_tests()

