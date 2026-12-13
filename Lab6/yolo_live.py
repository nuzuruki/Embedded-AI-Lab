from picamera2 import Picamera2
from ultralytics import YOLO
import cv2
import time

model = YOLO("yolo11n.pt")

camera = Picamera2()
config = camera.create_preview_configuration(
    main={"size": (640, 480), "format": "RGB888"}
)
camera.configure(config)
camera.start()
time.sleep(2)

print("s = zapisz klatke, q = wyjscie")

while True:
    frame = camera.capture_array()
    results = model(frame, conf=0.5, verbose=False)
    annotated_frame = results[0].plot()
    cv2.imshow("YOLO - Raspberry Pi", annotated_frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("s"):
        nazwa = f"live_{time.strftime('%H%M%S')}.jpg"
        cv2.imwrite(nazwa, annotated_frame)
        print("Zapisano:", nazwa)
    if key == ord("q"):
        break

camera.stop()
cv2.destroyAllWindows()