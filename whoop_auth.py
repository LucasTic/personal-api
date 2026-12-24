import os
import secrets
from dotenv import load_dotenv
import sqlite3

load_dotenv()
from urllib.parse import urlencode
state = secrets.token_urlsafe(16)


params = {
    "client_id": os.getenv("WHOOP_CLIENT_ID"),
    "redirect_uri": "http://localhost:8080/callback",
    "response_type": "code",
    "scope": "read:recovery read:cycles read:sleep read:workout offline",
    "state": state,

}

url = "https://api.prod.whoop.com/oauth/oauth2/auth?" + urlencode(params)
print(url)


from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

result = {}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        if query.get("state", [None])[0] != state:
            print("State mismatch, ignoring request.")
            self.send_response(400)
            self.end_headers()
            return
        result["code"] = query["code"][0]
        print("Got code:", "code" in query)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"You can close this tab.")

    def log_message(self, *args):
        pass    

HTTPServer(("localhost", 8080), Handler).handle_request()
print("Code saved:", "code" in result)



import json
import urllib.request
data = urlencode({
    "grant_type": "authorization_code",
    "code": result["code"],
    "client_id": os.getenv("WHOOP_CLIENT_ID"),
    "client_secret": os.getenv("WHOOP_CLIENT_SECRET"),
    "redirect_uri": "http://localhost:8080/callback"
}).encode()

request = urllib.request.Request("https://api.prod.whoop.com/oauth/oauth2/token", data=data, headers={"User-Agent": "personal-api/1.0"})
response = urllib.request.urlopen(request)
tokens = json.load(response)
print("Token keys:", list(tokens.keys()))
with open("tokens.json", "w") as f:
    json.dump(tokens, f)

access_token = tokens["access_token"]

request = urllib.request.Request(
    "https://api.prod.whoop.com/developer/v2/recovery?limit=5",
    headers={"Authorization": "Bearer " + access_token, "User-Agent": "personal-api/1.0"},
)
recovery = json.load(urllib.request.urlopen(request))
print("Recovery records:", len(recovery["records"]))

db = sqlite3.connect("personal.db")
cursor = db.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS recovery (cycle_id INTEGER UNIQUE, created_at TEXT, recovery_score REAL, resting_heart_rate REAL, hrv REAL)")


for record in recovery["records"]:
    if record["score_state"] == "SCORED":
        score = record["score"]
        cursor.execute("INSERT OR IGNORE INTO recovery VALUES (?,?,?,?,?)", 
                       (record["cycle_id"], record["created_at"], score["recovery_score"], 
                        score["resting_heart_rate"], score["hrv_rmssd_milli"]))

db.commit()