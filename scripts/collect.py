"""Record current wait times for Disney and Universal parks from Queue-Times.

Runs every 15 minutes via GitHub Actions. Appends one row per ride to
data/YYYY-MM.csv. Data: Powered by Queue-Times.com (https://queue-times.com/).
Python standard library only.
"""
import csv, json, os, time, urllib.request
from datetime import datetime, timezone

PARKS = {
    5: "EPCOT", 6: "Magic Kingdom", 7: "Hollywood Studios", 8: "Animal Kingdom",
    16: "Disneyland", 17: "Disney California Adventure",
    64: "Islands of Adventure", 65: "Universal Studios Florida", 334: "Epic Universe",
    66: "Universal Studios Hollywood",
}
FIELDS = ["collected_utc", "park_id", "park", "land", "ride_id", "ride", "is_open", "wait_minutes", "last_updated_utc"]

def fetch(pid, tries=3):
    url = f"https://queue-times.com/parks/{pid}/queue_times.json"
    req = urllib.request.Request(url, headers={"User-Agent": "worth-the-wait student research (github.com/ariannatucker)"})
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
