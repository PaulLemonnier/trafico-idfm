"""Pygame application loop for the dashboard."""

import sys
import time

import pygame
import requests

from src.dashboard.pygame.config import (
    CLOCK_AREA,
    REFRESH_INTERVAL,
    SCREEN_SIZE,
    TOUCH_POLL_INTERVAL,
)
from src.dashboard.pygame.rendering import display_dashboard
from src.dashboard.pygame.touch import open_touch_bus, read_touch_point
from src.dashboard.pygame.weather import toggle_weather
from src.dashboard.screen_display_process import request_screen_data


def main() -> None:
    pygame.init()
    touch_bus = None
    try:
        if sys.platform == "linux":
            touch_bus = open_touch_bus()
        else:
            print("Tactile I2C désactivé sur cette plateforme.")

        pygame.display.set_caption("Trafico - pygame")
        screen = pygame.display.set_mode(SCREEN_SIZE)
        payload = request_screen_data()
        display_dashboard(payload, screen)

        frame_clock = pygame.time.Clock()
        next_refresh = time.monotonic() + REFRESH_INTERVAL
        next_touch_poll = time.monotonic()
        touch_active = False
        weather = None
        weather_error = None
        running = True

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (
                    event.type == pygame.KEYDOWN
                    and event.key == pygame.K_ESCAPE
                ):
                    running = False
                elif (
                    event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                    and CLOCK_AREA.collidepoint(event.pos)
                ):
                    weather, weather_error = toggle_weather(
                        payload,
                        screen,
                        weather,
                        weather_error,
                    )

            now = time.monotonic()
            if touch_bus is not None and now >= next_touch_poll:
                try:
                    touch_point = read_touch_point(touch_bus)
                    if touch_point is None:
                        touch_active = False
                    elif not touch_active:
                        touch_active = True
                        if CLOCK_AREA.collidepoint(touch_point):
                            weather, weather_error = toggle_weather(
                                payload,
                                screen,
                                weather,
                                weather_error,
                            )
                except OSError as exc:
                    print(f"Erreur de lecture du tactile I2C: {exc}")
                    touch_bus = None
                next_touch_poll = now + TOUCH_POLL_INTERVAL

            if time.monotonic() >= next_refresh:
                try:
                    payload = request_screen_data()
                    display_dashboard(
                        payload,
                        screen,
                        weather,
                        weather_error,
                    )
                except (requests.RequestException, ValueError) as exc:
                    print(f"Impossible to refresh screen data: {exc}")
                next_refresh = time.monotonic() + REFRESH_INTERVAL

            frame_clock.tick(30)
    finally:
        if touch_bus is not None:
            touch_bus.close()
        pygame.quit()
