import requests

def get_weather(city_name, api_key):
    """
    Fetches weather data for a given city using OpenWeatherMap API.
    """
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    complete_url = f"{base_url}q={city_name}&appid={api_key}&units=metric" # units=metric for Celsius

    try:
        response = requests.get(complete_url)
        response.raise_for_status() # Raise an HTTPError for bad responses (4xx or 5xx)
        data = response.json()

        if data["cod"] != "404": # Check if city is found
            main = data["main"]
            weather_desc = data["weather"][0]["description"]
            
            temperature = main["temp"]
            feels_like = main["feels_like"]
            humidity = main["humidity"]
            pressure = main["pressure"]
            
            print(f"\n--- Weather in {city_name} ---")
            print(f"Temperature: {temperature}°C")
            print(f"Feels Like: {feels_like}°C")
            print(f"Humidity: {humidity}%")
            print(f"Pressure: {pressure} hPa")
            print(f"Description: {weather_desc.capitalize()}")
            print("--------------------------")
        else:
            print(f"City '{city_name}' not found. Please check the spelling.")

    except requests.exceptions.RequestException as e:
        print(f"Error connecting to OpenWeatherMap API: {e}")
    except KeyError:
        print(f"Could not parse weather data. Please try again.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # --- IMPORTANT: Replace 'YOUR_API_KEY' with your actual API key ---
    API_KEY = "YOUR_API_KEY" 
    # -----------------------------------------------------------------

    if API_KEY == "YOUR_API_KEY":
        print("ERROR: Please get your API key from OpenWeatherMap (openweathermap.org/api) and replace 'YOUR_API_KEY' in the script.")
    else:
        while True:
            city = input("Enter city name (or 'exit' to quit): ")
            if city.lower() == 'exit':
                break
            if city:
                get_weather(city, API_KEY)
            else:
                print("City name cannot be empty.")
    print("Exiting weather application.")