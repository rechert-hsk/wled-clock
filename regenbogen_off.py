#!/usr/bin/env python3
"""Schaltet den WLED unter 192.168.178.148 aus."""

from __future__ import annotations

import json
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


WLED_IP = "192.168.178.148"
WLED_URL = f"http://{WLED_IP}"


def wled_ausschalten() -> dict:
    payload = json.dumps({"on": False}).encode("utf-8")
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


def main() -> int:
    try:
        antwort = wled_ausschalten()
        print(f"WLED {WLED_IP} wurde ausgeschaltet.")
        print(f"Antwort: {antwort}")
        return 0
    except (HTTPError, URLError, TimeoutError, OSError, RuntimeError) as fehler:
        print(f"WLED konnte nicht ausgeschaltet werden: {fehler}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
