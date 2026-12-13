from picamera2 import Picamera2
from ultralytics import YOLO
import cv2
import time

# ===== USTAWIENIA =====
CONF = 0.3            # 6.3: sprawdz 0.3 i 0.7
PROG_PERSON = 0.6     # 6.3: osoba liczona tylko przy confidence >= tego progu
WYBRANY = "cup"       # 6.4: np. bottle, chair, backpack, cup, book
# ======================

model = YOLO("yolo11n.pt")
camera = Picamera2()
config = camera.create_preview_configuration(main={"size": (640, 480), "format": "RGB888"})
camera.configure(config)
camera.start()
time.sleep(2)

print(f"CONF={CONF}, wybrany obiekt: {WYBRANY}")
print("s = zapisz klatke, q = wyjscie")
ostatni_stan = None

while True:
    frame = camera.capture_array()
    result = model(frame, conf=CONF, verbose=False)[0]

    persons = 0
    wybrany_jest = False
    for box in result.boxes:
        name = model.names[int(box.cls[0])]
        confidence = float(box.conf[0])
        if name == "person" and confidence >= PROG_PERSON:   # 6.1 + 6.3
            persons += 1
        if name == WYBRANY:                                   # 6.4
            wybrany_jest = True

    komunikaty = []
    if persons > 0:
        komunikaty.append("WYKRYTO CZLOWIEKA!")              # 6.1
    komunikaty.append(f"Liczba osob: {persons}")             # 6.2
    if wybrany_jest:
        komunikaty.append(f"OBJECT DETECTED ({WYBRANY})")    # 6.4

    stan = " | ".join(komunikaty)
    if stan != ostatni_stan:
        print(stan)
        ostatni_stan = stan

    annotated = result.plot()
    for i, tekst in enumerate(komunikaty):
        cv2.putText(annotated, tekst, (10, 30 + i * 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    cv2.putText(annotated, f"conf={CONF}", (10, 465), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.imshow("YOLO - zadania", annotated)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("s"):
        nazwa = f"zad6_{time.strftime('%H%M%S')}.jpg"
        cv2.imwrite(nazwa, annotated)
        print("Zapisano:", nazwa)
    if key == ord("q"):
        break

camera.stop()
cv2.destroyAllWindows()
