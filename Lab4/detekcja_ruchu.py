"""Zadanie 3: detekcja ruchu z akcelerometru."""
from mpu6050 import mpu6050
import math
import time

PROG = 12  # m/s^2, punkt startowy do doboru eksperymentalnego

sensor = mpu6050(0x68)

while True:
    a = sensor.get_accel_data()
    magnitude = math.sqrt(a["x"]**2 + a["y"]**2 + a["z"]**2)
    print(f"Przyspieszenie: {magnitude:.2f}")
    if magnitude > PROG:
        print("WYKRYTO RUCH!")
    time.sleep(0.1)
