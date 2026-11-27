import time
from smbus2 import SMBus

BUS = 1
ADDR = 0x38

with SMBus(BUS) as bus:
    print("Lecture tactile en cours (Ctrl+C pour quitter)...")
    while True:
        try:
            touches = bus.read_byte_data(ADDR, 0x02) & 0x0F
            if touches > 0:
                data = bus.read_i2c_block_data(ADDR, 0x03, 4)
                x = ((data[0] & 0x0F) << 8) | data[1]
                y = ((data[2] & 0x0F) << 8) | data[3]
                print(f"Touches: {touches} | X: {x} | Y: {y}")
        except OSError as e:
            print(f"Erreur I2C: {e}")
        time.sleep(0.05)