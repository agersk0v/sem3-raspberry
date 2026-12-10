from auth import BASE_URL, login, get_profile
from datetime import datetime, timedelta
from pathlib import Path
import requests
import json

JSON_FILE = Path(__file__).parent / "prices.json"
TEMP_FILE = JSON_FILE.with_suffix(".tmp")

today = datetime.now().date()
tomorrow = today + timedelta(days=1)

prices = []

try:
    token = login()
    profile = get_profile(token)

    area = profile["priceArea"]

    for date in [today, tomorrow]:
        response = requests.get(
            f"{BASE_URL}/api/PowerPrice/{area}/{date}",
            timeout=30
        )

        response.raise_for_status()
        prices.extend(response.json())

    data = {
        "priceArea": area,
        "priceThresholds": profile["priceThresholds"],
        "prices": prices
    }

    with open(TEMP_FILE, "w") as file:
        json.dump(data, file, indent=4)

    TEMP_FILE.replace(JSON_FILE)

    print(f"{datetime.now():%Y-%m-%d %H:%M} - Saved {len(prices)} power prices for {area}")

except (requests.RequestException, OSError, ValueError, KeyError) as error:
    print(f"Error: {error}")
    raise SystemExit(1)
