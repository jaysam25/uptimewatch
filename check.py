from pathlib import Path

sites = Path("sites.txt").read_text().splitlines()

for site in sites:
    print(site)
