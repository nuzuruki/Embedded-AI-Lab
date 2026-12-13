import sys
import math
import mediapipe as mp

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

# Nazwa zdjęcia z linii poleceń, domyślnie photo.jpg
plik = sys.argv[1] if len(sys.argv) > 1 else "photo.jpg"

options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=RunningMode.IMAGE,
    num_hands=1,
    min_hand_detection_confidence=0.3
)


def odl(a, b):
    """Odległość między dwoma punktami dłoni (w płaszczyźnie x-y)."""
    return math.hypot(a.x - b.x, a.y - b.y)


def palec_wyprostowany(hand, tip, pip):
    """Palec jest wyprostowany, gdy czubek jest dalej od nadgarstka niż staw PIP.
    Działa niezależnie od tego, czy dłoń jest pionowo, czy bokiem."""
    return odl(hand[tip], hand[0]) > odl(hand[pip], hand[0])


with HandLandmarker.create_from_options(options) as landmarker:
    image = mp.Image.create_from_file(plik)
    result = landmarker.detect(image)

    if not result.hand_landmarks:
        print("Nie wykryto dłoni.")
        sys.exit()

    hand = result.hand_landmarks[0]

    # Stan palców (czubek, staw PIP)
    index_up  = palec_wyprostowany(hand, 8, 6)
    middle_up = palec_wyprostowany(hand, 12, 10)
    ring_up   = palec_wyprostowany(hand, 16, 14)
    pinky_up  = palec_wyprostowany(hand, 20, 18)
    palce_zgiete = not (index_up or middle_up or ring_up or pinky_up)

    # Kciuk: oś y rośnie w DÓŁ obrazu
    kciuk_gora = hand[4].y < hand[3].y < hand[2].y
    kciuk_dol  = hand[4].y > hand[3].y > hand[2].y

    print(f"Zdjęcie: {plik}")
    print(f"Wskazujący: {index_up}, środkowy: {middle_up}, "
          f"serdeczny: {ring_up}, mały: {pinky_up}")
    print("--- Wynik ---")

    # 1. Palec wskazujący
    if index_up and not middle_up and not ring_up and not pinky_up:
        print("Palec wskazujący wyprostowany")

    # 2. Palec środkowy
    elif middle_up and not index_up and not ring_up and not pinky_up:
        print("Palec środkowy wyprostowany")

    # 3. Kciuk w górę / w dół
    elif palce_zgiete and kciuk_gora:
        print("Gest OK (kciuk w górę)")
    elif palce_zgiete and kciuk_dol:
        print("Gest NIE OK (kciuk w dół)")

    else:
        print("Nie rozpoznano gestu")
