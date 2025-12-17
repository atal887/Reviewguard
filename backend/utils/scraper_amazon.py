from requests_html import HTMLSession

def search_amazon_products(brand, category):
    query = f"{brand} {category}".replace(" ", "+")
    url = f"https://www.amazon.in/s?k={query}"

    try:
        session = HTMLSession()
        response = session.get(url)
        response.html.render(timeout=20)  # runs JS

        items = response.html.find("div[data-component-type='s-search-result']")

        results = []
        for item in items:
            title_el = item.find("h2 a span", first=True)
            url_el = item.find("h2 a", first=True)

            if title_el and url_el:
                results.append({
                    "platform": "amazon",
                    "product_name": title_el.text,
                    "product_url": "https://www.amazon.in" + url_el.attrs.get("href", "")
                })

        return results

    except Exception as e:
        print("Amazon JS scraping error:", e)
        return []
