import requests 

# print("Starting API request...")

def weather_api_request(lat, lon):
    
    
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        # print(data)
        temp = data['hourly']['temperature_2m'][0] # Get the first temperature value
        print(f"The current temperature of Thane is {temp}°C.")
        return temp

    else:
        print(f"Error fetching weather data.")
        return None

