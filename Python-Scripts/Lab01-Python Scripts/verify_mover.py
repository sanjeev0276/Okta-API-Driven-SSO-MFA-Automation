import requests
from get_okta_token import token

base = "https://integrator-5888282.okta.com"
headers = {"Authorization": f"Bearer {token}"}

g = requests.get(base + "/api/v1/groups?q=SG-Okta-MFA-Required", headers=headers)
print()
print("Okta API: GET /api/v1/groups?q=SG-Okta-MFA-Required")
print("Status:", g.status_code, "Success" if g.status_code == 200 else "Fail")
group = g.json()[0]
print(group["profile"]["name"])

m = requests.get(base + f"/api/v1/groups/{group['id']}/users", headers=headers)
print()
print("Okta API: GET /api/v1/groups/{groupId}/users")
print("Status:", m.status_code, "Success" if m.status_code == 200 else "Fail")
for user in m.json():
    print(user["profile"]["login"], user["status"])
