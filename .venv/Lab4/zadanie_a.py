"""Zadanie A: alarm odleglosci. Dla d = 300 mm przyjeto ALARM."""
import time
import board
import adafruit_vl53l0x

sensor = adafruit_vl53l0x.VL53L0X(board.I2C())

while True:
    d = sensor.range
    print(f"{d} mm: {'BEZPIECZNIE' if d > 300 else 'ALARM'}")
    time.sleep(0.2)
