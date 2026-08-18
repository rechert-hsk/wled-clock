#!/usr/bin/env python3
"""Startet den eingebauten WLED-Effekt 115 (Blends)."""

from __future__ import annotations

import argparse
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


WLED_IP = "192.168.178.148"
WLED_URL = f"http://{WLED_IP}"


def wled_blends_payload(brightness: int, speed: int, intensity: int) -> dict:
    """Payload im gleichen Segment-Stil wie das Referenzprojekt."""
    return {
        "on": True,
        "bri": brightness,
        "seg": [
            {
                "id": 0,
                "start": 0,
                "stop": 1000,
                "fx": 115,     # WLED: Blends
                "sx": speed,   # Effektgeschwindigkeit
                "ix": intensity,
                "pal": 11,     # Rainbow-Palette: alle Regenbogenfarben
                "grp": 1,
                "spc": 0,
                "frz": False,
                "on": True,
            },
            # Eventuelle alte weitere Segmente abschalten.
            {"id": 1, "stop": 0},
        ],
    }


def blends_starten(brightness: int, speed: int, intensity: int) -> dict:
    payload = json.dumps(
        wled_blends_payload(brightness, speed, intensity),
        separators=(",", ":"),
    ).encode("utf-8")
    anfrage = Request(
        f"{WLED_URL}/json/state",
        data=payload,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    with urlopen(anfrage, timeout=5) as antwort:
        return json.loads(antwort.read().decode("utf-8"))


def argumente() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--brightness",
        type=int,
        default=160,
        help="WLED-Helligkeit von 1 bis 255 (Standard: 160).",
    )
    parser.add_argument(
        "--speed",
        type=int,
        default=70,
        help="Blends-Geschwindigkeit von 0 bis 255 (Standard: 70).",
    )
    parser.add_argument(
        "--intensity",
        type=int,
        default=90,
        help="Blends-Intensität von 0 bis 255 (Standard: 90).",
    )
    return parser.parse_args()


def main() -> int:
    args = argumente()
    if not 1 <= args.brightness <= 255:
        print("--brightness muss zwischen 1 und 255 liegen.", file=sys.stderr)
        return 2
    if not 0 <= args.speed <= 255 or not 0 <= args.intensity <= 255:
        print("--speed und --intensity müssen zwischen 0 und 255 liegen.", file=sys.stderr)
        return 2

    try:
        antwort = blends_starten(args.brightness, args.speed, args.intensity)
        print(f"WLED {WLED_IP}: Effekt 115 (Blends) gestartet.")
        print(f"Antwort: {antwort}")
        return 0
    except (HTTPError, URLError, TimeoutError, OSError, RuntimeError) as fehler:
        print(f"WLED konnte nicht angesprochen werden: {fehler}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
