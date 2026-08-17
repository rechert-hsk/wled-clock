from time import sleep
import requests

def send_wled_json(ip, json_data):
  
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
        "bri": 10,
        "seg": [seg0, seg1]
    }

    print(f"Sending JSON to WLED at {ip}: {json_data}")

    return send_wled_json(ip, json_data)

# testen der Funktion
if __name__ == "__main__":

    while True:
        aktuelle_zeit = __import__('time').strftime("%H:%M:%S", __import__('time').localtime())
        minuten = int(aktuelle_zeit.split(":")[1])
        
        leds_zu_färben = minuten // 5 * 2  # Jede LED repräsentiert
        print(f"Aktuelle Zeit: {aktuelle_zeit}, LEDs zu färben: {leds_zu_färben}")
        wled_ip = "192.168.178.148"

        color = [0, 0, 255]  # Blau
        response = set_first_n_leds_color(wled_ip, leds_zu_färben, color)
        if response:
            print(f"Successfully set the first {leds_zu_färben} LEDs color:", response)

        sleep(5)    

        stunden = int(aktuelle_zeit.split(":")[0]) 
        print(f"Aktuelle Zeit: {aktuelle_zeit}, LEDs zu färben für Stunden: {stunden}")
        leds_zu_färben_stunden = stunden 
        color = [255, 0, 0]  # Rot
        response = set_first_n_leds_color(wled_ip, leds_zu_färben_stunden, color)
        if response:
            print(f"Successfully set the first {leds_zu_färben_stunden} LEDs color for hours:", response)

        sleep(5)

#    n_leds = 2      # Stellen Sie sicher, dass dies 24 ist für den vollen Ring
#    color = [0, 0, 255]  # Rot
#    response = set_first_n_leds_color(wled_ip, n_leds, color)
#    if response:
#        print("Successfully set the first n LEDs color:", response)

