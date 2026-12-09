import requests
import json
from datetime import datetime, timedelta
from pathlib import Path

API_URL = "http://localhost:5219/api/PowerPrice"
AREA = "DK2"
JSON_FILE = Path(__file__).parent / "prices.json"
TEMP_FILE = JSON_FILE.with_suffix(".tmp")

today = datetime.now().date()
tomorrow = today + timedelta(days=1)

prices = []

try:
    for date in [today, tomorrow]:
        response = requests.get(f"{API_URL}/{AREA}/{date}", timeout=30)
        response.raise_for_status()
        prices.extend(response.json())

    with open(TEMP_FILE, "w") as file:
        json.dump(prices, file, indent=4)

    TEMP_FILE.replace(JSON_FILE)

    print(f"{datetime.now():%Y-%m-%d %H:%M} - Saved {len(prices)} power prices")

except (requests.RequestException, OSError, ValueError) as error:
    print(f"{datetime.now():%Y-%m-%d %H:%M} - Failed to fetch or save prices: {error}")
    raise SystemExit(1)
