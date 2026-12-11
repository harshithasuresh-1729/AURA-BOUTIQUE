"""
AURA BOUTIQUE - Machine Learning Customer Segmentation Routes
GET  /api/segments (retrieves cluster profiles & strategy recommendations)
POST /api/segments/train (triggers scikit-learn / pure K-Means training)
GET  /api/segments/status (returns telemetry on training health)
"""

from flask import Blueprint, jsonify

try:
    from backend.database import get_db_connection
    from backend.ml.segmentation import train_customer_segmentation
    from backend.models import row_to_dict
except ImportError:
    from database import get_db_connection  # type: ignore # noqa: E402
    from ml.segmentation import train_customer_segmentation  # type: ignore # noqa: E402
    from models import row_to_dict  # type: ignore # noqa: E402

segments_bp = Blueprint("segments", __name__)


@segments_bp.route("/api/segments", methods=["GET"])
def get_segments():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM segments_metadata ORDER BY avg_spending DESC")
    rows = cursor.fetchall()

    cursor.execute("SELECT * FROM model_training_status ORDER BY id DESC LIMIT 1")
    last_status = cursor.fetchone()
    conn.close()

    segments = [row_to_dict(r) for r in rows]
    return jsonify({
        "success": True,
        "count": len(segments),
        "segments": segments,
        "modelStatus": row_to_dict(last_status) if last_status else None
    })


@segments_bp.route("/api/segments/train", methods=["POST"])
def run_training():
    result = train_customer_segmentation()
    status_code = 200 if result.get("success") else 500
    return jsonify(result), status_code


@segments_bp.route("/api/segments/status", methods=["GET"])
def get_training_status():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM model_training_status ORDER BY id DESC LIMIT 5")
    rows = cursor.fetchall()
    conn.close()

    history = [row_to_dict(r) for r in rows]
    return jsonify({"success": True, "history": history})
