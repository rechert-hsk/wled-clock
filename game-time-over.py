from time import sleep
import time

def send_wled_json(ip, json_data):
    import requests
    url = f"http://{ip}/json/state"
    try:
        response = requests.post(url, json=json_data, timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error sending JSON to WLED device at {ip}: {e}")
        return None
    

# Funktion zum setzen der erste n LEDs auf eine bestimmte Farbe
def set_first_n_leds_color(ip, n, color):
    # Wir nutzen einen einzigen Segment-Ansatz mit dem "i" (Individual) Parameter.
    # Das ist robuster als das ständige Ändern von Segment-Grenzen.
    
    seg0 = {
        "id": 0,
        "start": 0,
        "stop": 1000,       # Deckt sicher alle LEDs ab
        "fx": 1,            # Effekt: Solid
        "sx": 128,
        "ix": 128,
        "grp": 1,
        "spc": 0,
        "on": True,
        # Wir definieren explizit zwei Bereiche im "i" Array:
        # 1. Von 0 bis n: Die Farbe
        # 2. Von n bis 1000: Schwarz (Aus)
        # Das überschreibt hart jeden vorherigen Zustand für jede LED.
        "i": [0, n, color, n, 1000, [0, 0, 0]]
    }

    # Segment 1 (und alle anderen) löschen wir, indem wir stop=0 senden.
    # Das verhindert Konflikte mit alten Segmenten, falls welche da waren.
    seg1 = {
        "id": 1,
        "stop": 0
    }

    json_data = {
        "on": True,
        "bri": 200,
        "seg": [seg0, seg1]
    }

    print(f"Sending JSON to WLED at {ip}: {json_data}")

    return send_wled_json(ip, json_data)

# 30 minuten countdown 
if __name__ == "__main__":

    maximale_minuten = 30
    wled_ip = "192.168.178.148"
    verbleibende_minuten = maximale_minuten
    time = time.localtime()
    while True:
        leds_zu_färben_minuten = int(round(verbleibende_minuten / 5 * 4) )
        color = [0, 0, 255]  # Blau
        response = set_first_n_leds_color(wled_ip, leds_zu_färben_minuten, color)
        if response:
            print(f"Successfully set the first {leds_zu_färben_minuten} LEDs color for minutes:", response)
       
        sleep(60)  # Warte eine Minute
        verbleibende_minuten -= 1
        if verbleibende_minuten < 0:
            break

    # blinken alle LEDs rot
    for _ in range(20):
        response_on = set_first_n_leds_color(wled_ip, 24, [255, 0, 0])  # Rot
        sleep(0.5)
        response_off = set_first_n_leds_color(wled_ip, 0, [0, 0, 0])  # Aus
        sleep(0.5)
    
