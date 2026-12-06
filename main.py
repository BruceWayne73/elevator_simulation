
from gpiozero import LED, Button
from time import sleep
from threading import Lock

# -----------------------------
# AYARLAR
# -----------------------------

MOVE_TIME = 2
DOOR_TIME = 3
PASS_LED_TIME = 0.7

current_floor = 1
pending_calls = set()

lock = Lock()

# -----------------------------
# LED TANIMLAMALARI
# -----------------------------

red_leds = {
    1: LED(17),
    2: LED(27),
    3: LED(22),
    4: LED(23)
}

green_led = LED(24)

# Başlangıç katı
red_leds[current_floor].on()

# -----------------------------
# BUTON TANIMLAMALARI
# -----------------------------

buttons = {
    1: Button(5, pull_up=True, bounce_time=0.1),
    2: Button(6, pull_up=True, bounce_time=0.1),
    3: Button(13, pull_up=True, bounce_time=0.1),
    4: Button(19, pull_up=True, bounce_time=0.1)
}

# -----------------------------
# ÇAĞRI KAYDETME
# -----------------------------

def register_call(floor):

    with lock:
        pending_calls.add(floor)

    print(f"{floor}. kat çağrıldı!")


for floor, button in buttons.items():
    button.when_pressed = lambda f=floor: register_call(f)

# -----------------------------
# EN YAKIN KATI SEÇME
# -----------------------------

def select_next_floor():

    with lock:

        if not pending_calls:
            return None

        target = min(
            pending_calls,
            key=lambda floor: (
                abs(floor - current_floor),
                -floor
            )
        )

        return target

# -----------------------------
# KAPI KONTROLÜ
# -----------------------------

def open_door():

    print("Kapı açılıyor...")

    green_led.on()

    sleep(DOOR_TIME)

    green_led.off()

    print("Kapı kapandı.")

# -----------------------------
# ASANSÖR HAREKETİ
# -----------------------------

def move_one_floor(target):

    global current_floor

    # Önceki katın LED'ini söndür
    red_leds[current_floor].off()

    # Hareket süresi
    sleep(MOVE_TIME)

    # Bir sonraki kata ulaş
    if target > current_floor:
        current_floor += 1
    else:
        current_floor -= 1

    # Yeni katın LED'ini yak
    red_leds[current_floor].on()

    print(f"Asansör {current_floor}. kata geldi.")

    # LED'in görünür kalmasını sağla
    sleep(PASS_LED_TIME)

# -----------------------------
# ANA PROGRAM
# -----------------------------

print("Asansör sistemi başlatıldı.")
print("Başlangıç katı:", current_floor)

try:

    while True:

        # Her döngüde en yakın çağrıyı yeniden belirle
        target = select_next_floor()

        if target is None:
            sleep(0.05)
            continue

        # Çağrı mevcut kattaysa kapıyı aç
        if target == current_floor:

            with lock:
                pending_calls.discard(target)

            open_door()

        else:

            # Sadece bir kat ilerle.
            # Sonraki döngüde çağrılar tekrar kontrol edilir.
            move_one_floor(target)

except KeyboardInterrupt:

    print("\nAsansör sistemi kapatılıyor...")

finally:

    for button in buttons.values():
        button.close()

    for led in red_leds.values():
        led.close()

    green_led.close()

    print("Sistem kapatıldı.")
