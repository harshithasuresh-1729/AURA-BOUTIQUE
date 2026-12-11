"""
AURA BOUTIQUE - Backend Flask Server
AI-Powered Digital Marketing Strategy for Small and Medium Enterprises (SMEs)
"""

import os
import sys
from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS

# Add current and parent dir to path
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.abspath(os.path.join(CURRENT_DIR, ".."))
for p in [PARENT_DIR, CURRENT_DIR]:
    if p not in sys.path:
        sys.path.insert(0, p)

try:
    from backend.database import get_db_connection, DB_PATH
    from backend.data.seed_data import seed_database
    from backend.ml.segmentation import train_customer_segmentation

    # Import Route Blueprints
    from backend.routes.products import products_bp
    from backend.routes.customers import customers_bp
    from backend.routes.events import events_bp
    from backend.routes.orders import orders_bp
    from backend.routes.analytics import analytics_bp
    from backend.routes.segments import segments_bp
    from backend.routes.recommendations import recommendations_bp
    from backend.routes.marketing import marketing_bp
    from backend.routes.campaigns import campaigns_bp
except ImportError:
    from database import get_db_connection, DB_PATH  # type: ignore
    from data.seed_data import seed_database  # type: ignore
    from ml.segmentation import train_customer_segmentation  # type: ignore

    # Import Route Blueprints
    from routes.products import products_bp  # type: ignore
    from routes.customers import customers_bp  # type: ignore
    from routes.events import events_bp  # type: ignore
    from routes.orders import orders_bp  # type: ignore
    from routes.analytics import analytics_bp  # type: ignore
    from routes.segments import segments_bp  # type: ignore
    from routes.recommendations import recommendations_bp  # type: ignore
    from routes.marketing import marketing_bp  # type: ignore
    from routes.campaigns import campaigns_bp  # type: ignore

app = Flask(__name__, static_folder=PARENT_DIR)
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Register blueprints
app.register_blueprint(products_bp)
app.register_blueprint(customers_bp)
app.register_blueprint(events_bp)
app.register_blueprint(orders_bp)
app.register_blueprint(analytics_bp)
app.register_blueprint(segments_bp)
app.register_blueprint(recommendations_bp)
app.register_blueprint(marketing_bp)
app.register_blueprint(campaigns_bp)


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy",
        "project": "AURA BOUTIQUE — AI-Powered Digital Marketing Strategy for SMEs",
        "mode": "Live ML Backend & Database Active",
        "database": "SQLite",
        "version": "2.0.0"
    })


# Serve Static Frontend when accessed via Flask server directly
@app.route("/", methods=["GET"])
def serve_index():
    return send_from_directory(PARENT_DIR, "index.html")


@app.route("/<path:path>", methods=["GET"])
def serve_static(path):
    if os.path.exists(os.path.join(PARENT_DIR, path)):
        return send_from_directory(PARENT_DIR, path)
    return jsonify({"error": "Resource not found"}), 404


def bootstrap_database():
    """Initializes schema, seeds realistic data, and trains initial ML segmentation model."""
    if not os.path.exists(DB_PATH):
        print("Database not found. Initializing, seeding, and auto-training ML model...")
        seed_database()
        train_customer_segmentation()
    else:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) as count FROM products")
        p_count = cursor.fetchone()["count"]
        cursor.execute("SELECT COUNT(*) as count FROM segments_metadata")
        s_count = cursor.fetchone()["count"]
        conn.close()
        if p_count == 0:
            print("Database empty. Seeding and auto-training ML model...")
            seed_database()
            train_customer_segmentation()
        elif s_count == 0:
            print("Customer segments not trained. Auto-training K-Means clustering...")
            train_customer_segmentation()


if __name__ == "__main__":
    bootstrap_database()
    port = int(os.environ.get("PORT", 5000))
    print(f"[*] AURA BOUTIQUE AI Engine running at http://127.0.0.1:{port}")
    app.run(host="127.0.0.1", port=port, debug=False)
