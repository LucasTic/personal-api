import json
import urllib.request
from whoop_token import get_access_token

token = get_access_token()

request = urllib.request.Request(
    "https://api.prod.whoop.com/developer/v2/cycle?limit=5",
    headers={"Authorization": "Bearer " + token, "User-Agent": "personal-api/1.0"}
)
cycles = json.load(urllib.request.urlopen(request))
print("Cycle records:", len(cycles["records"]))
print("Record keys:", list(cycles["records"][0].keys()))
print("Score keys:", list(cycles["records"][0]["score"].keys()))


import sqlite3

db = sqlite3.connect("personal.db")
cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS cycles (cycle_id INTEGER UNIQUE, start TEXT, end TEXT, strain REAL, kilojoule REAL, avg_hr REAL, max_hr REAL)")

for record in cycles["records"]:
    if record["score_state"] == "SCORED":
        score = record["score"]
        cursor.execute("INSERT OR IGNORE INTO cycles VALUES (?,?,?,?,?,?,?)",
                       (record["id"], record["start"], record.get("end"), 
                        score["strain"], score["kilojoule"], 
                        score["average_heart_rate"], score["max_heart_rate"]))

db.commit()


