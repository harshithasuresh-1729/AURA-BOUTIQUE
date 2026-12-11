"""
AURA BOUTIQUE - Personalized Product Recommendation Engine
Combines:
1. Customer segment preference
2. Previously viewed & purchased products
3. Category preference
4. Product similarity (fabric, tags, price tier)
5. Popularity score (ratings, views, purchases)
Formula:
recommendation_score = category_preference + product_similarity + previous_behavior + popularity + segment_preference
Includes conversational query understanding for the AURA Style Assistant with graceful fallback.
"""

import json
import re
from datetime import datetime

try:
    from backend.database import get_db_connection
except ImportError:
    from database import get_db_connection  # type: ignore # noqa: E402



def calculate_product_similarity(p1, p2):
    """Calculates cosine/Jaccard similarity between two products based on category, fabric, and price."""
    score = 0.0
    if p1["id"] == p2["id"]:
        return 0.0  # Don't recommend the exact same product

    # Category match
    if p1["category"] == p2["category"]:
        score += 4.0

    # Fabric / keyword match
    p1_desc = (p1.get("fabric", "") + " " + p1.get("description", "")).lower()
    p2_desc = (p2.get("fabric", "") + " " + p2.get("description", "")).lower()

    keywords = ["silk", "chanderi", "organza", "linen", "embroidered", "cotton", "georgette", "abaya", "zari"]
    for kw in keywords:
        if kw in p1_desc and kw in p2_desc:
            score += 1.5

    # Price proximity (within 30%)
    price1 = p1.get("price", 1000)
    price2 = p2.get("price", 1000)
    diff_ratio = abs(price1 - price2) / max(price1, price2)
    if diff_ratio < 0.3:
        score += 2.0
    elif diff_ratio < 0.5:
        score += 1.0

    return score


def get_recommendations_for_customer(customer_id=None, session_id=None, limit=4):
    """
    Computes personalized recommendation score for each catalog product:
    recommendation_score =
        category_pref (0-5)
      + product_similarity (0-5)
      + previous_behavior (0-5)
      + popularity (0-5)
      + segment_pref (0-5)
    """
    conn = get_db_connection()
    cursor = conn.cursor()

    # Fetch all products
    cursor.execute("SELECT * FROM products")
    products = [dict(p) for p in cursor.fetchall()]
    for p in products:
        if p.get("images_json"):
            p["images"] = json.loads(p["images_json"])
        if p.get("colors_json"):
            p["colors"] = json.loads(p["colors_json"])
        if p.get("sizes_json"):
            p["sizes"] = json.loads(p["sizes_json"])

    # 1. Customer profile and segment
    customer = None
    if customer_id:
        cursor.execute("SELECT * FROM customers WHERE id = ?", (customer_id,))
        c_row = cursor.fetchone()
        if c_row:
            customer = dict(c_row)

    # 2. Previous behaviors from events
    viewed_ids = set()
    cart_ids = set()
    wishlist_ids = set()
    viewed_categories = {}

    if customer_id or session_id:
        cursor.execute("""
            SELECT product_id, category, event_type
            FROM events
            WHERE (customer_id = ? OR session_id = ?) AND product_id IS NOT NULL
        """, (customer_id, session_id))
        user_events = cursor.fetchall()

        for ev in user_events:
            pid = ev["product_id"]
            cat = ev["category"]
            etype = ev["event_type"]

            if etype == "product_view":
                viewed_ids.add(pid)
                viewed_categories[cat] = viewed_categories.get(cat, 0) + 1
            elif etype == "add_to_cart":
                cart_ids.add(pid)
            elif etype == "wishlist_add":
                wishlist_ids.add(pid)

    # 3. Previous purchases from orders
    purchased_ids = set()
    if customer_id:
        cursor.execute("SELECT items_json FROM orders WHERE customer_id = ?", (customer_id,))
        for ord_row in cursor.fetchall():
            try:
                its = json.loads(ord_row["items_json"])
                for item in its:
                    purchased_ids.add(item.get("id"))
            except Exception:
                pass

    conn.close()

    # Determine top preferred category
    preferred_category = None
    if customer and customer.get("preferred_category"):
        preferred_category = customer["preferred_category"]
    elif viewed_categories:
        preferred_category = max(viewed_categories.items(), key=lambda x: x[1])[0]

    # Calculate recommendation scores
    scored_products = []
    for p in products:
        score = 0.0
        reasons = []

        # 1. Category Preference (+4.0)
        if preferred_category and p["category"] == preferred_category:
            score += 4.0
            reasons.append(f"Matches your affinity for {preferred_category.capitalize()}")

        # 2. Segment Preference (+3.0)
        if customer and customer.get("segment_name"):
            seg = customer["segment_name"]
            if seg == "High Value Customers" and p["price"] >= 2000:
                score += 3.5
                reasons.append("Exclusive High Value Couture")
            elif seg == "Loyal Customers" and p.get("is_featured"):
                score += 3.0
                reasons.append("Boutique Patron Favorite")
            elif seg == "Potential Customers" and p["price"] <= 1800:
                score += 3.0
                reasons.append("Best Value Silhouettes")

        # 3. Previous Behavior Affinity (+2.5 to +4.0)
        if p["id"] in wishlist_ids:
            score += 4.0
            reasons.append("In your saved wishlist")
        elif p["id"] in cart_ids:
            score += 3.0
            reasons.append("Added to your shopping bag")
        elif p["id"] in viewed_ids:
            score += 2.0
            reasons.append("Recently viewed by you")

        # 4. Product Similarity to previously purchased or viewed (+3.0)
        if viewed_ids or purchased_ids:
            ref_ids = purchased_ids if purchased_ids else viewed_ids
            ref_prods = [ref for ref in products if ref["id"] in ref_ids]
            sim_scores = [calculate_product_similarity(p, ref) for ref in ref_prods]
            if sim_scores:
                max_sim = max(sim_scores)
                score += min(3.5, max_sim * 0.5)
                if max_sim > 3.0:
                    reasons.append("Similar to pieces you loved")

        # 5. Popularity baseline (+1.0 to +3.0)
        popularity = (p["rating"] * 0.5) + (min(p["reviews_count"], 100) * 0.02)
        score += popularity
        if p["rating"] >= 4.9:
            reasons.append("Highest Rated (Verified Patrons)")

        scored_products.append({
            "product": p,
            "score": round(score, 2),
            "primaryReason": reasons[0] if reasons else "Hand-curated for you"
        })

    # Sort descending by recommendation score
    scored_products.sort(key=lambda x: x["score"], reverse=True)
    return scored_products[:limit]


