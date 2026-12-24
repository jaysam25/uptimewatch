from pathlib import Path
import requests

sites = Path("sites.txt").read_text().splitlines()

for site in sites:
    try:
        response = requests.get(site, timeout=5)

        if response.status_code < 400:
            status = "UP"
        else:
            status = "DOWN"

        print(site, status, response.status_code)

    except requests.exceptions.RequestException:
        print(site, "DOWN", "Connection Error")
