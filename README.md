# AURA BOUTIQUE — AI-Powered Digital Marketing Strategy for Small & Medium Enterprises (SMEs)

> **College Mini-Project Title:** *“AI-Powered Digital Marketing Strategy for Small and Medium Enterprises (SMEs)”*  
> **Brand Name:** **AURA BOUTIQUE**  
> **Tagline:** *“Elegance Designed for You”*  
> **Target Audience:** Small and Medium Fashion Enterprises (SMEs), Boutique Owners, and Digital Retailers

---

## 🌸 1. Project Overview

**AURA BOUTIQUE** is an end-to-end, full-stack e-commerce and machine-learning intelligence platform created specifically for small and medium fashion enterprises (SMEs). In competitive retail landscapes, SMEs typically lack access to enterprise-grade analytics, customer segmentation, dynamic personalization, and multi-channel campaign automation. 

AURA BOUTIQUE bridges this gap by marrying an **aesthetic luxury storefront** with a **real Python-powered Machine Learning backend**, delivering:
1. **Real-time Customer Telemetry Tracking:** Comprehensive behavioral tracking of customer journey events.
2. **Unsupervised Machine Learning Segmentation (K-Means):** Mathematical RFM + Engagement clustering to discover distinct consumer groups.
3. **Multi-Factor Product Recommendation Engine:** Algorithmic ranking taking into account segment affinity, product similarities, behavioral history, and popularity.
4. **Conversational AI Stylist (AURA Style Assistant):** Natural language intent parser delivering interactive, personalized product cards.
5. **Dynamic Marketing Analytics & Funnel Tracking:** Live calculation of conversion rates, cart abandonment, and customer lifetime value.
6. **Multi-Channel Campaign ROI Attribution:** Performance tracking across Instagram, WhatsApp, Facebook, and Google Ads.
7. **AI Content Studio:** Copywriting engine with dual-mode generation (Deterministic boutique engine + optional OpenAI API).

---

## 🎯 2. Problem Statement

Small and Medium Fashion Enterprises face major hurdles in digital commerce:
- **Generic Marketing Strategies:** SMEs often blast identical discounts and social media ads to all customers, leading to low Return on Ad Spend (ROAS).
- **Data Fragmentation:** Store visits, product page views, cart drops, and purchases are rarely unified into actionable behavioral profiles.
- **Lack of Personalization:** Rule-based storefronts cannot tailor collections to individual consumer tastes and purchasing power.
- **High Cart Abandonment:** Boutique retailers lose between 60% and 80% of initiated checkouts without diagnostic insights into why or which customer segments drop off.
- **Heavy Enterprise Tool Costs:** Platforms like Salesforce Marketing Cloud or Adobe Experience Platform are financially out of reach for SMEs.

AURA BOUTIQUE solves these problems by providing an open, lightweight, yet mathematically rigorous AI/ML marketing framework built with Python, SQLite, scikit-learn, and Vanilla JavaScript.

---

## 💡 3. Project Objectives

- **Implement Real Telemetry Tracking:** Capture explicit and implicit consumer interactions (`page_view`, `product_view`, `search`, `add_to_cart`, `checkout_started`, `purchase_completed`, `chatbot_query`).
- **Deploy Unsupervised ML Segmentation:** Extract RFM (Recency, Frequency, Monetary) and behavioral engagement vectors, cluster customers using K-Means, and empirically derive human-interpretable segment profiles.
- **Deliver Personalized Product Discovery:** Combine behavioral vectors, content similarity, and segment preferences into an actionable recommendation score.
- **Automate Multi-Channel Marketing Copy:** Generate tailored captions, hashtags, and CTAs across Instagram, WhatsApp, Facebook, and Google Ads.
- **Ensure Graceful Offline & Sandbox Capabilities:** Maintain continuous operation via safe caching and fallback mechanisms so the boutique storefront remains functional even if the backend or external APIs are unavailable.

---

## 🏗️ 4. System Architecture

