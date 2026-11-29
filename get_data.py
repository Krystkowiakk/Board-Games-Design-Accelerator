"""Download the BoardGameGeek data this analysis needs into data/.

A Kaggle dataset of the BoardGameGeek games with at least 500 user ratings, last updated in 2021, as shared by
Macalester College's statistics department: https://mac-stat.github.io/data/boardgamegeeks_codebook.html

Usage: python get_data.py   (standard library only; 8 MB)
"""

import urllib.request
from pathlib import Path

URL = "https://mac-stat.github.io/data/boardgamegeeks.csv"
TARGET = Path(__file__).parent / "data" / "boardgamegeeks.csv"


def main():
    TARGET.parent.mkdir(exist_ok=True)
    with urllib.request.urlopen(URL, timeout=120) as response:
        TARGET.write_bytes(response.read())
    print(f"{TARGET.name}: {TARGET.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
