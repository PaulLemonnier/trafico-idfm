from src.services.meteo_api import request_api_meteo
from src.api.domain.core import load_train_ref


def infos_meteo(zone: str="Maisons-Laffitte") -> dict:
    """Return the formated meteo informations of the zone"""
    ref = load_train_ref()

    params = {
        "latitude": ref["gps"][zone][0],
        "longitude": ref["gps"][zone][1],
        "hourly": ["temperature_2m", "precipitation"],
        "current": ["temperature_2m", "precipitation"],
        "timezone": "Europe/Berlin",
        "forecast_days": 2,
    }

    data = request_api_meteo(params)

    # INFO: recover and format informations of rain and temperature
    current_rain = bool(data["current"]["precipitation"])
    current_temperature = data["current"]["temperature_2m"]
    print(data["hourly"]["time"][-16])
    tomorrow_rain = bool(data["hourly"]["precipitation"][-16])

    # INFO: compute min max temperature during day
    tomorrow_temperature = data["hourly"]["temperature_2m"][-17:-4]
    min_max_tomorrow_temperature = (min(tomorrow_temperature), max(tomorrow_temperature))

    return {"zone": zone, "current_rain": current_rain, "current_temperature": str(current_temperature),
            "tomorrow_rain": tomorrow_rain, "tomorrow_temperature": str(min_max_tomorrow_temperature)}