```mermaid
graph TD
    subgraph Client [Customer & Admin Frontend]
        Storefront["Luxury Boutique Storefront<br/>(Catalog, Filters, Cart, Checkout)"]
        Chatbot["AURA Style Assistant<br/>(Conversational Recommendation)"]
        AdminDashboard["AI Marketing & Admin Hub<br/>(KPIs, Charts, ML Studio)"]
    end

    subgraph APILayer [JavaScript API Layer - js/api.js]
        APIClient["AuraAPI Client<br/>(REST calls, Timeout handling, Offline localStorage fallback)"]
    end

    subgraph BackendServer [Python Flask Backend - backend/app.py]
        Routes["REST Blueprints<br/>(/api/products, /api/events, /api/segments, etc.)"]
        Telemetry["Telemetry Tracker<br/>(routes/events.py)"]
        AnalyticsEngine["Analytics Service<br/>(Funnel, KPIs, Abandonment, Insights)"]
        MLPipeline["ML Segmentation Engine<br/>(scikit-learn KMeans, Feature Extraction)"]
        RecEngine["Recommendation Service<br/>(Multi-Factor Scoring + NLP Parser)"]
        ContentStudio["Content Generation Service<br/>(Deterministic Engine + OpenAI API)"]
        CampaignTracker["Campaign Tracker<br/>(CTR, CVR, Spend, Revenue, ROI)"]
    end

    subgraph Database [SQLite Storage - aura_boutique.db]
        DB_Products[(products)]
        DB_Customers[(customers)]
        DB_Events[(events)]
        DB_Orders[(orders)]
        DB_Campaigns[(campaigns)]
        DB_Segments[(segments_metadata)]
    end

    Storefront -->|Telemetry & Actions| APIClient
    Chatbot -->|Conversational Queries| APIClient
    AdminDashboard -->|Analytics & Retraining| APIClient

    APIClient -->|HTTP / JSON Requests| Routes
    Routes --> Telemetry
    Routes --> AnalyticsEngine
    Routes --> MLPipeline
    Routes --> RecEngine
    Routes --> ContentStudio
    Routes --> CampaignTracker

    Telemetry --> DB_Events
    AnalyticsEngine --> DB_Events
    AnalyticsEngine --> DB_Orders
    MLPipeline --> DB_Customers
    MLPipeline --> DB_Events
    MLPipeline --> DB_Orders
    MLPipeline --> DB_Segments
    RecEngine --> DB_Products
    RecEngine --> DB_Events
    CampaignTracker --> DB_Campaigns
```

---

## 🛠️ 5. Technology Stack

| Layer | Technologies Used |
| :--- | :--- |
| **Frontend Framework** | HTML5 Semantic Architecture, Vanilla JavaScript (ES6+), CSS3 Modular Variables |
| **Design System** | Luxury Boutique Palette (Soft Cream `#FAF8F5`, Charcoal `#242120`, Rose `#C98A8A`, Gold `#C5A265`), Fonts (*Playfair Display*, *Plus Jakarta Sans*) |
| **Data Visualization** | Chart.js 4.4.x (Footfall trend, category sales, acquisition ROI, funnel progression) |
| **Backend Framework** | Python 3.10+ / 3.14, Flask 3.1.x, Flask-CORS |
| **Database** | SQLite 3 (Lightweight, serverless relational database for local development & demonstration) |
| **Machine Learning** | `scikit-learn` (KMeans clustering, StandardScaler), `pandas`, `numpy`, `scipy` |
| **NLP & Content AI** | Natural language regex-intent tokenizer, rule-based recommendation fallback, optional OpenAI GPT API integration via `.env` |
| **Architecture** | RESTful JSON API with asynchronous fetch, client-side caching, and offline fallback |

---

## 🗄️ 6. Database Schema

The SQLite database (`backend/aura_boutique.db`) features normalized tables with relational foreign keys:

