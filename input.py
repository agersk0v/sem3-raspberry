from datetime import datetime
from sense_hat import SenseHat
import requests
import time

# Constants
API_URL = "http://localhost:5219/api/Start"
AREA = "DK2"

BLUE = (30, 30, 50)
BLINK_COUNT = 3
BLINK_DELAY = 0.3

sense = SenseHat()


def blink_blue():
    original_pixels = sense.get_pixels()

    try:
        for i in range(BLINK_COUNT):
            sense.clear(BLUE)
            time.sleep(BLINK_DELAY)

            sense.set_pixels(original_pixels)
            time.sleep(BLINK_DELAY)

    finally:
        sense.set_pixels(original_pixels)


print("Waiting for joystick press...")

try:
    while True:
        event = sense.stick.wait_for_event()

        if event.direction == "middle" and event.action == "pressed":
            print(f"{datetime.now():%H:%M:%S} - Joystick pressed")

            try:
                today = datetime.now().isoformat()

                response = requests.post(
                    API_URL,
                    params={"area": AREA},
                    json=today,
                    timeout=10
                )

                response.raise_for_status()

                print(f"Date: {today}")
                print(f"Area: {AREA}")
                print(f"Response: {response.status_code}")

                blink_blue()

            except requests.RequestException as error:
                print(f"Request failed: {error}")

except KeyboardInterrupt:
    print("Stopped listening")
