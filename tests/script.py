from src.services.meteo_api import request_api_meteo

params = {
    "latitude": 48.9526,
    "longitude": 2.1452,
    "hourly": ["temperature_2m", "rain"],
    "timezone": "Europe/Berlin",
    "forecast_days": 1,
}

res = request_api_meteo(params)

print(res)
