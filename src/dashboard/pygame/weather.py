"""Weather state and fetching for the Pygame dashboard."""

import requests
import pygame

from src.api.domain.meteo import infos_meteo
from src.dashboard.pygame.rendering import display_dashboard


WEATHER_EXCEPTIONS = (
    requests.RequestException,
    KeyError,
    TypeError,
    ValueError,
    IndexError,
)


def fetch_weather() -> tuple[dict | None, str | None]:
    try:
        return infos_meteo(), None
    except WEATHER_EXCEPTIONS as exc:
        print(f"Impossible de récupérer les informations météo: {exc}")
        return None, "Météo indisponible"


def toggle_weather(
    payload: dict,
    screen: pygame.Surface,
    weather: dict | None,
    weather_error: str | None,
) -> tuple[dict | None, str | None]:
    if weather is not None or weather_error is not None:
        weather = None
        weather_error = None
    else:
        weather, weather_error = fetch_weather()

    display_dashboard(payload, screen, weather, weather_error)
    return weather, weather_error