1. **`products`**: `id` (PK), `name`, `category`, `price`, `rating`, `reviews`, `sizes`, `colors`, `fabric`, `badge`, `in_stock`, `tags`, `image`, `description`.
2. **`customers`**: `id` (PK), `name`, `email`, `phone`, `segment_label`, `loyalty_tier`, `created_at`.
3. **`events`**: `id` (PK, AUTOINCREMENT), `customer_id`, `session_id`, `event_type`, `product_id`, `category`, `metadata`, `device`, `timestamp`.
4. **`orders`**: `id` (PK, e.g. `AURA-2026-XXXXX`), `customer_id`, `customer_name`, `email`, `phone`, `shipping_address`, `items`, `subtotal`, `discount`, `shipping_fee`, `total_amount`, `payment_method`, `payment_status`, `order_status`, `created_at`.
5. **`campaigns`**: `id` (PK), `campaign_name`, `platform`, `target_segment`, `product_category`, `budget`, `spend`, `impressions`, `clicks`, `conversions`, `revenue`, `status`, `start_date`, `end_date`.
6. **`segments_metadata`**: `id` (PK), `segment_name`, `customer_count`, `avg_spending`, `purchase_frequency`, `engagement_level`, `preferred_category`, `recommended_strategy`, `preferred_channel`, `recommended_content`, `updated_at`.
7. **`model_training_status`**: `id` (PK), `model_type`, `status`, `num_samples`, `num_clusters`, `inertia`, `trained_at`, `notes`.

---

## 🤖 7. Machine Learning Customer Segmentation (Phase 4)

### Feature Extraction Pipeline
Customer records are aggregated with all relational order and behavioral event rows to construct 7 continuous behavioral features per customer:

$$\vec{X}_i = [R_i, F_i, M_i, V_i, C_i, AOV_i, E_i]$$

Where:
- **$R_i$ (Recency):** Days elapsed since the customer's last purchase or interaction ($R_i = \max(0, \text{Days Since Last Activity})$).
- **$F_i$ (Frequency):** Total count of completed purchase transactions.
- **$M_i$ (Monetary Value):** Cumulative spending across all fulfilled orders (in ₹).
- **$V_i$ (Product Views):** Cumulative count of `product_view` events triggered by the customer.
- **$C_i$ (Cart Additions):** Cumulative count of `add_to_cart` events.
- **$AOV_i$ (Average Order Value):** $M_i / F_i$ (or $0$ if $F_i = 0$).
- **$E_i$ (Engagement Frequency):** Total telemetry events logged for this customer.

### Standardization & K-Means Clustering
Features are standardized using z-score normalization ($z = \frac{x - \mu}{\sigma}$) to prevent high-magnitude monetary figures from dominating low-magnitude frequency features:

```python
scaler = StandardScaler()
X_scaled = scaler.fit_transform(feature_matrix)
kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
cluster_labels = kmeans.fit_predict(X_scaled)
```

### Empirical Centroid Analysis (Non-Random Segment Labeling)
Clusters are not arbitrarily tagged. The algorithm evaluates the centroid coordinates $\mu_k$ across Monetary, Frequency, Recency, and Engagement to assign data-driven labels:

1. **High Value Customers:** High spending ($M \gg \bar{M}$), high order frequency ($F > 3$), moderate recency.
2. **Loyal Customers:** Frequent buyers ($F \ge 2$), high engagement, regular repeat visits.
3. **Potential Customers:** High views ($V \gg 0$) and cart additions ($C > 0$), low purchase frequency ($F \le 1$), very recent activity.
4. **At Risk Customers:** Significant past spending ($M > 0$), but high recency ($R > 45 \text{ days}$ without visits).
5. **New / Low Engagement Customers:** Low frequency, minimal visits, recent signups.

Each segment is automatically linked to:
- **Recommended Strategy** (e.g., VIP preview events, abandon recovery, win-back incentives).
- **Preferred Channel** (Instagram, WhatsApp, Email, Google Ads).
- **Recommended Content** (Artisanal luxury showcase, limited-time flash discount).

---

## 🎯 8. Multi-Factor Product Recommendation Engine (Phase 5)

The recommendation engine ranks all catalog products for any customer session using a composite scoring function:

$$\text{RecommendationScore}(u, p) = S_{\text{cat}}(u, p) + S_{\text{sim}}(u, p) + S_{\text{hist}}(u, p) + S_{\text{pop}}(p) + S_{\text{seg}}(u, p)$$

