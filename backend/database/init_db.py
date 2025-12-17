import sqlite3

conn = sqlite3.connect("reviewguard.db")
c = conn.cursor()

# --------------------------
# USERS TABLE
# --------------------------
c.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name TEXT,
    gst TEXT UNIQUE,
    email TEXT UNIQUE,
    password TEXT,
    brand_name TEXT,
    category TEXT,
    platforms_json TEXT
);
""")

# --------------------------
# PRODUCTS TABLE
# --------------------------
c.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    platform TEXT,
    product_name TEXT,
    product_url TEXT,
    is_active INTEGER DEFAULT 1,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id)
);
""")

# --------------------------
# REVIEWS TABLE (Scraped raw reviews)
# --------------------------
c.execute("""
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER,
    review_text TEXT,
    predicted_label TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(product_id) REFERENCES products(id)
);
""")

# --------------------------
# REPORTS TABLE (Final analysis summary)
# --------------------------
c.execute("""
CREATE TABLE IF NOT EXISTS reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_id INTEGER,
    fake_percent REAL,
    total_reviews INTEGER,
    fake_reviews INTEGER,
    generated_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(product_id) REFERENCES products(id)
);
""")

conn.commit()
conn.close()
print("Database initialized successfully.")
