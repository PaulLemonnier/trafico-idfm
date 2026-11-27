"""I2C touchscreen helpers."""

from __future__ import annotations

from typing import TYPE_CHECKING

from src.dashboard.pygame.config import TOUCH_ADDRESS, TOUCH_BUS

if TYPE_CHECKING:
    from smbus2 import SMBus


def open_touch_bus() -> SMBus | None:
    try:
        from smbus2 import SMBus
    except ImportError as exc:
        print(f"Tactile I2C indisponible: {exc}")
        return None

    try:
        return SMBus(TOUCH_BUS)
    except OSError as exc:
        print(f"Impossible d'ouvrir le tactile I2C: {exc}")
        return None


def read_touch_point(bus: SMBus) -> tuple[int, int] | None:
    if bus.read_byte_data(TOUCH_ADDRESS, 0x02) & 0x0F == 0:
        return None

    data = bus.read_i2c_block_data(TOUCH_ADDRESS, 0x03, 4)
    x = ((data[0] & 0x0F) << 8) | data[1]
    y = ((data[2] & 0x0F) << 8) | data[3]
    return x, y
