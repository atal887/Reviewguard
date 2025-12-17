from serpapi import GoogleSearch

SERP_API_KEY = "YOUR_API_KEY_HERE"  # Replace with your SerpApi key

def serpapi_amazon_search(query):
    params = {
        "engine": "amazon",
        "amazon_domain": "amazon.in",
        "q": query,
        "api_key": SERP_API_KEY
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    products = []

    if "organic_results" in results:
        for item in results["organic_results"]:
            products.append({
                "platform": "amazon",
                "product_name": item.get("title"),
                "product_url": item.get("link")
            })

    return products

def serpapi_flipkart_search(query):
    params = {
        "engine": "flipkart",
        "q": query,
        "api_key": SERP_API_KEY
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    products = []

    if "organic_results" in results:
        for item in results["organic_results"]:
            products.append({
                "platform": "flipkart",
                "product_name": item.get("title"),
                "product_url": item.get("link")
            })

    return products
