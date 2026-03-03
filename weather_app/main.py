from .weather_api import get_current_weather


def display_weather(data):
    if not data:
        return

    print("\nCurrent Weather")
    print("-----------------------")
    print("City:", data["name"])
    print("Temperature:", data["main"]["temp"], "°C")
    print("Feels Like:", data["main"]["feels_like"], "°C")
    print("Humidity:", data["main"]["humidity"], "%")
    print("Condition:", data["weather"][0]["description"])
    print("Wind Speed:", data["wind"]["speed"], "m/s")


def main():
    while True:
        city = input("\nEnter city name (or type quit): ")

        if city.lower() == "quit":
            break

        weather_data = get_current_weather(city)
        display_weather(weather_data)


if __name__ == "__main__":
    main()