Where:
- **$S_{\text{cat}}$ (Category Preference, 0 to 35 pts):** Match with the customer's historically preferred category.
- **$S_{\text{sim}}$ (Content Similarity, 0 to 25 pts):** Attribute matching (fabric, color palette, tags, price bracket) with products previously viewed or favorited.
- **$S_{\text{hist}}$ (Previous Behavior, 0 to 20 pts):** Additional weight if the product is in the customer's wishlist or previously abandoned cart.
- **$S_{\text{pop}}$ (Popularity Score, 0 to 15 pts):** Normalized customer rating ($\star$), view count, and conversion rate.
- **$S_{\text{seg}}$ (Segment Preference, 0 to 15 pts):** Affinity bonus matching the product's price tier to the purchasing profile of the customer's ML cluster.

### Conversational NLP Stylist (AURA Style Assistant)
The chatbot extracts occasion tags, fashion aesthetics, price constraints, and category filters from free-form user text (e.g., *"Show me wedding sarees under 15000"* or *"What can I wear for office?"*). It delivers natural language responses paired with dynamic, clickable product recommendation cards directly inside the conversation stream.

---

## 📊 9. Marketing Analytics & Funnel Methodology

All dashboard metrics are dynamically computed from stored SQLite rows:

- **Total Unique Visitors:** $N_{\text{visitors}} = |\text{Unique Session IDs}|$
- **Conversion Rate:** $\text{CVR} = \frac{\text{Completed Orders}}{N_{\text{visitors}}} \times 100\%$
- **Average Order Value (AOV):** $\text{AOV} = \frac{\sum \text{Order Totals}}{N_{\text{orders}}}$
- **Cart Abandonment Rate:**
  $$\text{Abandonment Rate} = \frac{N_{\text{Add To Cart}} - N_{\text{Completed Orders}}}{N_{\text{Add To Cart}}} \times 100\%$$
- **Click-Through Rate (CTR):** $\text{CTR} = \frac{\text{Clicks}}{\text{Impressions}} \times 100\%$
- **Return on Investment (ROI):** $\text{ROI} = \frac{\text{Revenue} - \text{Spend}}{\text{Spend}} \times 100\%$

---

