import requests
import datetime
import json
import os

# Default location (London)
LATITUDE = 51.5074
LONGITUDE = -0.1278
CACHE_FILE = "weather_cache.json"


def get_user_date():
    user_input = input("Enter date (YYYY-mm-dd) or press Enter for tomorrow: ").strip()

    if user_input == "":
        tomorrow = datetime.date.today() + datetime.timedelta(days=1)
        return tomorrow.strftime("%Y-%m-%d")

    try:
        # Validate format
        datetime.datetime.strptime(user_input, "%Y-%m-%d")
        return user_input
    except ValueError:
        print("Invalid date format. Please use YYYY-mm-dd.")
        return None


def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r") as file:
            return json.load(file)
    return {}


def save_cache(cache):
    with open(CACHE_FILE, "w") as file:
        json.dump(cache, file, indent=4)


def fetch_weather(date):
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={LATITUDE}"
        f"&longitude={LONGITUDE}"
        f"&daily=precipitation_sum"
        f"&timezone=Europe%2FLondon"
        f"&start_date={date}"
        f"&end_date={date}"
    )

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data["daily"]["precipitation_sum"][0]
    except Exception as e:
        print("Error fetching weather data:", e)
        return None


def check_rain(precipitation):
    if precipitation is None or precipitation < 0:
        print("I don't know")
    elif precipitation == 0.0:
        print("It will not rain")
    else:
        print(f"It will rain. Expected precipitation: {precipitation} mm")


def main():
    date = get_user_date()
    if not date:
        return

    cache = load_cache()

    if date in cache:
        print("Using cached data...")
        precipitation = cache[date]
    else:
        precipitation = fetch_weather(date)
        cache[date] = precipitation
        save_cache(cache)

    check_rain(precipitation)


if __name__ == "__main__":
    main()

