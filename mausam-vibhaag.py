import requests

API_KEY = "ENTER YOUR API KEY"
URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    details = {
        "q": city,
        "appid": API_KEY,
         "units": "metric"
        #  "units": "imperial" Fahrenheit
    }

    response = requests.get(URL, params=details)

    if response.status_code == 200:
        data = response.json()

        print("\n----- WEATHER DASHBOARD -----")
        print("City        :", data["name"])
        print("Condition   :", data["weather"][0]["description"])
        print("Temperature :", data["main"]["temp"], "°C")
        print("Humidity    :", data["main"]["humidity"], "%")
        print("Wind speed  :", data["wind"]["speed"], "m/s")
        print("-----------------------------")
    elif response.status_code==404:
        print("City not found. Please check the spelling.")
    else:
        print("something went wrong")


city = input("Enter city name: ")
get_weather(city)
