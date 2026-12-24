from pathlib import Path
import requests

sites = Path("sites.txt").read_text().splitlines()

print(f"{'WEBSITE':<45} {'STATUS':<10} {'CODE':<10} {'TIME (ms)':<10}")
print("-" * 80)

for site in sites:
    try:
        response = requests.get(site, timeout=5)

        if response.status_code < 400:
            status = "UP"
        else:
            status = "DOWN"

        response_time = round(response.elapsed.total_seconds() * 1000)

        print(
            f"{site:<45} "
            f"{status:<10} "
            f"{response.status_code:<10} "
            f"{response_time:<10}"
        )

    except requests.exceptions.RequestException:
        print(
            f"{site:<45} "
            f"{'DOWN':<10} "
            f"{'ERROR':<10} "
            f"{'-':<10}"
        )
