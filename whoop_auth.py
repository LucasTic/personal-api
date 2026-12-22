import os
from dotenv import load_dotenv

load_dotenv()
from urllib.parse import urlencode

params = {
    "client_id": os.getenv("WHOOP_CLIENT_ID"),
    "redirect_uri": "http://localhost:8080/callback",
    "response_type": "code",
    "scope": "read:recovery read:cycles read:sleep read:workout",
    "state": "abc12345",

}

url = "https://api.prod.whoop.com/oauth/oauth2/auth?" + urlencode(params)
print(url)


from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        print("Got code:", "code" in query)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"You can close this tab.")

HTTPServer(("localhost", 8080), Handler).handle_request()