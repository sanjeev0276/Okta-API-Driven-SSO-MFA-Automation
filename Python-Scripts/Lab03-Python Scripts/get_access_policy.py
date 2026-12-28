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

print()
print("GET /api/v1/policies?type=ACCESS_POLICY")
p = requests.get(base + "/api/v1/policies?type=ACCESS_POLICY", headers=headers)
print("Status:", p.status_code)
print()

for policy in p.json():
    groups = ((policy.get("conditions") or {}).get("people") or {}).get("groups", {}).get("include", [])
    print(policy["name"], "|", policy["status"], "| id:", policy["id"])
    print("  Assigned Groups:", groups)
    r2 = requests.get(base + f"/api/v1/policies/{policy['id']}/rules", headers=headers)
    print("  GET /api/v1/policies/{id}/rules  Status:", r2.status_code)
    for rule in r2.json():
        print("  Rule:", rule["name"], "|", rule["status"])
    print()
