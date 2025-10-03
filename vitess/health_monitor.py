# Change URLs to cloud endpoints if running distributed Vitess.

import requests
import os

VTGATE_HEALTH = os.getenv("VITESS_HEALTH_URL", "http://localhost:15001/healthz")
VTABLET_HEALTH = os.getenv("VITESS_TABLET_HEALTH_URL", "http://localhost:15306/healthz")

def check_vitess_health():
    for url in [VTGATE_HEALTH, VTABLET_HEALTH]:
        try:
            resp = requests.get(url)
            print(f"{url}: {resp.status_code} {resp.text}")
        except Exception as e:
            print(f"{url} ERROR: {e}")

if __name__ == "__main__":
    check_vitess_health()
