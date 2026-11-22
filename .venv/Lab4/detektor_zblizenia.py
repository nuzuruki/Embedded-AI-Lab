"""Zadanie 5: detektor zblizenia."""
import board
import adafruit_vl53l0x
import time

sensor = adafruit_vl53l0x.VL53L0X(board.I2C())

while True:
    distance = sensor.range
    if distance < 100:
        print("UWAGA - obiekt bardzo blisko!")
    elif distance < 300:
        print("Obiekt blisko")
    else:
        print("Brak obiektu w poblizu")
    time.sleep(0.2)
