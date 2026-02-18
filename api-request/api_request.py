import requests

api_key = "03cebac95fb6e6cb5a50e71a61157e97"
api_url = f"http://api.weatherstack.com/current?access_key={api_key}&query=New York"

# UNCOMMENT BEFORE DEPLOYMENT
# def fetch_data():
#     print("Fetching weather data from Weatherstack API...")
#     try:
#         response = requests.get(api_url)
#         response.raise_for_status()
#         print("API response received successfully.")
#         return response.json()
#     except requests.exceptions.RequestException as e:
#         print(f"An error occurred: {e}")
#         raise

# fetch_data()

def mock_fetch_data():
    return {
        'request': {
            'type': 'City',
            'query': 'New York, United States of America',
            'language': 'en',
            'unit': 'm'
        },
        'location': {
            'name': 'New York',
            'country': 'United States of America',
            'region': 'New York',
            'lat': '40.714',
            'lon': '-74.006',
            'timezone_id': 'America/New_York',
            'localtime': '2026-02-17 18:33',
            'localtime_epoch': 1771353180,
            'utc_offset': '-5.0'
        },
        'current': {
            'observation_time': '11:33 PM',
            'temperature': 8,
            'weather_code': 116,
            'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0004_black_low_cloud.png'],
            'weather_descriptions': ['Partly Cloudy '],
            'astro': {
                'sunrise': '06:47 AM',
                'sunset': '05:34 PM',
                'moonrise': '06:57 AM',
                'moonset': '05:56 PM',
                'moon_phase': 'New Moon',
                'moon_illumination': 0
            },
            'air_quality': {
                'co': '746.85',
                'no2': '83.05',
                'o3': '0',
                'so2': '18.85',
                'pm2_5': '64.15',
                'pm10': '64.45',
                'us-epa-index': '3',
                'gb-defra-index': '3'
            },
            'wind_speed': 9,
            'wind_degree': 242,
            'wind_dir': 'WSW',
            'pressure': 1019,
            'precip': 0,
            'humidity': 65,
            'cloudcover': 0,
            'feelslike': 6,
            'uv_index': 0,
            'visibility': 11,
            'is_day': 'no'
        }
    }