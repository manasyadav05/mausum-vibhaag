# Weather Information Dashboard

A simple Python project that fetches live weather information for any city using the OpenWeatherMap API and displays it in the terminal.

## Features
- Enter any city name and get its current weather
- Shows condition, temperature, humidity and wind speed
- Shows a clear message if the city is not found
- Switch between Celsius and Fahrenheit by changing one line

## Technologies Used
- Python 3
- `requests` library
- OpenWeatherMap API

## How It Works
1. The user enters a city name.
2. The program sends a request to the OpenWeatherMap API with the city, API key and units.
3. The API sends back the weather data in JSON format.
4. `response.json()` converts it into a Python dictionary.
5. The program prints the required values as a dashboard.

## Setup
1. Install the library:
   ```
   pip install requests
   ```
2. Get a free API key from [OpenWeatherMap](https://openweathermap.org/api).
3. Put your key in the code in place of `YOUR_API_KEY_HERE`.
4. Run:
   ```
   python3 weather_simple.py
   ```

## Sample Output
```
Enter city name: Mumbai

----- WEATHER DASHBOARD -----
City        : Mumbai
Condition   : haze
Temperature : 30.1 °C
Humidity    : 70 %
Wind speed  : 3.5 m/s
-----------------------------
```

## Change to Fahrenheit
In the `details` dictionary, change `"units": "metric"` to `"units": "imperial"`, and update the labels to `°F` and `mph`.

## Future Improvements
- 5-day forecast
- GUI using Tkinter
- Search history
