# Lab 4: Obsluga czujnikow I2C na Raspberry Pi

Czujniki na magistrali I2C-1: VL53L0X (0x29) i MPU-6050 (0x68).

## Uruchomienie

    pip install -r requirements.txt
    python zadanie_a.py

## Programy

- mpu_test.py: odczyt MPU-6050 (zadanie 2)
- detekcja_ruchu.py: detekcja ruchu (zadanie 3)
- vl53_test.py: pomiar odleglosci (zadanie 4)
- detektor_zblizenia.py: detektor zblizenia (zadanie 5)
- zadanie_a.py: alarm odleglosci
- zadanie_b.py: trzy strefy
- zadanie_c.py: maksymalna predkosc obrotowa
- zadanie_d.py: polaczenie danych z dwoch czujnikow

## Odpowiedzi do sprawozdania

**Dlaczego oba urzadzenia moga byc podlaczone jednoczesnie do SDA i SCL?**
Kazde ma inny adres (0x29 i 0x68). Master wysyla adres i odpowiada tylko wybrany uklad. Wyjscia open-drain z rezystorami podciagajacymi zapobiegaja zwarciom na magistrali.

**Ktory czujnik lepiej wykrywa statyczne przechylenie?**
Akcelerometr, bo mierzy kierunek przyspieszenia ziemskiego takze w bezruchu.

**Ktory czujnik lepiej wykrywa szybki obrot?**
Zyroskop, bo bezposrednio mierzy predkosc katowa.
