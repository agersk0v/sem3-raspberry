from sense_hat import SenseHat
from datetime import datetime
from pathlib import Path
import json
import time

# Constants
JSON_FILE = Path(__file__).parent / "prices.json"

LOW_PRICE = 1.25
HIGH_PRICE = 1.80

GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)
RED = (255, 0, 0)

BLINK_COUNT = 3
BLINK_DELAY = 0.3

sense = SenseHat()


def blink_color(color):
    for i in range(BLINK_COUNT):
        sense.clear()
        time.sleep(BLINK_DELAY)

        sense.clear(color)
        time.sleep(BLINK_DELAY)


try:
    now = datetime.now()

    minute = (now.minute // 15) * 15
    quarter = now.replace(minute=minute, second=0, microsecond=0)

    with open(JSON_FILE, "r") as file:
        prices = json.load(file)

    quarter_prices = [
        p["dayAheadPriceDKK"] / 1000
        for p in prices
        if p["timeDK"][:16] == quarter.strftime("%Y-%m-%dT%H:%M")
    ]

    if len(quarter_prices) != 1:
        raise ValueError("Missing or duplicate quarter-hour price")

    price = quarter_prices[0]

    if price < LOW_PRICE:
        color = GREEN
    elif price < HIGH_PRICE:
        color = YELLOW
    else:
        color = RED

    blink_color(color)

    print(f"{now:%Y-%m-%d %H:%M} - {price:.3f} DKK/kWh")

except (OSError, ValueError, KeyError) as error:
    sense.clear()
    print(f"Error: {error}")
    raise SystemExit(1)
