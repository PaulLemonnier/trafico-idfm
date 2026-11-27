"""Configuration and visual constants for the Pygame dashboard."""

import pygame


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
