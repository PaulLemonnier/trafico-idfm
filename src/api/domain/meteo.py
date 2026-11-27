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

    tomorrow_precipitation = data["hourly"]["precipitation"][24:48]
    tomorrow_rain = any(amount > 0 for amount in tomorrow_precipitation)

    # INFO: compute min max temperature during day
    tomorrow_temperature = data["hourly"]["temperature_2m"][24:48]
    min_max_tomorrow_temperature = (min(tomorrow_temperature), max(tomorrow_temperature))

    return {"zone": zone, "current_rain": current_rain, "current_temperature": str(current_temperature),
            "tomorrow_rain": tomorrow_rain,
            "tomorrow_temperature": f"{min_max_tomorrow_temperature[0]:.1f}° / {min_max_tomorrow_temperature[1]:.1f}°"}
