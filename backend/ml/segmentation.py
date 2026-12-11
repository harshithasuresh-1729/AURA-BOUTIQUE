"""
AURA BOUTIQUE - Machine Learning Customer Segmentation Engine
Pipeline:
Customer behavior data -> Feature extraction -> Data preprocessing -> ML Clustering (K-Means) -> Cluster Profiling -> Segment Assignment -> Strategic Marketing Recommendations
"""

import math
import random
import json
from datetime import datetime

try:
    from backend.database import get_db_connection
except ImportError:
    from database import get_db_connection  # type: ignore # noqa: E402


# Attempt to import scikit-learn and numpy, with seamless built-in fallback
try:
    from sklearn.cluster import KMeans
    from sklearn.preprocessing import StandardScaler
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False


def extract_customer_features(conn):
    """
    Extracts multi-dimensional behavioral features for all customers:
    1. Recency (days since last order/event, lower is better)
    2. Frequency (total orders)
    3. Monetary Value (total spend in ₹)
    4. Product Views (count of product_view events)
    5. Add to Cart Count (count of add_to_cart events)
    6. Purchases Count (count of purchase_completed events)
    7. Average Order Value (AOV = Monetary / Frequency)
    8. Engagement Score (weighted sum of events)
    """
    cursor = conn.cursor()

    # Get all customers
    cursor.execute("""
        SELECT id, name, email, preferred_category, total_orders, total_spend, created_at
        FROM customers
    """)
    customers = cursor.fetchall()
    if not customers:
        return []

    # Get event metrics per customer
    cursor.execute("""
        SELECT 
            customer_id,
            SUM(CASE WHEN event_type = 'product_view' THEN 1 ELSE 0 END) as views_count,
            SUM(CASE WHEN event_type = 'add_to_cart' THEN 1 ELSE 0 END) as carts_count,
            SUM(CASE WHEN event_type = 'wishlist_add' THEN 1 ELSE 0 END) as wishlist_count,
            SUM(CASE WHEN event_type = 'chatbot_query' THEN 1 ELSE 0 END) as chatbot_count,
            MAX(timestamp) as last_event_time
        FROM events
        WHERE customer_id IS NOT NULL
        GROUP BY customer_id
    """)
    events_map = {row["customer_id"]: dict(row) for row in cursor.fetchall()}

    # Get last order date per customer
    cursor.execute("""
        SELECT customer_id, MAX(created_at) as last_order_date
        FROM orders
        GROUP BY customer_id
    """)
    orders_map = {row["customer_id"]: row["last_order_date"] for row in cursor.fetchall()}

    now = datetime.now()
    feature_rows = []

    for cust in customers:
        cid = cust["id"]
        ev = events_map.get(cid, {})
        last_ord = orders_map.get(cid)

        # Calculate Recency in days
        recency = 90  # default
        if last_ord:
            try:
                ord_dt = datetime.strptime(last_ord.split("T")[0], "%Y-%m-%d")
                recency = max(1, (now - ord_dt).days)
            except Exception:
                recency = 30
        elif ev.get("last_event_time"):
            try:
                ev_dt = datetime.fromisoformat(ev["last_event_time"])
                recency = max(1, (now - ev_dt).days)
            except Exception:
                recency = 45

        frequency = cust["total_orders"] or 0
        monetary = float(cust["total_spend"] or 0.0)
        aov = (monetary / frequency) if frequency > 0 else 0.0

        views = ev.get("views_count") or 0
        carts = ev.get("carts_count") or 0
        wishlist = ev.get("wishlist_count") or 0
        chatbots = ev.get("chatbot_count") or 0

        # Weighted engagement score
        engagement = (views * 1.0) + (wishlist * 2.0) + (carts * 3.0) + (chatbots * 2.5) + (frequency * 5.0)

        feature_rows.append({
            "customer_id": cid,
            "name": cust["name"],
            "email": cust["email"],
            "preferred_category": cust["preferred_category"] or "sarees",
            "features": [
                float(recency),       # 0: Recency
                float(frequency),     # 1: Frequency
                float(monetary),      # 2: Monetary
                float(views),         # 3: Views
                float(carts),         # 4: Carts
                float(aov),           # 5: AOV
                float(engagement)     # 6: Engagement
            ]
        })

    return feature_rows


