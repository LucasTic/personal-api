import json
import urllib.request
from whoop_token import get_access_token

token = get_access_token()

request = urllib.request.Request(
    "https://api.prod.whoop.com/developer/v2/activity/sleep?limit=5",
    headers={"Authorization": "Bearer " + token, "User-Agent": "personal-api/1.0"}
)
sleep = json.load(urllib.request.urlopen(request))
print("Sleep records:", len(sleep["records"]))
print("Record keys:", list(sleep["records"][0].keys()))
print("Score keys:", list(sleep["records"][0]["score"].keys()))


import sqlite3

db = sqlite3.connect("personal.db")
cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS sleep (sleep_id TEXT UNIQUE, start TEXT, end TEXT, nap INTEGER, performance REAL, efficiency REAL, respirartory_rate REAL)")

for record in sleep["records"]:
    if record["score_state"] == "SCORED":
        score = record["score"]
        cursor.execute("INSERT OR IGNORE INTO sleep VALUES (?,?,?,?,?,?,?)",
                       (record["id"], record["start"], record["end"], int(record["nap"]),
                        score["sleep_performance_percentage"], score["sleep_efficiency_percentage"], 
                        score["respiratory_rate"]))


db.commit()