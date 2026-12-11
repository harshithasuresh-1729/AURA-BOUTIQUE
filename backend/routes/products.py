"""
AURA BOUTIQUE - Products API Routes
GET /api/products
POST /api/products
PUT /api/products/<id>
DELETE /api/products/<id>
"""

import json
from datetime import datetime
from flask import Blueprint, request, jsonify

try:
    from backend.database import get_db_connection
    from backend.models import row_to_dict
except ImportError:
    from database import get_db_connection  # type: ignore # noqa: E402
    from models import row_to_dict  # type: ignore # noqa: E402

products_bp = Blueprint("products", __name__)


@products_bp.route("/api/products", methods=["GET"])
def get_products():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products ORDER BY is_featured DESC, price DESC")
    rows = cursor.fetchall()
    conn.close()

    products = []
    for r in rows:
        p = row_to_dict(r)
        products.append(p)

    return jsonify({"success": True, "count": len(products), "products": products})


@products_bp.route("/api/products/<product_id>", methods=["GET"])
def get_product(product_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
    row = cursor.fetchone()
    conn.close()

    if not row:
        return jsonify({"success": False, "error": "Product not found"}), 404

    return jsonify({"success": True, "product": row_to_dict(row)})


@products_bp.route("/api/products", methods=["POST"])
def add_product():
    data = request.get_json() or {}
    if not data.get("name") or not data.get("price"):
        return jsonify({"success": False, "error": "Product name and price are required."}), 400

    pid = data.get("id") or f"prod-{int(datetime.now().timestamp() * 1000)}"
    name = data.get("name")
    category = data.get("category", "kurtis")
    price = int(data.get("price"))
    original_price = int(data.get("original_price") or round(price * 1.3))
    rating = float(data.get("rating", 5.0))
    reviews_count = int(data.get("reviews_count", 0))
    is_new = 1 if data.get("is_new", True) else 0
    is_featured = 1 if data.get("is_featured", False) else 0

    colors = data.get("colors") or [{"name": "Signature Tone", "hex": "#C5A265"}]
    sizes = data.get("sizes") or ["XS", "S", "M", "L", "XL"]
    description = data.get("description", "Exquisite handcrafted boutique piece.")
    fabric = data.get("fabric", "Handcrafted Silk Blend")
    care = data.get("care", "Dry clean recommended.")
    stock = int(data.get("stock", 20))
    images = data.get("images") or ["https://images.unsplash.com/photo-1610030469983-98e550d6193c?auto=format&fit=crop&w=800&q=80"]

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO products (
        id, name, category, price, original_price, rating, reviews_count,
        is_new, is_featured, colors_json, sizes_json, description, fabric, care, stock, images_json, created_at
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        pid, name, category, price, original_price, rating, reviews_count,
        is_new, is_featured, json.dumps(colors), json.dumps(sizes), description,
        fabric, care, stock, json.dumps(images), datetime.now().isoformat()
    ))
    conn.commit()
    conn.close()

    return jsonify({"success": True, "message": "Product created successfully", "product_id": pid}), 201


@products_bp.route("/api/products/<product_id>", methods=["PUT"])
def update_product(product_id):
    data = request.get_json() or {}
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM products WHERE id = ?", (product_id,))
    if not cursor.fetchone():
        conn.close()
        return jsonify({"success": False, "error": "Product not found"}), 404

    # Build update dynamic query
    fields = []
    values = []
    for key in ["name", "category", "price", "original_price", "fabric", "care", "stock", "description"]:
        if key in data:
            fields.append(f"{key} = ?")
            values.append(data[key])

    if "colors" in data:
        fields.append("colors_json = ?")
        values.append(json.dumps(data["colors"]))
    if "sizes" in data:
        fields.append("sizes_json = ?")
        values.append(json.dumps(data["sizes"]))
    if "images" in data:
        fields.append("images_json = ?")
        values.append(json.dumps(data["images"]))

    if fields:
        values.append(product_id)
        cursor.execute(f"UPDATE products SET {', '.join(fields)} WHERE id = ?", values)
        conn.commit()

    conn.close()
    return jsonify({"success": True, "message": "Product updated successfully"})


@products_bp.route("/api/products/<product_id>", methods=["DELETE"])
def delete_product(product_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM products WHERE id = ?", (product_id,))
    conn.commit()
    conn.close()
    return jsonify({"success": True, "message": f"Product {product_id} deleted."})