def normalize_features(X):
    """Z-score feature normalization (mean=0, std=1)."""
    n_samples = len(X)
    n_features = len(X[0])
    means = [sum(X[i][j] for i in range(n_samples)) / n_samples for j in range(n_features)]
    stds = []
    for j in range(n_features):
        variance = sum((X[i][j] - means[j]) ** 2 for i in range(n_samples)) / n_samples
        stds.append(math.sqrt(variance) if variance > 1e-9 else 1.0)

    X_scaled = []
    for i in range(n_samples):
        X_scaled.append([(X[i][j] - means[j]) / stds[j] for j in range(n_features)])
    return X_scaled, means, stds


def pure_kmeans(X, k=5, max_iter=100, seed=42):
    """Deterministic, pure-Python K-Means clustering fallback."""
    random.seed(seed)
    n_samples = len(X)
    n_features = len(X[0])

    # K-means++ initialization
    centroids = [X[random.randint(0, n_samples - 1)]]
    for _ in range(1, k):
        distances = []
        for x in X:
            min_d = min(sum((x[j] - c[j]) ** 2 for j in range(n_features)) for c in centroids)
            distances.append(min_d)
        total_d = sum(distances)
        if total_d == 0:
            centroids.append(X[random.randint(0, n_samples - 1)])
            continue
        probs = [d / total_d for d in distances]
        r = random.random()
        cumulative = 0.0
        chosen_idx = 0
        for idx, p in enumerate(probs):
            cumulative += p
            if cumulative >= r:
                chosen_idx = idx
                break
        centroids.append(X[chosen_idx])

    labels = [0] * n_samples
    for _ in range(max_iter):
        # Assign step
        new_labels = []
        for x in X:
            dists = [sum((x[j] - c[j]) ** 2 for j in range(n_features)) for c in centroids]
            new_labels.append(dists.index(min(dists)))

        if new_labels == labels:
            break
        labels = new_labels

        # Update step
        new_centroids = []
        for cluster_idx in range(k):
            cluster_points = [X[i] for i in range(n_samples) if labels[i] == cluster_idx]
            if cluster_points:
                new_c = [sum(pt[j] for pt in cluster_points) / len(cluster_points) for j in range(n_features)]
            else:
                new_c = centroids[cluster_idx]
            new_centroids.append(new_c)
        centroids = new_centroids

    inertia = sum(sum((X[i][j] - centroids[labels[i]][j]) ** 2 for j in range(n_features)) for i in range(n_samples))
    return labels, centroids, inertia


