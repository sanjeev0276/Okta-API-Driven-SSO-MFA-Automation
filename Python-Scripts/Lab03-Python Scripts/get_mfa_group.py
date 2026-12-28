import time, uuid, jwt, requests

client_id = "0oa1bdblezr02asYC698"
kid = "okta-api-automation-2026-12-26"
token_url = "https://integrator-5888282.okta.com/oauth2/v1/token"

private_key = open("okta-api-automation-private.pem").read()
now = int(time.time())

assertion = jwt.encode(
    {"iss": client_id, "sub": client_id, "aud": token_url,
     "iat": now, "exp": now + 300, "jti": str(uuid.uuid4())},
    private_key, algorithm="RS256", headers={"kid": kid}
)

r = requests.post(token_url, data={
    "grant_type": "client_credentials",
    "scope": "okta.users.manage okta.groups.manage okta.apps.manage okta.logs.read okta.authenticators.read okta.policies.read",
    "client_assertion_type": "urn:ietf:params:oauth:client-assertion-type:jwt-bearer",
    "client_assertion": assertion
})
print("Token:", r.status_code)
if r.status_code != 200:
    print(r.text)
    raise SystemExit

token = r.json()["access_token"]

headers = {"Authorization": f"Bearer {token}"}
base = "https://integrator-5888282.okta.com"

g = requests.get(base + "/api/v1/groups?q=SG-Okta-MFA-Required", headers=headers)

print()
print("GET /api/v1/groups?q=SG-Okta-MFA-Required")
print("Status:", g.status_code)
print()

for group in g.json():
    print(group["profile"]["name"], "|", group["type"], "|", group["id"])
