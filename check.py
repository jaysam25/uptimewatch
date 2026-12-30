import sys
from datetime import datetime
from pathlib import Path

import requests

# Configure log file
log_file = Path("results/uptime.log")
log_file.parent.mkdir(parents=True, exist_ok=True)

# Read websites
sites = Path("sites.txt").read_text().splitlines()

# Display headings
print(f"{'WEBSITE':<45} {'STATUS':<10} {'CODE':<10} {'TIME (ms)':<10}")
print("-" * 80)

any_down = False

for site in sites:
    try:
        response = requests.get(site, timeout=5)

        if response.status_code < 400:
            status = "UP"
        else:
            status = "DOWN"
            any_down = True

        response_time = round(response.elapsed.total_seconds() * 1000)

        # Save result to log
        with log_file.open("a") as log:
            log.write(
                f"{datetime.now().isoformat()} | "
                f"{site} | {status} | "
                f"{response.status_code} | {response_time} ms\n"
            )

        print(
            f"{site:<45} "
            f"{status:<10} "
            f"{response.status_code:<10} "
            f"{response_time:<10}"
        )

    except requests.exceptions.RequestException:
        any_down = True

        # Save connection failure to log
        with log_file.open("a") as log:
            log.write(
                f"{datetime.now().isoformat()} | "
                f"{site} | DOWN | ERROR | -\n"
            )

        print(
            f"{site:<45} "
            f"{'DOWN':<10} "
            f"{'ERROR':<10} "
            f"{'-':<10}"
        )

sys.exit(1 if any_down else 0)
