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
            print(f"park {pid}: attempt {i + 1} failed: {e}")
            time.sleep(5)
    return None

def rows(pid, data, now):
    def one(r, land):
        return {"collected_utc": now, "park_id": pid, "park": PARKS[pid], "land": land, "ride_id": r["id"],
                "ride": r["name"], "is_open": r["is_open"], "wait_minutes": r["wait_time"], "last_updated_utc": r["last_updated"]}
    out = [one(r, l["name"]) for l in data.get("lands", []) for r in l.get("rides", [])]
    out += [one(r, "") for r in data.get("rides", [])]
    return out

def main():
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    allrows = []
    for pid in PARKS:
        d = fetch(pid)
        if d:
            allrows += rows(pid, d, now)
    os.makedirs("data", exist_ok=True)
    path = f"data/{now[:7]}.csv"
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerows(allrows)
    print(f"{now}: wrote {len(allrows)} rows to {path}")

if __name__ == "__main__":
    main()
