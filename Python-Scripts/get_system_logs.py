import time, uuid, requests, jwt

# Copy these 3 values from get_okta_token.py
OKTA_DOMAIN = "your-tenant.okta.com"
CLIENT_ID = "paste-client-id"
PRIVATE_KEY_FILE = "okta-api-automation-private.pem"
SCOPES = "okta.apps.read okta.logs.read"

def get_token():
    # Build signed JWT, exchange for access token
    key = open(PRIVATE_KEY_FILE).read()
    now = int(time.time())
    assertion = jwt.encode(
        {"iss": CLIENT_ID, "sub": CLIENT_ID, "aud": f"https://{OKTA_DOMAIN}/oauth2/v1/token",
         "iat": now, "exp": now + 300, "jti": str(uuid.uuid4())},
        key, algorithm="RS256")
    r = requests.post(f"https://{OKTA_DOMAIN}/oauth2/v1/token", data={
        "grant_type": "client_credentials", "scope": SCOPES,
        "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
        "client_assertion": assertion})
    print("Token:", r.status_code)
    return r.json()["access_token"]

HEADERS = {"Authorization": f"Bearer {get_token()}", "Accept": "application/json"}
BASE = f"https://{OKTA_DOMAIN}/api/v1"

# Get recent logs, print OAuth failures only
r = requests.get(f"{BASE}/logs", headers=HEADERS, params={"limit": 50})
print("GET /api/v1/logs", r.status_code)
for e in r.json():
    o = e.get("outcome", {})
    if "oauth2" in e.get("eventType", "") and o.get("result") == "FAILURE":
        print(e["published"], "|", e["eventType"], "|", o.get("reason"))