## 🔌 10. REST API Specification

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/health` | Backend status, database connectivity, and ML model status |
| `GET` | `/api/products` | Retrieve active products with category, price, and fabric filters |
| `POST` | `/api/products` | Create a new catalog product (Admin) |
| `PUT` | `/api/products/<id>` | Update an existing product |
| `DELETE` | `/api/products/<id>` | Remove product from inventory |
| `GET` | `/api/customers` | List all customer profiles with RFM metrics and ML segments |
| `GET` | `/api/customers/<id>` | Get complete customer profile, order history, and telemetry |
| `POST` | `/api/events` | Log customer behavioral telemetry (`product_view`, `cart_add`, etc.) |
| `GET` | `/api/orders` | Fetch orders feed with status filtering |
| `POST` | `/api/orders` | Create a new customer order from checkout |
| `PUT` | `/api/orders/<id>/status` | Update order fulfillment status (*Processing*, *Shipped*, *Delivered*) |
| `GET` | `/api/analytics` | Core marketing KPIs (Visitors, Views, AOV, Conversion, Revenue) |
| `GET` | `/api/analytics/funnel` | 5-stage conversion funnel data with drop-off rates |
| `GET` | `/api/analytics/charts` | Live Chart.js telemetry (Weekly trend, category sales, acquisition) |
| `GET` | `/api/analytics/products` | Product performance breakdown (Views, Carts, Purchases, Status) |
| `GET` | `/api/analytics/cart-abandonment` | Pending abandoned carts, affected items, and recovery strategies |
| `GET` | `/api/segments` | Retrieve ML cluster profiles, customer counts, and marketing strategies |
| `POST` | `/api/segments/train` | Trigger real scikit-learn K-Means model retraining |
| `GET` | `/api/recommendations/<id>` | Get ranked product recommendations for a customer |
| `POST` | `/api/chatbot` | Process conversational natural language queries with product cards |
| `GET` | `/api/marketing/insights` | Dynamic, rule-derived AI strategic observations and recommendations |
| `POST` | `/api/marketing/generate-content`| Generate targeted social copy (Instagram, WhatsApp, Facebook, Google Ads) |
| `GET` | `/api/campaigns` | List active digital marketing campaigns with live CTR, CVR, and ROI |
| `POST` | `/api/campaigns` | Launch or schedule a new multi-channel marketing campaign |

---

## 🚀 11. Installation & Setup Guide

### Prerequisites
- **Operating System:** Windows 10/11, macOS, or Linux
- **Python:** Python 3.10, 3.11, 3.12, 3.13, or 3.14
- **Web Browser:** Google Chrome, Microsoft Edge, Mozilla Firefox, or Apple Safari

### Step 1: Clone or Open the Repository
```powershell
cd m:\aura-boutique
```

### Step 2: Install Python Dependencies
Install the required packages using Python's package manager:
```powershell
py -m pip install -r backend/requirements.txt
```
*(On macOS/Linux, replace `py` with `python3`)*

Packages installed:
- `Flask==3.1.3`
- `flask-cors==6.0.5`
- `scikit-learn==1.9.1`
- `pandas==3.0.6`
- `numpy==2.5.3`
- `scipy==1.18.1`

### Step 3: Seed Database (First-Time Only)
The project comes with a pre-seeded database containing **12 products, 120 RFM customers, 360+ orders, 1,500+ behavioral events, and 5 campaigns**. If you ever wish to re-seed:
```powershell
py backend/data/seed_data.py
```

### Step 4: Configure Environment Variables (Optional)
The system includes `.env.example`. Copy it to `.env`:
```powershell
copy .env.example .env
```
Default `.env` configuration:
```ini
FLASK_ENV=development
DATABASE_URL=sqlite:///aura_boutique.db
PORT=5000
AI_API_KEY=
INSTAGRAM_ACCESS_TOKEN=
FACEBOOK_ACCESS_TOKEN=
WHATSAPP_ACCESS_TOKEN=
```
> **Note:** If `AI_API_KEY` is left blank, the application automatically uses its built-in **Deterministic SME Boutique Engine**, generating high-converting copy without requiring paid API keys!

### Step 5: Start the Python Backend
```powershell
py backend/app.py
```
Output:
```
[*] AURA BOUTIQUE AI Engine running at http://127.0.0.1:5000
 * Serving Flask app 'app'
 * Running on http://127.0.0.1:5000
```

### Step 6: Launch the Web Application
Open your browser and navigate to:
```
http://127.0.0.1:5000
```
*(Or open `index.html` directly in your browser. The frontend automatically detects the running backend or falls back seamlessly to offline demo mode).*

---

## 🧪 12. Verification & Automated Test Suite

A comprehensive test script is included to validate all 17 backend endpoints, ML clustering, recommendation scoring, and data persistence:

```powershell
py backend/test_api.py
```

### Test Output:
```
=== STARTING FULL SUITE TEST ===
[PASS] 1. Health check: Live ML Backend & Database Active
[PASS] 2. Products endpoint: 12 active products
[PASS] 3. Customers endpoint: 121 customers retrieved
[PASS] 4. Event tracking: Event ID recorded
[PASS] 5. Orders endpoint: orders retrieved
[PASS] 6. Order creation: AURA-2026-XXXXX created
[PASS] 7. Analytics KPIs: Real metrics verified
[PASS] 8. Marketing Funnel: 5 stages verified
[PASS] 9. Chart.js Feeds: Weekly footfall, Category revenue, Channel ROI verified
[PASS] 10. Product Analytics: Popularity scores and statuses verified
[PASS] 11. Cart Abandonment: Metrics and recovery recommendations verified
[PASS] 12. ML Segmentation: 5 clusters retrieved (High Value, Loyal, Potential, etc.)
[PASS] 13. ML Model Retraining: scikit-learn KMeans retraining verified
[PASS] 14. Personalized Recommendations: Ranked items returned
[PASS] 15. AI Style Assistant: Dynamic product cards returned
[PASS] 16. AI Content Generator: Multi-channel copy generated
[PASS] 17. Campaigns: Multi-channel ROI and CTR verified

