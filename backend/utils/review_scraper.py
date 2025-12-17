import requests
import re

SERP_API_KEY = "ad278b423d9e0ed083dbf282be35c0c0de39c39ede6f2e78802654505cb2fe37"

def extract_reviews_from_google(product_name, platform):
    domain_map = {
        "amazon": "amazon.in",
        "flipkart": "flipkart.com",
        "meesho": "meesho.com"
    }

    domain = domain_map.get(platform, "")

    query = f"{product_name} reviews site:{domain}"

    url = "https://serpapi.com/search.json"
    params = {
        "engine": "google",
        "q": query,
        "api_key": SERP_API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    reviews = []

    for item in data.get("organic_results", []):
        snippet = item.get("snippet", "")
        if snippet:
            cleaned = re.sub(r"\s+", " ", snippet).strip()
            reviews.append(cleaned)

    return reviews
