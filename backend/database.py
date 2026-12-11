"""
AURA BOUTIQUE - Database Management & Connection Module
Uses SQLite with optimized row factories and automated schema initialization.
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "aura_boutique.db")


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    # 1. Products Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        price INTEGER NOT NULL,
        original_price INTEGER,
        rating REAL DEFAULT 5.0,
        reviews_count INTEGER DEFAULT 0,
        is_new INTEGER DEFAULT 1,
        is_featured INTEGER DEFAULT 0,
        colors_json TEXT,
        sizes_json TEXT,
        description TEXT,
        fabric TEXT,
        care TEXT,
        stock INTEGER DEFAULT 15,
        images_json TEXT,
        created_at TEXT
    )
    """)

    # 2. Customers Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        phone TEXT,
        city TEXT,
        loyalty_tier TEXT DEFAULT 'Silver Member',
        segment_id INTEGER DEFAULT 0,
        segment_name TEXT DEFAULT 'New / Low Engagement',
        preferred_category TEXT DEFAULT 'Sarees',
        total_orders INTEGER DEFAULT 0,
        total_spend REAL DEFAULT 0,
        created_at TEXT
    )
    """)

    # 3. Customer Behavior Events Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        session_id TEXT,
        customer_id TEXT,
        event_type TEXT NOT NULL,
        product_id TEXT,
        category TEXT,
        metadata_json TEXT,
        device TEXT DEFAULT 'Desktop',
        timestamp TEXT NOT NULL
    )
    """)

    # Index for fast analytics queries
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_events_type ON events(event_type)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_events_customer ON events(customer_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_events_product ON events(product_id)")

    # 4. Orders Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id TEXT PRIMARY KEY,
        customer_id TEXT,
        customer_name TEXT NOT NULL,
        customer_email TEXT NOT NULL,
        customer_phone TEXT,
        customer_address TEXT,
        items_json TEXT NOT NULL,
        subtotal REAL NOT NULL,
        discount REAL DEFAULT 0,
        delivery REAL DEFAULT 0,
        total REAL NOT NULL,
        payment_method TEXT NOT NULL,
        status TEXT DEFAULT 'Processing',
        created_at TEXT NOT NULL
    )
    """)

    # 5. Campaigns Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS campaigns (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        platform TEXT NOT NULL,
        target_segment TEXT NOT NULL,
        category TEXT,
        product_id TEXT,
        impressions INTEGER DEFAULT 0,
        clicks INTEGER DEFAULT 0,
        conversions INTEGER DEFAULT 0,
        revenue REAL DEFAULT 0,
        spend REAL DEFAULT 0,
        status TEXT DEFAULT 'Active',
        created_at TEXT NOT NULL
    )
    """)

    # 6. Customer Segments Metadata Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS segments_metadata (
        cluster_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        description TEXT,
        customer_count INTEGER DEFAULT 0,
        avg_spending REAL DEFAULT 0,
        avg_frequency REAL DEFAULT 0,
        engagement_level TEXT,
        preferred_category TEXT,
        recommended_strategy TEXT,
        recommended_channel TEXT,
        recommended_content TEXT,
        last_trained TEXT
    )
    """)

    # 7. Model Training Telemetry Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS model_training_status (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        model_name TEXT NOT NULL,
        status TEXT NOT NULL,
        customers_count INTEGER DEFAULT 0,
        clusters_count INTEGER DEFAULT 0,
        metric_score REAL DEFAULT 0,
        trained_at TEXT NOT NULL,
        details_json TEXT
    )
    """)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    init_db()
    print("Database initialized successfully at:", DB_PATH)
