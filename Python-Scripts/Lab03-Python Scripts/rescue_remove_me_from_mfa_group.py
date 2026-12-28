import requests
from urllib.parse import quote
from get_okta_token import token

base = "https://integrator-5888282.okta.com"
headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
login = "SanjeevShresthaIAM+okta@shresthaIAM.onmicrosoft.com"
group_id = "00g1bddo1edrKkQKN698"

u = requests.get(f"{base}/api/v1/users/{quote(login, safe='')}", headers=headers)
print("GET user status:", u.status_code)
user_id = u.json()["id"]
print("User ID:", user_id)

d = requests.delete(f"{base}/api/v1/groups/{group_id}/users/{user_id}", headers=headers)
print("DELETE from MFA group status:", d.status_code)
print("Done. 204 = removed, login restored")
