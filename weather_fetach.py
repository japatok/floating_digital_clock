import requests


def get_tem(lat, lon):
    url = 'https://api.open-meteo.com/v1/forecast'
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m"
    }

    response = requests.get(url, params=params)

    data = response.json()

    return data['current']['temperature_2m']

print("temp: ", get_tem(28.61, 77.23))