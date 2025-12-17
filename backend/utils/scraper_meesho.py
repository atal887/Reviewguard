from requests_html import HTMLSession

def search_meesho_products(brand, category):
    query = f"{brand} {category}".replace(" ", "%20")
    url = f"https://www.meesho.com/search?q={query}"

    try:
        session = HTMLSession()
        response = session.get(url)
        response.html.render(timeout=20)

        cards = response.html.find("a.sc-dkzDqf")
        results = []

        for card in cards:
            name = card.find("p.sc-bYEvPH", first=True)
            if name:
                results.append({
                    "platform": "meesho",
                    "product_name": name.text,
                    "product_url": "https://www.meesho.com" + card.attrs["href"]
                })

        return results

    except Exception as e:
        print("Meesho JS scraping error:", e)
        return []
