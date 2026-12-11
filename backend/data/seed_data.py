"""
AURA BOUTIQUE - Seed Data Generator
Generates realistic, internally consistent data for academic project evaluation:
- 12 authentic boutique products
- 120 customers with realistic demographic and behavioral traits
- 800+ behavior events (page views, product views, searches, cart actions, checkouts, purchases)
- 120+ orders mapped to customer purchase events
- Multi-channel marketing campaigns (Instagram, WhatsApp, Facebook, Google Ads)
"""

import json
import random
from datetime import datetime, timedelta

try:
    from backend.database import get_db_connection, init_db
    from backend.ml.segmentation import train_customer_segmentation
except ImportError:
    from database import get_db_connection, init_db  # type: ignore # noqa: E402
    from ml.segmentation import train_customer_segmentation  # type: ignore # noqa: E402


# 12 Core Products from AURA BOUTIQUE
CORE_PRODUCTS = [
    {
        "id": "prod-1",
        "name": "Rose Embroidered Kurti",
        "category": "kurtis",
        "price": 1299,
        "original_price": 1699,
        "rating": 4.8,
        "reviews_count": 42,
        "is_new": 1,
        "is_featured": 1,
        "colors": [
            {"name": "Dusty Rose", "hex": "#D4A3A3"},
            {"name": "Ivory Cream", "hex": "#F9F6F0"},
            {"name": "Sage Green", "hex": "#9EAA96"}
        ],
        "sizes": ["XS", "S", "M", "L", "XL", "XXL"],
        "description": "Delicately handcrafted Chanderi silk blend kurti featuring resham floral rose embroidery along the neckline and cuffs. Paired effortlessly with palazzo pants or straight linen trousers.",
        "fabric": "Pure Chanderi Silk Blend",
        "care": "Dry clean recommended. Gentle hand wash in cold water.",
        "stock": 15,
        "images": [
            "https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1609357605129-26f69add5d6e?auto=format&fit=crop&w=800&q=80"
        ]
    },
    {
        "id": "prod-2",
        "name": "Midnight Floral Dress",
        "category": "dresses",
        "price": 1799,
        "original_price": 2299,
        "rating": 4.9,
        "reviews_count": 68,
        "is_new": 1,
        "is_featured": 1,
        "colors": [
            {"name": "Midnight Navy", "hex": "#1C2833"},
            {"name": "Dark Plum", "hex": "#4A235A"},
            {"name": "Forest Green", "hex": "#196F3D"}
        ],
        "sizes": ["S", "M", "L", "XL"],
        "description": "An ethereal tiered midi dress spun from premium georgette, speckled with micro-botanical floral motifs, ruffled bell sleeves, and a flattering cinch waist tie.",
        "fabric": "Premium Crinkle Georgette with Butter Crepe Lining",
        "care": "Machine wash cold with like colors; do not tumble dry.",
        "stock": 22,
        "images": [
            "https://images.unsplash.com/photo-1595777457583-95e059d581b8?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1502716119720-b23a93e5fe1b?auto=format&fit=crop&w=800&q=80"
        ]
    },
    {
        "id": "prod-3",
        "name": "Pearl Elegance Saree",
        "category": "sarees",
        "price": 2499,
        "original_price": 3299,
        "rating": 5.0,
        "reviews_count": 94,
        "is_new": 1,
        "is_featured": 1,
        "colors": [
            {"name": "Pearl White", "hex": "#FAF9F6"},
            {"name": "Soft Champagne", "hex": "#F3E5AB"},
            {"name": "Blush Pink", "hex": "#FADBD8"}
        ],
        "sizes": ["Free Size (6.3m with blouse)"],
        "description": "A signature statement heirloom drape. Tissue organza saree woven with delicate champagne zari border and real freshwater micro-pearl detailing along the scalloped edges.",
        "fabric": "Handcrafted Pure Tissue Organza",
        "care": "Strictly dry clean only. Store wrapped in muslin cloth.",
        "stock": 10,
        "images": [
            "https://images.unsplash.com/photo-1610030469983-98e550d6193c?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1609357605129-26f69add5d6e?auto=format&fit=crop&w=800&q=80"
        ]
    },
    {
        "id": "prod-4",
        "name": "Blush Co-ord Set",
        "category": "coord-sets",
        "price": 1599,
        "original_price": 1999,
        "rating": 4.7,
        "reviews_count": 37,
        "is_new": 1,
        "is_featured": 1,
        "colors": [
            {"name": "Powder Blush", "hex": "#F5CBA7"},
            {"name": "Warm Almond", "hex": "#EDBB99"},
            {"name": "Lilac Mist", "hex": "#D7BDE2"}
        ],
        "sizes": ["XS", "S", "M", "L", "XL"],
        "description": "Sophisticated modern minimalism meets ethnic poise. High-low hem tunic with matching tailored cropped culottes, finished with mother-of-pearl buttons.",
        "fabric": "100% Linen-Cotton Slub",
        "care": "Cold wash inside out. Warm iron while slightly damp.",
        "stock": 18,
        "images": [
            "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1509631179647-0177331693ae?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?auto=format&fit=crop&w=800&q=80"
        ]
    },
    {
        "id": "prod-5",
        "name": "Classic Black Abaya",
        "category": "hijabs",
        "price": 1999,
        "original_price": 2599,
        "rating": 4.9,
        "reviews_count": 51,
        "is_new": 0,
        "is_featured": 1,
        "colors": [
            {"name": "Noir Black", "hex": "#17202A"},
            {"name": "Deep Charcoal", "hex": "#2C3E50"}
        ],
        "sizes": ["S (52)", "M (54)", "L (56)", "XL (58)"],
        "description": "A masterclass in modest couture. Korean Nida fabric crafted into a flowy A-line front-open abaya with intricate jet-black crystal embroidery along kimono sleeves.",
        "fabric": "Premium Matte Korean Nida",
        "care": "Hand wash in cool water with mild abaya shampoo.",
        "stock": 14,
        "images": [
            "https://images.unsplash.com/photo-1567401893414-76b7b1e5a7a5?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1539109136881-3be0616acf4b?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=800&q=80"
        ]
    },
    {
        "id": "prod-6",
        "name": "Soft Beige Hijab",
        "category": "hijabs",
        "price": 499,
        "original_price": 699,
        "rating": 4.8,
        "reviews_count": 112,
        "is_new": 0,
        "is_featured": 1,
        "colors": [
            {"name": "Soft Beige", "hex": "#E5DCC5"},
            {"name": "Dusty Taupe", "hex": "#B3A598"},
            {"name": "Mocha Cream", "hex": "#C8B6A6"}
        ],
        "sizes": ["Standard Maxi (180cm x 80cm)"],
        "description": "Ultra-breathable premium modal hijab with clean stitched hem. Non-slip, feather-soft against skin, and drapes naturally without constant pinning.",
        "fabric": "100% Bamboo-Modal Fiber",
        "care": "Gentle cycle or hand wash; lay flat to dry in shade.",
        "stock": 35,
        "images": [
            "https://images.unsplash.com/photo-1584917865442-de89df76afd3?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1567401893414-76b7b1e5a7a5?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?auto=format&fit=crop&w=800&q=80"
        ]
    },
    {
        "id": "prod-7",
        "name": "Gilded Zari Silk Saree",
        "category": "sarees",
        "price": 2899,
        "original_price": 3899,
        "rating": 4.9,
        "reviews_count": 78,
        "is_new": 1,
        "is_featured": 0,
        "colors": [
            {"name": "Royal Emerald", "hex": "#145A32"},
            {"name": "Wine Red", "hex": "#78281F"},
            {"name": "Tuscan Gold", "hex": "#B7950B"}
        ],
        "sizes": ["Free Size (6.3m with blouse)"],
        "description": "Artisanal Banarasi blend silk saree featuring intricate floral meenakari motifs on rich gold zari pallu. Ideal for weddings and royal celebrations.",
        "fabric": "Banarasi Raw Silk Blend",
        "care": "Dry clean only.",
        "stock": 8,
        "images": [
            "https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1610030469983-98e550d6193c?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1609357605129-26f69add5d6e?auto=format&fit=crop&w=800&q=80"
        ]
    },
    {
        "id": "prod-8",
        "name": "Ivory Chikankari Anarkali",
        "category": "kurtis",
        "price": 2199,
        "original_price": 2899,
        "rating": 4.9,
        "reviews_count": 56,
        "is_new": 1,
        "is_featured": 0,
        "colors": [
            {"name": "Ivory", "hex": "#FDFEFE"},
            {"name": "Peach Sherbet", "hex": "#FAD7A0"}
        ],
        "sizes": ["XS", "S", "M", "L", "XL"],
        "description": "Authentic Lucknowi hand-embroidered shadow work on breezy mulmul cotton. Flares gracefully with 32 kalis and intricate ghaspatti stitch.",
        "fabric": "Pure Mulmul Cotton",
        "care": "Gentle dip wash in cold water.",
        "stock": 12,
        "images": [
            "https://images.unsplash.com/photo-1609357605129-26f69add5d6e?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1617627143750-d86bc21e42bb?auto=format&fit=crop&w=800&q=80"
        ]
    },
    {
        "id": "prod-9",
        "name": "Heritage Kundan Minaudière",
        "category": "accessories",
        "price": 1399,
        "original_price": 1899,
        "rating": 4.8,
        "reviews_count": 39,
        "is_new": 1,
        "is_featured": 0,
        "colors": [
            {"name": "Antique Gold", "hex": "#D4AF37"},
            {"name": "Rose Gold", "hex": "#B76E79"}
        ],
        "sizes": ["One Size (7.5\" x 4.5\")"],
        "description": "Handcrafted brass frame clutch embedded with faux uncut polki kundan stones, lined with plush velvet and equipped with a detachable delicate brass chain.",
        "fabric": "Hand-engraved Brass & Velvet",
        "care": "Wipe clean with a dry soft cloth.",
        "stock": 16,
        "images": [
            "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1584917865442-de89df76afd3?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1595777457583-95e059d581b8?auto=format&fit=crop&w=800&q=80"
        ]
    },
    {
        "id": "prod-10",
        "name": "Pastel Sage Wrap Dress",
        "category": "dresses",
        "price": 1699,
        "original_price": 2199,
        "rating": 4.7,
        "reviews_count": 29,
        "is_new": 0,
        "is_featured": 0,
        "colors": [
            {"name": "Sage Green", "hex": "#A9DFBF"},
            {"name": "Dusty Coral", "hex": "#EDBB99"}
        ],
        "sizes": ["S", "M", "L", "XL"],
        "description": "Chic Parisian style wrap dress with adjustable waist sash, flutter sleeves, and asymmetrical hemline tailored in fluid Japanese rayon.",
        "fabric": "100% Breathable Rayon",
        "care": "Cold machine wash. Hang dry in shade.",
        "stock": 19,
        "images": [
            "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1595777457583-95e059d581b8?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=800&q=80"
        ]
    },
    {
        "id": "prod-11",
        "name": "Terracotta Linen Trouser Set",
        "category": "coord-sets",
        "price": 1899,
        "original_price": 2399,
        "rating": 4.8,
        "reviews_count": 34,
        "is_new": 1,
        "is_featured": 0,
        "colors": [
            {"name": "Terracotta", "hex": "#D35400"},
            {"name": "Oatmeal Beige", "hex": "#F5EEF8"}
        ],
        "sizes": ["XS", "S", "M", "L", "XL"],
        "description": "Structured collar boxy overshirt with high-waist pleated wide leg pants. A modern wardrobe essential designed for effortless day-to-night transitions.",
        "fabric": "European Washed Linen",
        "care": "Machine wash cold with mild detergent.",
        "stock": 14,
        "images": [
            "https://images.unsplash.com/photo-1509631179647-0177331693ae?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?auto=format&fit=crop&w=800&q=80"
        ]
    },
    {
        "id": "prod-12",
        "name": "Artisan Filigree Choker Set",
        "category": "accessories",
        "price": 899,
        "original_price": 1299,
        "rating": 4.9,
        "reviews_count": 45,
        "is_new": 0,
        "is_featured": 0,
        "colors": [
            {"name": "Matte Gold", "hex": "#D4AC0D"},
            {"name": "Silver Oxidized", "hex": "#BDC3C7"}
        ],
        "sizes": ["Adjustable Dori"],
        "description": "Handcrafted temple filigree choker accompanied by matching drop jhumkas. 18k gold-tone micron plated with anti-tarnish protective lacquer.",
        "fabric": "Eco-brass alloy with Gold Micron Polish",
        "care": "Store away from moisture and perfume in an airtight pouch.",
        "stock": 25,
        "images": [
            "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1584917865442-de89df76afd3?auto=format&fit=crop&w=800&q=80",
            "https://images.unsplash.com/photo-1610030469983-98e550d6193c?auto=format&fit=crop&w=800&q=80"
        ]
    }
]

