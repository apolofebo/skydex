"""Acquire the pinned Unite products in a user cache."""

import csv
import hashlib
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parent


def fetch(cache):
    cache.mkdir(parents=True, exist_ok=True)
    for row in csv.DictReader((ROOT / "sources.csv").open()):
        path = cache / row["file"]
        if path.exists():
            data = path.read_bytes()
        else:
            print("Fetching", path.name, flush=True)
            req = requests.get(row["url"], timeout=180)
            req.raise_for_status()
            data = req.content
        if hashlib.sha256(data).hexdigest() != row["sha256"]:
            raise ValueError(
                f"{path.name} has changed. Review the source before using."
            )
        if not path.exists():
            path.write_bytes(data)
