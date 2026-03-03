import requests
from .config import API_KEY


BASE_URL = "https://api.openweathermap.org/data/2.5"


def get_current_weather(city: str):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(f"{BASE_URL}/weather", params=params, timeout=10)

        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            print("City not found.")
        elif response.status_code == 401:
            print("Invalid API key.")
        else:
            print(f"Error: {response.status_code}")

    except requests.exceptions.ConnectionError:
        print("Network error.")
    except requests.exceptions.Timeout:
        print("Request timed out.")

    return None