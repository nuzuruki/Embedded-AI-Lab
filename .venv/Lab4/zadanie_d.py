"""Zadanie D: polaczenie danych z MPU-6050 i VL53L0X."""
import math
import time
import board
import adafruit_vl53l0x
from mpu6050 import mpu6050

MOVEMENT_LIMIT = 12.0  # m/s^2
DISTANCE_LIMIT = 300  # mm

mpu = mpu6050(0x68)
tof = adafruit_vl53l0x.VL53L0X(board.I2C())

while True:
    a = mpu.get_accel_data()
    magnitude = math.sqrt(a["x"]**2 + a["y"]**2 + a["z"]**2)
    distance = tof.range
    stan = "ALARM" if magnitude > MOVEMENT_LIMIT and distance < DISTANCE_LIMIT else "OK"
    print(f"a={magnitude:.2f} m/s^2  d={distance} mm  {stan}")
    time.sleep(0.1)