def derive_segment_profiles(customers_data, labels, k=5):
    """
    Evaluates cluster characteristics empirically and names each cluster:
    - High Value Customers
    - Loyal Customers
    - Potential Customers
    - At Risk Customers
    - New / Low Engagement Customers
    """
    clusters = {i: [] for i in range(k)}
    for cust, label in zip(customers_data, labels):
        clusters[label].append(cust)

    # Calculate mean metrics per cluster
    stats = []
    for cid in range(k):
        group = clusters[cid]
        if not group:
            continue
        n = len(group)
        avg_recency = sum(c["features"][0] for c in group) / n
        avg_frequency = sum(c["features"][1] for c in group) / n
        avg_monetary = sum(c["features"][2] for c in group) / n
        avg_aov = sum(c["features"][5] for c in group) / n
        avg_engagement = sum(c["features"][6] for c in group) / n

        # Find preferred category by majority vote in this cluster
        cat_counts = {}
        for c in group:
            cat = c["preferred_category"]
            cat_counts[cat] = cat_counts.get(cat, 0) + 1
        top_cat = max(cat_counts.items(), key=lambda x: x[1])[0] if cat_counts else "Sarees"

        stats.append({
            "cluster_id": cid,
            "count": n,
            "avg_recency": avg_recency,
            "avg_frequency": avg_frequency,
            "avg_monetary": avg_monetary,
            "avg_aov": avg_aov,
            "avg_engagement": avg_engagement,
            "preferred_category": top_cat
        })

    # Rank clusters objectively to assign non-random, empirical segment labels
    # High Value: Highest monetary spend
    # At Risk: High recency (> 35 days) with historical spend/frequency
    # Loyal: High frequency and low recency
    # Potential: Moderate engagement/views, lower frequency
    # New / Low Engagement: Lowest frequency & lowest spend

    # Sort candidates by monetary spend descending
    sorted_by_spend = sorted(stats, key=lambda x: x["avg_monetary"], reverse=True)
    assigned_roles = {}

    # 1. High Value (highest average monetary spend)
    high_value = sorted_by_spend[0]
    assigned_roles[high_value["cluster_id"]] = "High Value Customers"

    remaining = [s for s in stats if s["cluster_id"] != high_value["cluster_id"]]

    # 2. At Risk (longest recency among remaining with past activity)
    if remaining:
        at_risk = max(remaining, key=lambda x: x["avg_recency"])
        assigned_roles[at_risk["cluster_id"]] = "At Risk Customers"
        remaining = [s for s in remaining if s["cluster_id"] != at_risk["cluster_id"]]

    # 3. Loyal (highest frequency among remaining)
    if remaining:
        loyal = max(remaining, key=lambda x: x["avg_frequency"])
        assigned_roles[loyal["cluster_id"]] = "Loyal Customers"
        remaining = [s for s in remaining if s["cluster_id"] != loyal["cluster_id"]]

    # 4. Potential (highest engagement / views among remaining)
    if remaining:
        potential = max(remaining, key=lambda x: x["avg_engagement"])
        assigned_roles[potential["cluster_id"]] = "Potential Customers"
        remaining = [s for s in remaining if s["cluster_id"] != potential["cluster_id"]]

    # 5. New / Low Engagement (lowest spend or remaining)
    for rem in remaining:
        assigned_roles[rem["cluster_id"]] = "New / Low Engagement Customers"

    # Pre-defined marketing blueprints per archetype
    strategy_blueprints = {
        "High Value Customers": {
            "description": "Patrons with highest spend, high AOV, and frequent luxury acquisitions.",
            "strategy": "Exclusive concierge previews, bespoke silk collection showcases, and VIP early access.",
            "channel": "WhatsApp VIP Concierge & Instagram DM",
            "content": "Handcrafted tissue organza & Banarasi drapes with private styling invitations."
        },
        "Loyal Customers": {
            "description": "Consistent repeat buyers with high brand affinity and regular monthly orders.",
            "strategy": "Tiered loyalty rewards, milestone discount coupons, and referral privileges.",
            "channel": "WhatsApp Updates & Email Curations",
            "content": "Curated everyday chic Kurtis and Co-ord sets with loyalty double-points."
        },
        "Potential Customers": {
            "description": "Active visitors showing high product views and cart additions with 1-2 orders.",
            "strategy": "Incentivize conversion with limited-time welcome codes (e.g. AURA15) and social proof.",
            "channel": "Instagram Reels & Targeted Meta Ads",
            "content": "Styling carousels, customer review clips, and modern floral wrap dresses."
        },
        "At Risk Customers": {
            "description": "Previously active customers who have not browsed or purchased in over 40 days.",
            "strategy": "Win-back campaign featuring personalized reactivation discounts and 'We Miss You' vouchers.",
            "channel": "Direct SMS & WhatsApp Re-engagement",
            "content": "'Special Patron Privilege: Flat 20% off your next boutique order' showcase."
        },
        "New / Low Engagement Customers": {
            "description": "New visitors or single-order patrons with low browsing footprint.",
            "strategy": "Brand storytelling, introductory price-point highlights, and free shipping nudges.",
            "channel": "Instagram Feed & Google Shopping",
            "content": "Best-seller highlights under ₹1500 and effortless festive style guides."
        }
    }

    final_profiles = []
    for s in stats:
        name = assigned_roles.get(s["cluster_id"], "Potential Customers")
        meta = strategy_blueprints.get(name, strategy_blueprints["Potential Customers"])
        final_profiles.append({
            "cluster_id": s["cluster_id"],
            "name": name,
            "description": meta["description"],
            "customer_count": s["count"],
            "avg_spending": round(s["avg_monetary"], 2),
            "avg_frequency": round(s["avg_frequency"], 1),
            "engagement_level": "High" if s["avg_engagement"] > 15 else ("Moderate" if s["avg_engagement"] > 8 else "Low"),
            "preferred_category": s["preferred_category"],
            "recommended_strategy": meta["strategy"],
            "recommended_channel": meta["channel"],
            "recommended_content": meta["content"],
            "last_trained": datetime.now().isoformat()
        })

    return final_profiles, assigned_roles


