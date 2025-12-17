from utils.scraper_serpapi import (
    serpapi_amazon_search,
    serpapi_flipkart_search,
    serpapi_meesho_search
)

def fetch_all_products(brand, category, platforms):
    query = f"{brand} {category}"

    all_products = []

    if "amazon" in platforms:
        all_products.extend(serpapi_amazon_search(query))

    if "flipkart" in platforms:
        all_products.extend(serpapi_flipkart_search(query))

    if "meesho" in platforms:
        all_products.extend(serpapi_meesho_search(query))

    return all_products
