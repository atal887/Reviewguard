from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from utils.auth import hash_password, verify_password
import json
from utils.product_fetcher import fetch_all_products
from utils.review_scraper import extract_reviews_from_google
from utils.run_model import predict_fake_reviews




# ------------------------------------------------------------------
#  FLASK APP INITIALIZATION
# ------------------------------------------------------------------
app = Flask(__name__)
CORS(app)  # allow frontend to access backend


# ------------------------------------------------------------------
#  DATABASE HELPER FUNCTION
# ------------------------------------------------------------------
def get_db():
    """Creates a connection to the SQLite database."""
    conn = sqlite3.connect("database/reviewguard.db")
    conn.row_factory = sqlite3.Row  # To return columns as dictionary keys
    return conn


# ------------------------------------------------------------------
#  ROOT ROUTE — CHECK BACKEND STATUS
# ------------------------------------------------------------------
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "ReviewGuard Backend Running"}), 200


# ------------------------------------------------------------------
#  REGISTER API — CREATE NEW COMPANY ACCOUNT
# ------------------------------------------------------------------
@app.route("/api/register", methods=["POST"])
def register():
    data = request.get_json()

    company_name = data.get("company_name")
    gst = data.get("gst")
    email = data.get("email")
    password = data.get("password")

    # Check required fields
    if not (company_name and gst and email and password):
        return jsonify({"error": "All fields are required"}), 400

    # Hash password before storing
    hashed_pw = hash_password(password)

    try:
        conn = get_db()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO users (company_name, gst, email, password)
            VALUES (?, ?, ?, ?)
        """, (company_name, gst, email, hashed_pw))

        conn.commit()
        return jsonify({"message": "Registration successful"}), 201

    except sqlite3.IntegrityError:
        return jsonify({"error": "User with this GST or Email already exists"}), 409

    finally:
        conn.close()


# ------------------------------------------------------------------
#  LOGIN API — AUTHENTICATE USER
# ------------------------------------------------------------------
@app.route("/api/login", methods=["POST"])
def login():
    data = request.get_json()

    email = data.get("email")
    password = data.get("password")

    conn = get_db()
    cur = conn.cursor()

    # fetch user by email
    cur.execute("""
        SELECT id, company_name, gst, email, password
        FROM users WHERE email = ?
    """, (email,))
    user = cur.fetchone()

    conn.close()

    # Invalid email
    if user is None:
        return jsonify({"error": "Invalid email or password"}), 401

    # Verify password
    user_id = user["id"]
    hashed_pw = user["password"]
    company_name = user["company_name"]
    gst = user["gst"]

    if not verify_password(password, hashed_pw):
        return jsonify({"error": "Invalid email or password"}), 401

    # Success response
    return jsonify({
        "message": "Login successful",
        "user": {
            "id": user_id,
            "company_name": company_name,
            "gst": gst,
            "email": email
        }
    }), 200


@app.route("/api/onboarding", methods=["POST"])
def onboarding():
    data = request.get_json()

    user_id = data.get("user_id")
    brand_name = data.get("brand_name")
    category = data.get("category")
    platforms = data.get("platforms")  # list of platforms

    # Validation
    if not (user_id and brand_name and category and platforms):
        return jsonify({"error": "All fields are required"}), 400

    # Convert platforms to JSON string
    platforms_json = json.dumps(platforms)

    conn = get_db()
    cur = conn.cursor()

    try:
        cur.execute("""
            UPDATE users
            SET brand_name = ?, category = ?, platforms_json = ?
            WHERE id = ?
        """, (brand_name, category, platforms_json, user_id))

        conn.commit()

        return jsonify({"message": "Onboarding completed successfully"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    finally:
        conn.close()


@app.route("/api/fetch_products", methods=["POST"])
def fetch_products():
    data = request.get_json()
    user_id = data.get("user_id")

    if not user_id:
        return jsonify({"error": "user_id is required"}), 400

    # 1. Read brand, category, platforms from DB
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT brand_name, category, platforms_json FROM users WHERE id = ?", (user_id,))
    user = cur.fetchone()

    if user is None:
        conn.close()
        return jsonify({"error": "User not found"}), 404

    brand = user["brand_name"]
    category = user["category"]
    platforms = json.loads(user["platforms_json"])

    # 2. Fetch products from all scrapers
    products = fetch_all_products(brand, category, platforms)

    # 3. Save to DB
    for p in products:
        cur.execute("""
            INSERT INTO products (user_id, platform, product_name, product_url)
            VALUES (?, ?, ?, ?)
        """, (user_id, p["platform"], p["product_name"], p["product_url"]))

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Products fetched successfully",
        "products": products
    }), 200

@app.route("/api/analyze_product", methods=["POST"])
def analyze_product():
    data = request.get_json()

    product_name = data.get("product_name")
    platform = data.get("platform")
    product_url = data.get("product_url")
    user_id = data.get("user_id")

    if not (product_name and platform and product_url and user_id):
        return jsonify({"error": "Missing fields"}), 400

    # Step 1: Get reviews
    reviews = extract_reviews_from_google(product_name, platform)

    if not reviews:
        return jsonify({"error": "No reviews found"}), 404

    # Step 2: Model prediction (now returns dicts)
    results = predict_fake_reviews(reviews)

    fake_count = sum(1 for r in results if r["prediction"] == "fake")
    genuine_count = sum(1 for r in results if r["prediction"] == "genuine")

    # Step 3: Save report in DB
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO reports (user_id, platform, product_name, product_url, fake_reviews, genuine_reviews)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, platform, product_name, product_url, fake_count, genuine_count))

    report_id = cur.lastrowid
    conn.commit()
    conn.close()

    return jsonify({
        "message": "Analysis completed",
        "summary": {
            "total_reviews": len(results),
            "fake": fake_count,
            "genuine": genuine_count
        },
        "details": results,
        "report_id": report_id
    })

# ============================
# PREDICT FAKE REVIEWS API
# ============================


@app.route("/api/predict", methods=["POST"])
def predict_reviews():
    data = request.get_json()
    reviews = data.get("reviews", [])

    if not reviews:
        return jsonify({"error": "No reviews provided"}), 400

    predictions = predict_fake_reviews(reviews)

    return jsonify({"predictions": predictions})



@app.route("/api/get_reports", methods=["GET"])
def get_reports():
    user_id = request.args.get("user_id")

    if not user_id:
        return jsonify({"error": "user_id is required"}), 400

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, platform, product_name, product_url, fake_reviews, genuine_reviews, created_at
        FROM reports
        WHERE user_id = ?
        ORDER BY id DESC
    """, (user_id,))

    rows = cur.fetchall()
    conn.close()

    reports = [dict(row) for row in rows]

    return jsonify({"reports": reports})




# ------------------------------------------------------------------
#  MAIN ENTRY POINT
# ------------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