=== ALL 17 SYSTEM & PIPELINE TESTS PASSED PERFECTLY ===
```

---

## 🔒 13. Security & Safe Demonstrations

1. **No Hardcoded Secrets:** All secret keys and tokens are loaded strictly via environment variables.
2. **Demo Mode for External APIs:** External payment gateways (Razorpay, Stripe) and social platforms (Meta Graph API, WhatsApp Cloud API) are marked as **Sandbox / Demo Mode** when credentials are not configured, preventing misleading claims while keeping the UI fully interactive.
3. **Fail-Safe Offline Mode:** The frontend service layer (`js/api.js`) automatically caches state in `localStorage`. If the backend process is stopped, the storefront continues to browse, filter, cart, and checkout seamlessly.

---

## 🎓 14. College Project Demonstration Script

When presenting this project to examiners or professors:

1. **Storefront & Telemetry (Phase 1 & 3):**
   - Show the luxury storefront with Playfair Display typography and gold accents.
   - Filter by *Kurtis*, adjust price sliders, and open a product modal to demonstrate the interactive **Size Guide**.
   - Note that every click automatically logs a structured event (`product_view`, `category_view`) into SQLite.
2. **Conversational Stylist Assistant (Phase 5):**
   - Click the AURA Style Assistant widget in the bottom right corner.
   - Type *"I need something elegant for a wedding"* or *"What can I wear for office?"*.
   - Point out how the NLP engine extracts context and embeds interactive product cards right inside the chat bubble.
3. **Checkout & Order Flow (Phase 16):**
   - Add a product to the cart, apply discount code `AURA15`, and complete checkout using simulated UPI / QR.
   - Highlight the confetti animation and instant order generation (`AURA-2026-XXXXX`).
4. **AI Marketing Hub & KPIs (Phase 6, 7, 8):**
   - Switch to the Admin Hub via the top navigation.
   - Demonstrate the real-time KPI cards (Visitors, Conversion Rate, AOV, Abandonment Rate) calculated from the database.
   - Review the Chart.js visual graphs (Funnel drop-off, Channel ROI, Category sales).
5. **Machine Learning Customer Segmentation (Phase 4 & 11):**
   - Navigate to the **"ML Customer Segmentation"** tab.
   - Explain the 5 K-Means clusters (*High Value*, *Loyal*, *Potential*, *At Risk*, *New / Low Engagement*).
   - Click **"Retrain ML Model"** to show live scikit-learn re-clustering with updated inertia and cluster counts.
6. **Multi-Channel Campaign Performance & Cart Abandonment (Phase 8 & 14):**
   - Inspect the **Funnel & Abandonment** tab to view abandoned carts and automated recovery advice.
   - Inspect the **Campaign Performance** tab to show live CTR, CVR, and ROI across Instagram, WhatsApp, Facebook, and Google Ads.
7. **AI Content Studio (Phase 10):**
   - Switch to the Content Generator, select a product and marketing channel, and generate instantaneous, high-converting social media copy with hashtags and CTAs.

---

## ⚠️ 15. Limitations & Future Enhancements

### Current Limitations:
- **Single-Node SQLite:** Suitable for demonstrations and local SME deployments; production multi-tenant environments would benefit from PostgreSQL.
- **External Social APIs:** Meta Graph and WhatsApp Cloud APIs operate in sandbox/demo mode without live business account credentials.

### Future Enhancements:
- **Deep Learning Embeddings:** Integrate vision-language models (e.g., CLIP) for visual similarity matching based on fabric patterns and textures.
- **Automated WhatsApp Follow-ups:** Trigger automated abandoned-cart recovery messages via official WhatsApp Business webhook triggers.
- **A/B Testing Framework:** Native split-testing module for comparing different ad copies and promotional discounts.

---

## 📜 License & Acknowledgments

- Developed for academic research on **"AI-Powered Digital Marketing Strategy for Small and Medium Enterprises (SMEs)"**.
- Designed and built with luxury boutique aesthetics, ethical machine learning, and clean architectural principles.
