"""Compatibility entry point for the modular Pygame dashboard."""

from src.dashboard.pygame.app import main
from src.dashboard.pygame.config import (
    BACKGROUND,
    CLOCK_AREA,
    DELAY,
    MUTED,
    PANEL,
    RED,
    REFRESH_INTERVAL,
    SCREEN_SIZE,
    TEXT,
    TOUCH_ADDRESS,
    TOUCH_BUS,
    TOUCH_POLL_INTERVAL,
    WEATHER_ACCENT,
)
from src.dashboard.pygame.rendering import (
    display_dashboard,
    draw_text,
    draw_warning_icon,
    draw_weather,
    fit_text,
    render_dashboard,
)
from src.dashboard.pygame.touch import read_touch_point
from src.dashboard.pygame.weather import toggle_weather


__all__ = [
    "BACKGROUND",
    "CLOCK_AREA",
    "DELAY",
    "MUTED",
    "PANEL",
    "RED",
    "REFRESH_INTERVAL",
    "SCREEN_SIZE",
    "TEXT",
    "TOUCH_ADDRESS",
    "TOUCH_BUS",
    "TOUCH_POLL_INTERVAL",
    "WEATHER_ACCENT",
    "display_dashboard",
    "draw_text",
    "draw_warning_icon",
    "draw_weather",
    "fit_text",
    "main",
    "read_touch_point",
    "render_dashboard",
    "toggle_weather",
]


if __name__ == "__main__":
    main()