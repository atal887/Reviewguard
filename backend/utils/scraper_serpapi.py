import requests

SERP_API_KEY = "ad278b423d9e0ed083dbf282be35c0c0de39c39ede6f2e78802654505cb2fe37"

def serpapi_google_search(query):
    url = "https://serpapi.com/search.json"
    params = {
        "engine": "google",
        "q": query,
        "api_key": SERP_API_KEY
    }
    
    response = requests.get(url, params=params)
    data = response.json()

    products = []

    for item in data.get("organic_results", []):
        products.append({
            "product_name": item.get("title"),
            "product_url": item.get("link"),
        })
    
    return products


def serpapi_amazon_search(query):
    return serpapi_google_search(f"{query} site:amazon.in")


def serpapi_flipkart_search(query):
    return serpapi_google_search(f"{query} site:flipkart.com")


def serpapi_meesho_search(query):
    return serpapi_google_search(f"{query} site:meesho.com")
