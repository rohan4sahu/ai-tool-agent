import os
import requests

FINNHUB_API_KEY = os.getenv("FINNHUB_API_KEY")


def get_weather(city):
    try:
        r = requests.get(
            f"https://wttr.in/{city}?format=%C+%t",
            timeout=10
        )

        return f"Weather in {city}: {r.text}"

    except Exception as e:
        return f"Weather error: {e}"


def get_stock_price(company):
    try:
        search = requests.get(
            f"https://finnhub.io/api/v1/search?q={company}&token={FINNHUB_API_KEY}",
            timeout=10
        ).json()

        results = search.get("result", [])

        if not results:
            return f"No company found for '{company}'"

        match = None

        for item in results:
            desc = item.get("description", "").lower()

            if company.lower() in desc:
                match = item
                break

        if not match:
            match = results[0]

        symbol = match["symbol"]
        name = match["description"]

        quote = requests.get(
            f"https://finnhub.io/api/v1/quote?symbol={symbol}&token={FINNHUB_API_KEY}",
            timeout=10
        ).json()

        price = quote.get("c")

        if not price:
            return f"No price found for {name}"

        return f"{name} ({symbol}) current price: ${price}"

    except Exception as e:
        return f"Stock error: {e}"


TOOLS = {
    "get_weather": get_weather,
    "get_stock_price": get_stock_price
}