import requests

def get_weather(city_name, api_key):
    """
    Fetches weather data for a given city from OpenWeatherMap.
    """
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    complete_url = f"{base_url}q={city_name}&appid={api_key}&units=metric"

    try:
        response = requests.get(complete_url)
        response.raise_for_status()  # Raise an exception for HTTP errors
        weather_data = response.json()

        if weather_data["cod"] != "404":
            main = weather_data["main"]
            weather_description = weather_data["weather"][0]["description"]
            temperature = main["temp"]
            humidity = main["humidity"]
            pressure = main["pressure"]

            print(f"Weather in {city_name}:")
            print(f"  Temperature: {temperature}°C")
            print(f"  Humidity: {humidity}%")
            print(f"  Pressure: {pressure} hPa")
            print(f"  Description: {weather_description.capitalize()}")
        else:
            print(f"City '{city_name}' not found.")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
    except KeyError:
        print("Error: Invalid API response format.")

if __name__ == "__main__":
    # Replace 'YOUR_API_KEY' with your actual OpenWeatherMap API key
    api_key = "YOUR_API_KEY" 

    if api_key == "YOUR_API_KEY":
        print("Please replace 'YOUR_API_KEY' with your actual OpenWeatherMap API key.")
    else:
        city = input("Enter city name: ")
        get_weather(city, api_key)
