import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "database", "reviewguard.db")

print("📌 Creating database at:", DB_PATH)

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# -----------------------------
# DROP OLD TABLES (for reset)
# -----------------------------
cur.execute("DROP TABLE IF EXISTS users")
cur.execute("DROP TABLE IF EXISTS products")
cur.execute("DROP TABLE IF EXISTS reports")

# -----------------------------
# USERS TABLE
# -----------------------------
cur.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name TEXT NOT NULL,
    gst TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    brand_name TEXT,
    category TEXT,
    platforms_json TEXT
)
""")

# -----------------------------
# PRODUCTS TABLE
# -----------------------------
cur.execute("""
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    platform TEXT NOT NULL,
    product_name TEXT NOT NULL,
    product_url TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

# -----------------------------
# REPORTS TABLE (contains user_id)
# -----------------------------
cur.execute("""
CREATE TABLE reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    platform TEXT NOT NULL,
    product_name TEXT NOT NULL,
    product_url TEXT NOT NULL,
    fake_reviews INTEGER NOT NULL,
    genuine_reviews INTEGER NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
)
""")

conn.commit()
conn.close()

print("✅ Database & tables created successfully!")
