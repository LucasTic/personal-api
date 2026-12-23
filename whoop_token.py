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


if __name__ == "__main__":
    token = get_access_token()
    print("Got token:", len(token) > 0)
                