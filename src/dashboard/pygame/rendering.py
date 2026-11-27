"""Drawing functions for the Pygame dashboard."""

import pygame

from src.dashboard.pygame.config import (
    BACKGROUND,
    DELAY,
    MUTED,
    PANEL,
    RED,
    SCREEN_SIZE,
    TEXT,
    WEATHER_ACCENT,
)


def get_regular_font(size: int) -> pygame.font.Font:
    return pygame.font.SysFont("Arial", size)


def get_bold_font(size: int) -> pygame.font.Font:
    return pygame.font.SysFont("Arial", size, bold=True)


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
        position = (
            area.centerx - rendered.get_width() // 2,
            area.centery - rendered.get_height() // 2,
        )
    elif align == "right":
        position = (
            area.right - rendered.get_width(),
            area.centery - rendered.get_height() // 2,
        )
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
    pygame.draw.line(
        surface, BACKGROUND, (center_x, top + 4), (center_x, bottom - 4), 2
    )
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
            get_bold_font(19),
            TEXT,
            panel,
            align="center",
        )
        return

    regular = get_regular_font(13)
    bold = get_bold_font(15)
    temperature = get_bold_font(24)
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
        temp_font = temperature if index == 0 else get_bold_font(15)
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
            pygame.draw.circle(
                surface, WEATHER_ACCENT, (icon_center[0] - 3, icon_center[1]), 4
            )
            pygame.draw.circle(
                surface, WEATHER_ACCENT, (icon_center[0] + 2, icon_center[1] - 2), 5
            )
            pygame.draw.rect(
                surface, WEATHER_ACCENT, (icon_center[0] - 6, icon_center[1], 11, 4)
            )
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
            for dx, dy in (
                (0, -7),
                (0, 7),
                (-7, 0),
                (7, 0),
                (-5, -5),
                (5, -5),
                (-5, 5),
                (5, 5),
            ):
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
            pygame.Rect(
                column.centerx - 10,
                column.y + 40,
                column.width // 2 + 10,
                17,
            ),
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

    content = pygame.Rect(10, 10, 300, 460)
    pygame.draw.rect(
        surface,
        RED,
        (content.x, content.y, content.width, 75),
        border_top_left_radius=10,
    )

    logo = pygame.Rect(content.x + 10, content.y + 15, 45, 45)
    pygame.draw.circle(surface, (233, 245, 245), logo.center, 22)
    draw_text(surface, "A", get_bold_font(27), (189, 57, 57), logo, align="center")
    draw_text(
        surface,
        "Maisons-Laffitte",
        get_bold_font(22),
        TEXT,
        pygame.Rect(content.x + 75, content.y, 215, 75),
    )

    clock_panel = pygame.Rect(content.x, content.y + 85, content.width, 80)
    pygame.draw.rect(surface, PANEL, clock_panel, border_radius=18)
    if weather is None and weather_error is None:
        draw_text(
            surface,
            str(payload["clock"]),
            get_bold_font(52),
            RED,
            pygame.Rect(
                clock_panel.x,
                clock_panel.y,
                clock_panel.width,
                clock_panel.height,
            ),
            align="center",
        )
    else:
        draw_weather(surface, clock_panel, weather, weather_error)

    train_panel = pygame.Rect(
        content.x,
        content.y + 177,
        content.width,
        content.bottom - (content.y + 177),
    )
    pygame.draw.rect(surface, PANEL, train_panel, border_radius=15)
    row_fonts = (
        get_bold_font(22),
        get_regular_font(14),
        get_bold_font(15),
        get_bold_font(17),
    )
    column_widths = (45, 55, 130, 60)
    column_colors = (TEXT, DELAY, TEXT, TEXT)
    trains = payload["trains"]
    row_height = max(1, train_panel.height // max(1, len(trains)))

    for row_index, train in enumerate(trains):
        row_top = train_panel.y + row_index * row_height
        if row_top >= train_panel.bottom:
            break
        if row_index > 0:
            pygame.draw.line(
                surface,
                (42, 60, 101),
                (train_panel.x, row_top),
                (train_panel.right, row_top),
            )

        values = (
            str(train["time"]),
            str(train["delay"]),
            fit_text(
                str(train["destination"]),
                row_fonts[2],
                column_widths[2] - 8,
            ),
            str(train["hour"]),
        )
        column_left = train_panel.x
        for column_index, (value, width) in enumerate(
            zip(values, column_widths)
        ):
            cell = pygame.Rect(
                column_left + 4,
                row_top,
                width - 8,
                row_height,
            )
            alignment = (
                "center"
                if column_index == 0
                else "right"
                if column_index == 3
                else "left"
            )
            if column_index == 1 and value.startswith("⚠️"):
                draw_warning_icon(surface, cell)
                cell.x += 13
                cell.width -= 13
                value = fit_text(
                    value[2:],
                    row_fonts[column_index],
                    cell.width,
                )
            draw_text(
                surface,
                value,
                row_fonts[column_index],
                column_colors[column_index],
                cell,
                alignment,
            )
            column_left += width

    # INFO: 180 for rotation upside down
    return pygame.transform.rotate(surface, 0)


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