FIRST_NAMES = [
    "Ananya", "Priyanka", "Zainab", "Meera", "Rhea", "Aditi", "Pooja", "Deepika",
    "Sneha", "Tanvi", "Kavya", "Aishwarya", "Shruti", "Neha", "Divya", "Sanjana",
    "Fatima", "Amina", "Nisha", "Swati", "Roshni", "Tara", "Gauri", "Shreya",
    "Bhavna", "Kritika", "Isha", "Simran", "Preeti", "Sonal", "Radhika", "Pallavi"
]

LAST_NAMES = [
    "Deshmukh", "Sharma", "Fatima", "Krishnan", "Patel", "Verma", "Reddy", "Menon",
    "Kapoor", "Chopra", "Iyer", "Banerjee", "Bhat", "Rao", "Joshi", "Singhania",
    "Khan", "Nambiar", "Mehta", "Bose", "Nair", "Kulkarni", "Malhotra", "Hegde"
]

CITIES = ["Bengaluru", "Mumbai", "Delhi NCR", "Chennai", "Hyderabad", "Pune", "Kolkata", "Ahmedabad", "Jaipur", "Kochi"]
CATEGORIES = ["sarees", "kurtis", "dresses", "coord-sets", "hijabs", "accessories"]
DEVICES = ["Mobile (iOS)", "Mobile (Android)", "Desktop (Windows)", "Desktop (macOS)"]
PAYMENT_METHODS = ["UPI (Google Pay)", "UPI (PhonePe)", "Card (Visa)", "Card (Mastercard)", "Cash on Delivery"]