def train_customer_segmentation():
    """
    Full ML Training Pipeline.
    Runs K-Means, stores segment metadata, updates customer rows, and logs telemetry.
    """
    conn = get_db_connection()
    customers_data = extract_customer_features(conn)
    if not customers_data:
        conn.close()
        return {
            "success": False,
            "error": "No customers found for training.",
            "customers_count": 0
        }

    X = [c["features"] for c in customers_data]
    k = min(5, len(X))

    # Preprocessing & Clustering
    method_used = "pure_python_kmeans"
    inertia_score = 0.0

    if SKLEARN_AVAILABLE and len(X) >= k:
        try:
            scaler = StandardScaler()
            X_scaled = scaler.fit_transform(X)
            kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
            labels = kmeans.fit_predict(X_scaled).tolist()
            inertia_score = float(kmeans.inertia_)
            method_used = "scikit-learn KMeans"
        except Exception as e:
            # Graceful fallback to pure python
            X_scaled, _, _ = normalize_features(X)
            labels, _, inertia_score = pure_kmeans(X_scaled, k=k)
            method_used = f"pure_python_kmeans (fallback: {str(e)[:40]})"
    else:
        X_scaled, _, _ = normalize_features(X)
        labels, _, inertia_score = pure_kmeans(X_scaled, k=k)

    # Derive segment names based on actual cluster characteristics
    profiles, assigned_roles = derive_segment_profiles(customers_data, labels, k=k)

    # Update database
    cursor = conn.cursor()

    # 1. Save Segment Metadata
    cursor.execute("DELETE FROM segments_metadata")
    for prof in profiles:
        cursor.execute("""
        INSERT INTO segments_metadata (
            cluster_id, name, description, customer_count, avg_spending,
            avg_frequency, engagement_level, preferred_category,
            recommended_strategy, recommended_channel, recommended_content, last_trained
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            prof["cluster_id"], prof["name"], prof["description"], prof["customer_count"],
            prof["avg_spending"], prof["avg_frequency"], prof["engagement_level"],
            prof["preferred_category"], prof["recommended_strategy"],
            prof["recommended_channel"], prof["recommended_content"], prof["last_trained"]
        ))

    # 2. Update Customers with their assigned segment
    for cust, label in zip(customers_data, labels):
        seg_name = assigned_roles.get(label, "Potential Customers")
        cursor.execute("""
        UPDATE customers 
        SET segment_id = ?, segment_name = ?
        WHERE id = ?
        """, (label, seg_name, cust["customer_id"]))

    # 3. Log model training status telemetry
    now_iso = datetime.now().isoformat()
    cursor.execute("""
    INSERT INTO model_training_status (
        model_name, status, customers_count, clusters_count, metric_score, trained_at, details_json
    ) VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        f"K-Means Customer Segmentation ({method_used})",
        "Success",
        len(customers_data),
        k,
        round(inertia_score, 2),
        now_iso,
        json.dumps({"method": method_used, "clusters": [p["name"] for p in profiles]})
    ))

    conn.commit()
    conn.close()

    return {
        "success": True,
        "method": method_used,
        "customers_count": len(customers_data),
        "segments_count": len(profiles),
        "inertia": round(inertia_score, 2),
        "trained_at": now_iso,
        "segments": profiles
    }


if __name__ == "__main__":
    res = train_customer_segmentation()
    print("Segmentation training complete:", json.dumps(res, indent=2))
