import requests

BASE_URL = "https://sem3examapi-epe2azbde0gydud3.norwayeast-01.azurewebsites.net"

USERNAME = "admin"
PASSWORD = "1234"


def login():
    response = requests.post(
        f"{BASE_URL}/api/Auth/login",
        json={
            "username": USERNAME,
            "password": PASSWORD
        },
        timeout=30
    )

    response.raise_for_status()

    return response.json()["token"]


def get_profile(token):
    response = requests.get(
        f"{BASE_URL}/api/Auth/me",
        headers={"Authorization": f"Bearer {token}"},
        timeout=30
    )

    response.raise_for_status()

    return response.json()["profile"]
