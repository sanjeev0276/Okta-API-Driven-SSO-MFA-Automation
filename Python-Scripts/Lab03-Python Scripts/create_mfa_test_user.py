import requests, getpass
from get_okta_token import token

base = "https://integrator-5888282.okta.com"
h = {"Authorization": f"Bearer {token}", "Accept": "application/json", "Content-Type": "application/json"}
pwd = getpass.getpass("Type MFA test password, hidden: ")

body = {
  "profile": {"firstName": "MFA", "lastName": "Test",
    "email": "mfa.test@shresthaIAM.onmicrosoft.com",
    "login": "mfa.test@shresthaIAM.onmicrosoft.com"},
  "credentials": {"password": {"value": pwd}}
}
r = requests.post(f"{base}/api/v1/users?activate=true", headers=h, json=body)
print("Create user:", r.status_code); print(r.text)
uid = r.json()["id"]; print("User ID:", uid)

g = requests.put(f"{base}/api/v1/groups/00g1bddo1edrKkQKN698/users/{uid}", headers=h)
print("Add to MFA group:", g.status_code)

for name in ["OIDC-SSO-App", "Okta Dashboard"]:
    apps = requests.get(f"{base}/api/v1/apps", headers=h, params={"q": name}).json()
    for app in apps:
        if app.get("label") == name:
            a = requests.put(f"{base}/api/v1/apps/{app['id']}/users/{uid}", headers=h, json={})
            print(name, "assign:", a.status_code)
print("Done")
