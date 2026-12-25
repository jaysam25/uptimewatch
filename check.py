import sys
from pathlib import Path

import requests


# Read websites from sites.txt
sites = Path("sites.txt").read_text().splitlines()

# Print table headings
print(f"{'WEBSITE':<45} {'STATUS':<10} {'CODE':<10} {'TIME (ms)':<10}")
print("-" * 80)

# Track whether any website is down
any_down = False

# Check each website
for site in sites:
    try:
        response = requests.get(site, timeout=5)

        # Determine website status
        if response.status_code < 400:
            status = "UP"
        else:
            status = "DOWN"
            any_down = True

        # Convert response time to milliseconds
        response_time = round(response.elapsed.total_seconds() * 1000)

        # Display result
        print(
            f"{site:<45} "
            f"{status:<10} "
            f"{response.status_code:<10} "
            f"{response_time:<10}"
        )

    except requests.exceptions.RequestException:
        # Handle connection errors and timeouts
        any_down = True

        print(
            f"{site:<45} "
            f"{'DOWN':<10} "
            f"{'ERROR':<10} "
            f"{'-':<10}"
        )

# Return exit code 1 if any website is down, otherwise 0
sys.exit(1 if any_down else 0)
