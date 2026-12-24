import os
import json
import urllib.request
from urllib.parse import urlencode
from dotenv import load_dotenv

load_dotenv()

def get_access_token():
    with open("tokens.json") as f:
        saved = json.load(f)
        data = urlencode({
            "grant_type": "refresh_token",
            "refresh_token": saved["refresh_token"],
            "client_id": os.getenv("WHOOP_CLIENT_ID"),
            "client_secret": os.getenv("WHOOP_CLIENT_SECRET"),
            "scope": "offline",
        }).encode()
        request = urllib.request.Request("https://api.prod.whoop.com/oauth/oauth2/token", data=data, headers={"User-Agent": "personal-api/1.0"})
        tokens = json.load(urllib.request.urlopen(request))
        with open("tokens.json", "w") as f:
            json.dump(tokens, f)
        return tokens["access_token"]

def fetch_all(path):
    token = get_access_token()
    records = []
    next_token = None
    while True:
        params = {"limit": 25}
        if next_token:
            params["nextToken"] = next_token
        url = "https://api.prod.whoop.com/developer/v2/" + path + "?" + urlencode(params)
        request = urllib.request.Request(url, headers={"Authorization": "Bearer " + token, "User-Agent": "personal-api/1.0"})
        page = json.load(urllib.request.urlopen(request))
        records += page["records"]
        next_token = page.get("next_token")
        if not next_token:
            break
    return records
if __name__ == "__main__":
    token = get_access_token()
    print("Got token:", len(token) > 0)
                