# Sem3Exam_Raspberry

Raspberry Pi with Sense HAT for monitoring electricity prices.

REST API:
https://sem3examapi-epe2azbde0gydud3.norwayeast-01.azurewebsites.net/

## Python scripts

- `auth.py`: Login and get user profile from the REST API.
- `fetch_prices.py`: Fetch electricity prices, price area and thresholds, and save them in `prices.json`.
- `power_price.py`: Read `prices.json` and display the current price using the Sense HAT.
- `input.py`: Send the current date and price area to the Start endpoint when the joystick is pressed.

## Sense HAT colors

- Green: Good price
- Yellow: Moderate price
- Red: Expensive price
- Blue blink: Successful POST request
- Purple blink: Joystick listener started

## Run manually

```bash
python3 fetch_prices.py
python3 power_price.py
python3 input.py
```

Cron is used to fetch prices and update the display every 15 minutes, and start the joystick listener on reboot.
