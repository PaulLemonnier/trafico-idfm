"""Render the train dashboard with Pygame."""

from __future__ import annotations

import sys
import time
from typing import TYPE_CHECKING

import pygame
import requests

from src.api.domain.meteo import infos_meteo
from src.dashboard.screen_display_process import request_screen_data

if TYPE_CHECKING:
    from smbus2 import SMBus


SCREEN_SIZE = (320, 480)
REFRESH_INTERVAL = 60
TOUCH_POLL_INTERVAL = 0.05
TOUCH_BUS = 1
TOUCH_ADDRESS = 0x38
CLOCK_AREA = pygame.Rect(10, 95, 300, 80)

BACKGROUND = (16, 28, 66)
PANEL = (29, 49, 94)
RED = (199, 39, 39)
TEXT = (245, 247, 250)
DELAY = (255, 178, 85)
MUTED = (174, 190, 219)
WEATHER_ACCENT = (112, 218, 223)


def draw_text(
    surface: pygame.Surface,
    text: str,
    font: pygame.font.Font,
    color: tuple[int, int, int],
    area: pygame.Rect,
    align: str = "left",
) -> None:
    rendered = font.render(text, True, color)
    if align == "center":
        position = (area.centerx - rendered.get_width() // 2, area.centery - rendered.get_height() // 2)
    elif align == "right":
        position = (area.right - rendered.get_width(), area.centery - rendered.get_height() // 2)
    else:
        position = (area.left, area.centery - rendered.get_height() // 2)

    previous_clip = surface.get_clip()
    surface.set_clip(area.clip(previous_clip))
    surface.blit(rendered, position)
    surface.set_clip(previous_clip)


def fit_text(text: str, font: pygame.font.Font, max_width: int) -> str:
    if font.size(text)[0] <= max_width:
        return text

    ellipsis = "..."
    while text and font.size(text + ellipsis)[0] > max_width:
        text = text[:-1]
    return text + ellipsis


def draw_warning_icon(surface: pygame.Surface, area: pygame.Rect) -> None:
    center_x = area.left + 6
    top = area.centery - 6
    bottom = area.centery + 5
    pygame.draw.polygon(
        surface,
        DELAY,
        ((center_x, top), (center_x - 6, bottom), (center_x + 6, bottom)),
    )
    pygame.draw.line(surface, BACKGROUND, (center_x, top + 4), (center_x, bottom - 4), 2)
    pygame.draw.circle(surface, BACKGROUND, (center_x, bottom - 2), 1)


def draw_weather(
    surface: pygame.Surface,
    panel: pygame.Rect,
    weather: dict | None,
    weather_error: str | None,
) -> None:
    if weather is None:
        draw_text(
            surface,
            weather_error or "Météo indisponible",
            pygame.font.SysFont("Arial", 19, bold=True),
            TEXT,
            panel,
            align="center",
        )
        return

    regular = pygame.font.SysFont("Arial", 13)
    bold = pygame.font.SysFont("Arial", 15, bold=True)
    temperature = pygame.font.SysFont("Arial", 24, bold=True)
    draw_text(
        surface,
        "MÉTÉO  •  MAISONS-LAFFITTE",
        bold,
        WEATHER_ACCENT,
        pygame.Rect(panel.x + 12, panel.y + 4, panel.width - 24, 18),
    )
    column_width = (panel.width - 24) // 2
    columns = (
        ("MAINTENANT", f'{weather["current_temperature"]}°C', weather["current_rain"]),
        ("DEMAIN", weather["tomorrow_temperature"], weather["tomorrow_rain"]),
    )
    pygame.draw.line(
        surface,
        (62, 82, 125),
        (panel.centerx, panel.y + 23),
        (panel.centerx, panel.bottom - 7),
    )

    for index, (label, value, is_raining) in enumerate(columns):
        column = pygame.Rect(
            panel.x + 8 + index * (column_width + 8),
            panel.y + 20,
            column_width,
            panel.height - 23,
        )
        draw_text(
            surface,
            label,
            bold,
            MUTED,
            pygame.Rect(column.x, column.y, column.width, 16),
            "center",
        )
        temp_font = temperature if index == 0 else pygame.font.SysFont("Arial", 15, bold=True)
        draw_text(
            surface,
            fit_text(str(value), temp_font, column.width - 4),
            temp_font,
            TEXT,
            pygame.Rect(column.x, column.y + 15, column.width, 24),
            "center",
        )

        icon_center = (column.centerx - 22, column.y + 48)
        if is_raining:
            pygame.draw.circle(surface, WEATHER_ACCENT, (icon_center[0] - 3, icon_center[1]), 4)
            pygame.draw.circle(surface, WEATHER_ACCENT, (icon_center[0] + 2, icon_center[1] - 2), 5)
            pygame.draw.rect(surface, WEATHER_ACCENT, (icon_center[0] - 6, icon_center[1], 11, 4))
            pygame.draw.line(
                surface,
                WEATHER_ACCENT,
                (icon_center[0] - 3, icon_center[1] + 5),
                (icon_center[0] - 5, icon_center[1] + 8),
                2,
            )
            pygame.draw.line(
                surface,
                WEATHER_ACCENT,
                (icon_center[0] + 3, icon_center[1] + 5),
                (icon_center[0] + 1, icon_center[1] + 8),
                2,
            )
            status, status_color = "Pluie", WEATHER_ACCENT
        else:
            pygame.draw.circle(surface, DELAY, icon_center, 4)
            for dx, dy in ((0, -7), (0, 7), (-7, 0), (7, 0), (-5, -5), (5, -5), (-5, 5), (5, 5)):
                outward_x = dx + (3 if dx > 0 else -3 if dx < 0 else 0)
                outward_y = dy + (3 if dy > 0 else -3 if dy < 0 else 0)
                pygame.draw.line(
                    surface,
                    DELAY,
                    (icon_center[0] + dx, icon_center[1] + dy),
                    (icon_center[0] + outward_x, icon_center[1] + outward_y),
                    2,
                )
            status, status_color = "Sec", MUTED
        draw_text(
            surface,
            status,
            regular,
            status_color,
            pygame.Rect(column.centerx - 10, column.y + 40, column.width // 2 + 10, 17),
            "center",
        )


def render_dashboard(
    payload: dict,
    weather: dict | None = None,
    weather_error: str | None = None,
) -> pygame.Surface:
    pygame.font.init()
    surface = pygame.Surface(SCREEN_SIZE)
    surface.fill(BACKGROUND)

    regular = lambda size: pygame.font.SysFont("Arial", size)
    bold = lambda size: pygame.font.SysFont("Arial", size, bold=True)

    content = pygame.Rect(10, 10, 300, 460)
    pygame.draw.rect(surface, RED, (content.x, content.y, content.width, 75), border_top_left_radius=10)

    logo = pygame.Rect(content.x + 10, content.y + 15, 45, 45)
    pygame.draw.circle(surface, (233, 245, 245), logo.center, 22)
    draw_text(surface, "A", bold(27), (189, 57, 57), logo, align="center")
    draw_text(surface, "Maisons-Laffitte", bold(22), TEXT, pygame.Rect(content.x + 75, content.y, 215, 75))

    clock_panel = pygame.Rect(content.x, content.y + 85, content.width, 80)
    pygame.draw.rect(surface, PANEL, clock_panel, border_radius=18)
    if weather is None and weather_error is None:
        draw_text(
            surface,
            str(payload["clock"]),
            bold(52),
            RED,
            pygame.Rect(clock_panel.x, clock_panel.y, clock_panel.width, clock_panel.height),
            align="center",
        )
    else:
        draw_weather(surface, clock_panel, weather, weather_error)

    train_panel = pygame.Rect(content.x, content.y + 177, content.width, content.bottom - (content.y + 177))
    pygame.draw.rect(surface, PANEL, train_panel, border_radius=15)
    row_fonts = (bold(22), regular(14), bold(15), bold(17))
    column_widths = (45, 55, 130, 60)
    column_colors = (TEXT, DELAY, TEXT, TEXT)
    trains = payload["trains"]
    row_height = max(1, train_panel.height // max(1, len(trains)))

    for row_index, train in enumerate(trains):
        row_top = train_panel.y + row_index * row_height
        if row_top >= train_panel.bottom:
            break
        if row_index > 0:
            pygame.draw.line(surface, (42, 60, 101), (train_panel.x, row_top), (train_panel.right, row_top))

        values = (
            str(train["time"]),
            str(train["delay"]),
            fit_text(str(train["destination"]), row_fonts[2], column_widths[2] - 8),
            str(train["hour"]),
        )
        column_left = train_panel.x
        for column_index, (value, width) in enumerate(zip(values, column_widths)):
            cell = pygame.Rect(column_left + 4, row_top, width - 8, row_height)
            alignment = "center" if column_index == 0 else "right" if column_index == 3 else "left"
            if column_index == 1 and value.startswith("⚠️"):
                draw_warning_icon(surface, cell)
                cell.x += 13
                cell.width -= 13
                value = fit_text(value[2:], row_fonts[column_index], cell.width)
            draw_text(surface, value, row_fonts[column_index], column_colors[column_index], cell, alignment)
            column_left += width

    # INFO: 180 for rotation upside down
    rotation = 0
    return pygame.transform.rotate(surface, rotation)


def display_dashboard(
    payload: dict,
    screen: pygame.Surface,
    weather: dict | None = None,
    weather_error: str | None = None,
) -> None:
    dashboard = render_dashboard(payload, weather, weather_error)
    target = dashboard.get_rect().fit(screen.get_rect())
    dashboard = pygame.transform.smoothscale(dashboard, target.size)

    screen.fill(BACKGROUND)
    screen.blit(dashboard, target)
    pygame.display.flip()


def read_touch_point(bus: SMBus) -> tuple[int, int] | None:
    if bus.read_byte_data(TOUCH_ADDRESS, 0x02) & 0x0F == 0:
        return None

    data = bus.read_i2c_block_data(TOUCH_ADDRESS, 0x03, 4)
    x = ((data[0] & 0x0F) << 8) | data[1]
    y = ((data[2] & 0x0F) << 8) | data[3]
    return x, y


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
        try:
            weather = infos_meteo()
        except (requests.RequestException, KeyError, TypeError, ValueError, IndexError) as exc:
            print(f"Impossible de récupérer les informations météo: {exc}")
            weather_error = "Météo indisponible"

    display_dashboard(payload, screen, weather, weather_error)
    return weather, weather_error


def main() -> None:
    pygame.init()
    touch_bus = None
    try:
        if sys.platform == "linux":
            from smbus2 import SMBus

            try:
                touch_bus = SMBus(TOUCH_BUS)
            except OSError as exc:
                print(f"Impossible d'ouvrir le tactile I2C: {exc}")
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
                    event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE
                ):
                    running = False
                elif (
                    event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                    and CLOCK_AREA.collidepoint(event.pos)
                ):
                    weather, weather_error = toggle_weather(
                        payload, screen, weather, weather_error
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
                                payload, screen, weather, weather_error
                            )
                except OSError as exc:
                    print(f"Erreur de lecture du tactile I2C: {exc}")
                    touch_bus = None
                next_touch_poll = now + TOUCH_POLL_INTERVAL

            if time.monotonic() >= next_refresh:
                try:
                    payload = request_screen_data()
                    display_dashboard(payload, screen, weather, weather_error)
                except (requests.RequestException, ValueError) as exc:
                    print(f"Impossible to refresh screen data: {exc}")
                next_refresh = time.monotonic() + REFRESH_INTERVAL

            frame_clock.tick(30)
    finally:
        if touch_bus is not None:
            touch_bus.close()
        pygame.quit()


if __name__ == "__main__":
    main()