def answer_chatbot_query(query_text, customer_id=None, session_id=None):
    """
    Intelligent stylist conversational engine:
    Parses intent (wedding, office, dresses, modesty, size, offers, similar items, recommendations)
    and attaches personalized recommended product cards with reasoning.
    """
    q = query_text.lower().strip()
    conn = get_db_connection()
    cursor = conn.cursor()

    reply_text = ""
    target_prods = []

    # Detect conversational intents
    if re.search(r"\b(wedding|marriage|sangeet|reception|bridal|festive)\b", q):
        reply_text = "For wedding celebrations and grand soirées, our handwoven **Pearl Elegance Saree** in tissue organza paired with the **Heritage Kundan Minaudière** creates an unforgettable royal presence! Here are our top curated bridal & wedding drapes:"
        target_prods = ["prod-3", "prod-7", "prod-9"]

    elif re.search(r"\b(office|work|formal|kurti|anarkali|daily|casual)\b", q):
        reply_text = "For effortless boardroom-to-evening poise, I recommend our breathable **Rose Embroidered Kurti** in Chanderi silk or our hand-embroidered **Ivory Chikankari Anarkali**. Pair with straight cigarette pants for a clean silhouette:"
        target_prods = ["prod-1", "prod-8", "prod-4"]

    elif re.search(r"\b(dress|brunch|dinner|party|floral|midi)\b", q):
        reply_text = "For a romantic dinner or weekend brunch, our tiered **Midnight Floral Dress** and Parisian **Pastel Sage Wrap Dress** offer fluid drape and modern feminine grace:"
        target_prods = ["prod-2", "prod-10"]

    elif re.search(r"\b(coord|co-ord|set|twinset|trouser)\b", q):
        reply_text = "Our modern **Blush Co-ord Set** and **Terracotta Linen Trouser Set** represent contemporary boutique minimalism at its finest. Breathable, tailored, and effortlessly chic:"
        target_prods = ["prod-4", "prod-11"]

    elif re.search(r"\b(abaya|hijab|modest|scarf|wrap)\b", q):
        reply_text = "For modest luxury, discover our **Classic Black Abaya** in rich Korean Nida, paired with feather-light bamboo modal **Soft Beige Hijabs** that drape without slipping:"
        target_prods = ["prod-5", "prod-6"]

    elif re.search(r"\b(similar|like what i viewed|similar to)\b", q):
        reply_text = "Based on your recent browsing preferences, our recommendation engine calculated these closest silhouette and fabric matches for you:"
        recs = get_recommendations_for_customer(customer_id, session_id, limit=3)
        target_prods = [r["product"]["id"] for r in recs]

    elif re.search(r"\b(recommend|for me|personalized|suggest|what do you recommend)\b", q):
        reply_text = "Using your style footprint and boutique engagement score, here are your top personalized fashion recommendations:"
        recs = get_recommendations_for_customer(customer_id, session_id, limit=3)
        target_prods = [r["product"]["id"] for r in recs]

    elif re.search(r"\b(discount|offer|coupon|sale|deal)\b", q):
        reply_text = "We have an active seasonal privilege! Use promo code **AURA15** at checkout for a flat 15% discount across all boutique pieces, plus complimentary Pan-India shipping over ₹999."
        target_prods = ["prod-3", "prod-1"]

    elif re.search(r"\b(size|fit|measurement|guide)\b", q):
        reply_text = "Our garments feature tailored boutique ease across sizes XS through XXL. Tap 'Size Guide' on any product page for exact bust, waist, and length measurements in inches and centimeters."
        target_prods = ["prod-1", "prod-4"]

    else:
        # General stylist fallback with top personalized products
        reply_text = "Namaste! At AURA BOUTIQUE, we harmonize artisanal Indian heritage drapes with contemporary chic silhouettes. Here are our most cherished signature pieces designed for you:"
        recs = get_recommendations_for_customer(customer_id, session_id, limit=2)
        target_prods = [r["product"]["id"] for r in recs]

    # Retrieve product details for the cards
    product_cards = []
    if target_prods:
        placeholders = ",".join("?" * len(target_prods))
        cursor.execute(f"SELECT * FROM products WHERE id IN ({placeholders})", target_prods)
        db_prods = {p["id"]: dict(p) for p in cursor.fetchall()}
        for pid in target_prods:
            if pid in db_prods:
                p = db_prods[pid]
                imgs = json.loads(p["images_json"]) if p["images_json"] else []
                product_cards.append({
                    "id": p["id"],
                    "name": p["name"],
                    "price": p["price"],
                    "formattedPrice": f"₹{p['price']:,}",
                    "image": imgs[0] if imgs else "",
                    "category": p["category"]
                })

    conn.close()

    return {
        "reply": reply_text,
        "productIds": target_prods,
        "productCards": product_cards,
        "timestamp": datetime.now().strftime("%I:%M %p")
    }