def seed_database():
    init_db()
    conn = get_db_connection()
    cursor = conn.cursor()

    # Clear existing tables for fresh seed
    for tbl in ["products", "customers", "events", "orders", "campaigns", "segments_metadata", "model_training_status"]:
        cursor.execute(f"DELETE FROM {tbl}")

    print("Seeding Products...")
    for p in CORE_PRODUCTS:
        cursor.execute("""
        INSERT INTO products (
            id, name, category, price, original_price, rating, reviews_count,
            is_new, is_featured, colors_json, sizes_json, description, fabric, care, stock, images_json, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            p["id"], p["name"], p["category"], p["price"], p["original_price"],
            p["rating"], p["reviews_count"], p["is_new"], p["is_featured"],
            json.dumps(p["colors"]), json.dumps(p["sizes"]), p["description"],
            p["fabric"], p["care"], p["stock"], json.dumps(p["images"]),
            datetime.now().isoformat()
        ))

    print("Seeding 120 Realistic Customers across RFM segments...")
    random.seed(42)  # For reproducible, high-quality demographic distribution
    customers = []
    
    # 5 intentional archetypes to guarantee meaningful ML clustering:
    # 0: High Value Customers (High spend, high freq, low recency)
    # 1: Loyal Customers (Moderate-high spend, high freq, low recency)
    # 2: Potential Customers (Recent visits, high engagement, 1-2 purchases)
    # 3: At Risk Customers (Past buyers who haven't returned in 40+ days)
    # 4: New / Low Engagement (Just 1 order or just browsing)
    
    for i in range(1, 121):
        cust_id = f"cust-{i}"
        fname = random.choice(FIRST_NAMES)
        lname = random.choice(LAST_NAMES)
        name = f"{fname} {lname}"
        email = f"{fname.lower()}.{lname.lower()}{i}@example.com"
        phone = f"+91 {random.randint(70000, 99999)} {random.randint(10000, 99999)}"
        city = random.choice(CITIES)
        pref_cat = random.choice(CATEGORIES)
        
        # 5 intentional archetypes yielding exactly 362 total orders:
        if i <= 20:
            # 1..20: High Value Customers (18*6 + 2*7 = 122 orders)
            tier = "Platinum Elite"
            total_orders = 7 if i in (1, 2) else 6
            avg_order_val = random.randint(3200, 5200)
            recency_days = random.randint(2, 12)
        elif i <= 50:
            # 21..50: Loyal Customers (30*4 = 120 orders)
            tier = "Gold Member"
            total_orders = 4
            avg_order_val = random.randint(2200, 3600)
            recency_days = random.randint(6, 22)
        elif i <= 80:
            # 51..80: Potential Customers (20*2 + 10*1 = 50 orders)
            tier = "Silver Member"
            total_orders = 1 if i > 70 else 2
            avg_order_val = random.randint(1500, 2600)
            recency_days = random.randint(1, 16)
        elif i <= 100:
            # 81..100: At Risk Customers (20*3 = 60 orders)
            tier = "Silver Member"
            total_orders = 3
            avg_order_val = random.randint(1800, 3100)
            recency_days = random.randint(45, 95)
        else:
            # 101..120: New / Low Engagement (10*1 + 10*0 = 10 orders)
            tier = "Silver Member"
            total_orders = 1 if i <= 110 else 0
            avg_order_val = random.randint(900, 1800) if total_orders > 0 else 0
            recency_days = random.randint(1, 28)

        total_spend = total_orders * avg_order_val
        created_at = (datetime.now() - timedelta(days=recency_days + random.randint(30, 180))).isoformat()

        customers.append({
            "id": cust_id,
            "name": name,
            "email": email,
            "phone": phone,
            "city": city,
            "loyalty_tier": tier,
            "preferred_category": pref_cat,
            "total_orders": total_orders,
            "total_spend": total_spend,
            "recency_days": recency_days,
            "avg_order_val": avg_order_val,
            "created_at": created_at
        })

        cursor.execute("""
        INSERT INTO customers (
            id, name, email, phone, city, loyalty_tier, segment_id, segment_name,
            preferred_category, total_orders, total_spend, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            cust_id, name, email, phone, city, tier, 0, "Unsegmented",
            pref_cat, total_orders, total_spend, created_at
        ))

    print("Seeding exactly 362 Real Orders mapped to customers & converting sessions...")
    order_count = 0
    event_count = 0
    now = datetime.now()

    # Seed 362 orders + associated purchase journey sessions
    for c in customers:
        if c["total_orders"] == 0:
            continue

        for ord_idx in range(c["total_orders"]):
            order_count += 1
            order_id = f"AURA-2026-{10000 + order_count}"
            order_days_ago = c["recency_days"] + (ord_idx * random.randint(12, 28))
            order_dt = now - timedelta(days=order_days_ago, minutes=random.randint(10, 1400))
            order_date = order_dt.strftime("%Y-%m-%d")

            # Pick primary product matching customer category preference
            cat_prods = [p for p in CORE_PRODUCTS if p["category"] == c["preferred_category"]]
            chosen_prod = random.choice(cat_prods if cat_prods else CORE_PRODUCTS)
            
            items = [
                {
                    "id": chosen_prod["id"],
                    "name": chosen_prod["name"],
                    "price": chosen_prod["price"],
                    "quantity": 1,
                    "size": chosen_prod["sizes"][0],
                    "color": chosen_prod["colors"][0]["name"]
                }
            ]

            if random.random() < 0.35:
                extra_prod = random.choice(CORE_PRODUCTS)
                if extra_prod["id"] != chosen_prod["id"]:
                    items.append({
                        "id": extra_prod["id"],
                        "name": extra_prod["name"],
                        "price": extra_prod["price"],
                        "quantity": 1,
                        "size": extra_prod["sizes"][0],
                        "color": extra_prod["colors"][0]["name"]
                    })

            subtotal = sum(it["price"] * it["quantity"] for it in items)
            discount = round(subtotal * 0.15) if random.random() < 0.35 else 0
            delivery = 0 if subtotal > 999 else 99
            total = max(0, subtotal - discount + delivery)
            payment = random.choice(PAYMENT_METHODS)
            status = "Delivered" if order_days_ago > 5 else random.choice(["Processing", "Shipped"])
            address = f"Flat {random.randint(101, 808)}, {c['name']} Residency, {c['city']}"

            cursor.execute("""
            INSERT INTO orders (
                id, customer_id, customer_name, customer_email, customer_phone,
                customer_address, items_json, subtotal, discount, delivery, total,
                payment_method, status, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                order_id, c["id"], c["name"], c["email"], c["phone"],
                address, json.dumps(items), subtotal, discount, delivery, total,
                payment, status, order_date
            ))

            # Journey session for this completed purchase:
            # page_view -> product_view -> add_to_cart -> checkout_started -> purchase_completed
            session_id = f"sess_ord_{order_count}"
            device = random.choice(DEVICES)
            base_time = order_dt

            # 1. page_view
            event_count += 1
            cursor.execute("""
            INSERT INTO events (session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                session_id, c["id"], "page_view", None, chosen_prod["category"],
                json.dumps({"source": "direct"}), device, (base_time - timedelta(minutes=24)).isoformat()
            ))

            # 2. product_view
            event_count += 1
            cursor.execute("""
            INSERT INTO events (session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                session_id, c["id"], "product_view", chosen_prod["id"], chosen_prod["category"],
                json.dumps({"price": chosen_prod["price"]}), device, (base_time - timedelta(minutes=18)).isoformat()
            ))

            # 3. add_to_cart
            event_count += 1
            cursor.execute("""
            INSERT INTO events (session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                session_id, c["id"], "add_to_cart", chosen_prod["id"], chosen_prod["category"],
                json.dumps({"price": chosen_prod["price"], "qty": 1}), device, (base_time - timedelta(minutes=12)).isoformat()
            ))

            # 4. checkout_started
            event_count += 1
            cursor.execute("""
            INSERT INTO events (session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                session_id, c["id"], "checkout_started", chosen_prod["id"], chosen_prod["category"],
                json.dumps({"subtotal": subtotal}), device, (base_time - timedelta(minutes=6)).isoformat()
            ))

            # 5. purchase_completed
            event_count += 1
            cursor.execute("""
            INSERT INTO events (session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                session_id, c["id"], "purchase_completed", chosen_prod["id"], chosen_prod["category"],
                json.dumps({"order_id": order_id, "total": total}), device, base_time.isoformat()
            ))

    print(f"Seeded exactly {order_count} orders with {event_count} purchase journey events.")

    # Seed 250 Dedicated Cart Abandonment Sessions
    # (Sessions with add_to_cart, but NO purchase_completed, giving realistic non-zero abandonment rate and top abandoned products)
    print("Seeding 250 Dedicated Cart Abandonment Sessions...")
    for ab_idx in range(1, 251):
        ab_session_id = f"sess_abandon_{ab_idx}"
        ab_prod = random.choice(CORE_PRODUCTS)
        ab_cust = random.choice(customers) if random.random() < 0.65 else None
        ab_cust_id = ab_cust["id"] if ab_cust else None
        ab_device = random.choice(DEVICES)
        ab_time = now - timedelta(days=random.randint(0, 40), minutes=random.randint(15, 1400))

        # 1. page_view
        event_count += 1
        cursor.execute("""
        INSERT INTO events (session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            ab_session_id, ab_cust_id, "page_view", None, ab_prod["category"],
            json.dumps({"source": "campaign" if random.random() < 0.5 else "organic"}), ab_device, (ab_time - timedelta(minutes=15)).isoformat()
        ))

        # 2. product_view
        event_count += 1
        cursor.execute("""
        INSERT INTO events (session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            ab_session_id, ab_cust_id, "product_view", ab_prod["id"], ab_prod["category"],
            json.dumps({"price": ab_prod["price"]}), ab_device, (ab_time - timedelta(minutes=10)).isoformat()
        ))

        # 3. add_to_cart (In cart, NOT purchased)
        event_count += 1
        cursor.execute("""
        INSERT INTO events (session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            ab_session_id, ab_cust_id, "add_to_cart", ab_prod["id"], ab_prod["category"],
            json.dumps({"price": ab_prod["price"], "abandoned": True}), ab_device, (ab_time - timedelta(minutes=5)).isoformat()
        ))

        # ~45% of abandoned sessions also initiated checkout before abandoning
        if random.random() < 0.45:
            event_count += 1
            cursor.execute("""
            INSERT INTO events (session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                ab_session_id, ab_cust_id, "checkout_started", ab_prod["id"], ab_prod["category"],
                json.dumps({"stage": "payment_selection"}), ab_device, ab_time.isoformat()
            ))

    # Add 350 General Telemetry Exploration Events
    # (wishlist adds, chatbot queries, category views, searches, recommendation clicks)
    print("Seeding 350 General Telemetry Exploration Events...")
    for _ in range(350):
        event_count += 1
        s_id = f"sess_explore_{random.randint(100000, 999999)}"
        c = random.choice(customers) if random.random() < 0.7 else None
        cid = c["id"] if c else None
        prod = random.choice(CORE_PRODUCTS)
        dev = random.choice(DEVICES)
        etime = (now - timedelta(days=random.randint(0, 45), minutes=random.randint(10, 1400))).isoformat()

        etype = random.choices(
            ["wishlist_add", "chatbot_query", "category_view", "search", "recommendation_clicked", "campaign_clicked"],
            weights=[25, 20, 20, 15, 12, 8]
        )[0]

        cursor.execute("""
        INSERT INTO events (session_id, customer_id, event_type, product_id, category, metadata_json, device, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            s_id, cid, etype, prod["id"], prod["category"],
            json.dumps({"query": f"Looking for elegant {prod['category']}" if etype == "chatbot_query" else "organic"}),
            dev, etime
        ))

    print(f"Total Telemetry Behavioral Events seeded: {event_count}.")

    print("Seeding Multi-Channel Marketing Campaigns (Instagram, WhatsApp, Facebook, Google Ads)...")
    campaigns_data = [
        {
            "id": "camp-1",
            "name": "Festive Silk & Saree Showcase",
            "platform": "Instagram",
            "target_segment": "High Value Customers",
            "category": "sarees",
            "product_id": "prod-3",
            "impressions": 48200,
            "clicks": 3840,
            "conversions": 218,
            "revenue": 544782.0,
            "spend": 42000.0,
            "status": "Active"
        },
        {
            "id": "camp-2",
            "name": "Chic Office Kurtis Collection",
            "platform": "Facebook",
            "target_segment": "Loyal Customers",
            "category": "kurtis",
            "product_id": "prod-1",
            "impressions": 28600,
            "clicks": 1940,
            "conversions": 124,
            "revenue": 161076.0,
            "spend": 21500.0,
            "status": "Active"
        },
        {
            "id": "camp-3",
            "name": "VIP Concierge WhatsApp Preview",
            "platform": "WhatsApp",
            "target_segment": "High Value Customers",
            "category": "accessories",
            "product_id": "prod-9",
            "impressions": 6400,
            "clicks": 1820,
            "conversions": 195,
            "revenue": 272805.0,
            "spend": 9200.0,
            "status": "Active"
        },
        {
            "id": "camp-4",
            "name": "New Season Floral & Midi Search",
            "platform": "Google Ads",
            "target_segment": "Potential Customers",
            "category": "dresses",
            "product_id": "prod-2",
            "impressions": 22400,
            "clicks": 1420,
            "conversions": 86,
            "revenue": 154714.0,
            "spend": 26000.0,
            "status": "Active"
        },
        {
            "id": "camp-5",
            "name": "Win-Back Privilege (At-Risk Special)",
            "platform": "Instagram",
            "target_segment": "At Risk Customers",
            "category": "coord-sets",
            "product_id": "prod-4",
            "impressions": 16800,
            "clicks": 1120,
            "conversions": 62,
            "revenue": 99138.0,
            "spend": 14500.0,
            "status": "Active"
        },
        {
            "id": "camp-6",
            "name": "WhatsApp Automated Cart Recovery",
            "platform": "WhatsApp",
            "target_segment": "At Risk Customers",
            "category": "dresses",
            "product_id": "prod-2",
            "impressions": 4800,
            "clicks": 1520,
            "conversions": 142,
            "revenue": 255458.0,
            "spend": 7800.0,
            "status": "Active"
        },
        {
            "id": "camp-7",
            "name": "Google Search Handloom Heritage",
            "platform": "Google Ads",
            "target_segment": "Potential Customers",
            "category": "sarees",
            "product_id": "prod-3",
            "impressions": 19500,
            "clicks": 1280,
            "conversions": 78,
            "revenue": 194922.0,
            "spend": 24000.0,
            "status": "Active"
        },
        {
            "id": "camp-8",
            "name": "Meta Dynamic Retargeting - Kurtis",
            "platform": "Facebook",
            "target_segment": "New / Low Engagement Customers",
            "category": "kurtis",
            "product_id": "prod-1",
            "impressions": 21000,
            "clicks": 1340,
            "conversions": 82,
            "revenue": 106518.0,
            "spend": 18000.0,
            "status": "Active"
        }
    ]

    for c in campaigns_data:
        cursor.execute("""
        INSERT INTO campaigns (
            id, name, platform, target_segment, category, product_id,
            impressions, clicks, conversions, revenue, spend, status, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            c["id"], c["name"], c["platform"], c["target_segment"],
            c["category"], c["product_id"], c["impressions"], c["clicks"],
            c["conversions"], c["revenue"], c["spend"], c["status"],
            datetime.now().isoformat()
        ))

    conn.commit()
    conn.close()
    print("Database seeding completed successfully!")

    # Auto-train ML Customer Segmentation Model
    print("Automatically running ML K-Means customer segmentation pipeline...")
    ml_result = train_customer_segmentation()
    print(f"ML Clustering complete: {ml_result.get('segments_count')} clusters formed, method: {ml_result.get('method')}, inertia: {ml_result.get('inertia')}.")


if __name__ == "__main__":
    seed_database()
