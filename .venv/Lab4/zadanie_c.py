"""Zadanie C: maksymalna predkosc obrotowa w czasie 10 s."""
import time
from mpu6050 import mpu6050

sensor = mpu6050(0x68)
sensor.set_gyro_range(sensor.GYRO_RANGE_2000DEG)
maks = {"x": 0.0, "y": 0.0, "z": 0.0}

print("Pomiar przez 10 s - obracaj czujnikiem")
koniec = time.monotonic() + 10
while time.monotonic() < koniec:
    g = sensor.get_gyro_data()
    for os in maks:
        maks[os] = max(maks[os], abs(g[os]))
    time.sleep(0.01)

print("Maksymalna predkosc obrotowa:")
for os, wartosc in maks.items():
    print(f"{os.upper()}: {wartosc:.1f} deg/s")
