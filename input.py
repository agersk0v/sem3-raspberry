from datetime import datetime
from sense_hat import SenseHat
from auth import BASE_URL, login, get_profile
import requests
import time

# Constants
BLUE = (30, 30, 50)
PURPLE = (100, 0, 100)

BLINK_COUNT = 3
BLINK_DELAY = 0.3

sense = SenseHat()


def blink_color(color):
    original_pixels = sense.get_pixels()

    try:
        for i in range(BLINK_COUNT):
            sense.clear(color)
            time.sleep(BLINK_DELAY)

            sense.set_pixels(original_pixels)
            time.sleep(BLINK_DELAY)

    finally:
        sense.set_pixels(original_pixels)


# Startup indication
blink_color(PURPLE)

print("Waiting for joystick press...")

try:
    while True:
        event = sense.stick.wait_for_event()

        if event.direction == "middle" and event.action == "pressed":
            print(f"{datetime.now():%H:%M:%S} - Joystick pressed")

            try:
                today = datetime.now().isoformat()

                token = login()
                profile = get_profile(token)
                area = profile["priceArea"]

                print(f"Date: {today}")
                print(f"Area: {area}")

                response = requests.post(
                    f"{BASE_URL}/api/Start",
                    params={"area": area},
                    headers={"Authorization": f"Bearer {token}"},
                    json=today,
                    timeout=30
                )

                print(f"Response: {response.status_code}")
                print(f"Body: {response.text}")

                response.raise_for_status()

                blink_color(BLUE)

            except (requests.RequestException, KeyError, ValueError) as error:
                print(f"Request failed: {error}")

except KeyboardInterrupt:
    print("Stopped listening")
