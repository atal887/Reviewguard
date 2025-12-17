from requests_html import HTMLSession

def search_flipkart_products(brand, category):
    query = f"{brand} {category}"
    url = f"https://www.flipkart.com/search?q={query}"

    try:
        session = HTMLSession()
        response = session.get(url)
        response.html.render(timeout=20)

        titles = response.html.find("div._4rR01T")
        results = []

        for title in titles:
            parent = title.element.getparent().get("href")
            if parent:
                results.append({
                    "platform": "flipkart",
                    "product_name": title.text,
                    "product_url": "https://www.flipkart.com" + parent
                })

        return results

    except Exception as e:
        print("Flipkart JS scraping error:", e)
        return []
