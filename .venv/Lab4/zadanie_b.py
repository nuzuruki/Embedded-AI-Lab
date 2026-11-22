"""Zadanie B: trzy strefy odleglosci."""
import time
import board
import adafruit_vl53l0x

sensor = adafruit_vl53l0x.VL53L0X(board.I2C())

while True:
    d = sensor.range
    if d > 500:
        strefa = "DALEKO"
    elif d >= 200:
        strefa = "BLISKO"
    else:
        strefa = "ALARM"
    print(f"{d} mm: {strefa}")
    time.sleep(0.2)
