@'
import requests
from get_okta_token import token

base = "https://integrator-5888282.okta.com"
h = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
uid = "00u1bem47ayB8Cy9w698"  # mfa.test

print("=== GET /api/v1/users/{id}/appLinks ===")
r = requests.get(f"{base}/api/v1/users/{uid}/appLinks", headers=h)
print("Status:", r.status_code)

for link in r.json():
    print(link.get("label"), "|", link.get("appName"), "|", link.get("linkUrl"))
'@ | Set-Content .\get_embed_link.py

python .\get_embed_link.py