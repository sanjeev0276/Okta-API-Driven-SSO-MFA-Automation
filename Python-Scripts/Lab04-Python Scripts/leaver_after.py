import requests
from get_okta_token import token
base="https://integrator-5888282.okta.com"
h={"Authorization":f"Bearer {token}","Accept":"application/json"}
uid="00u1ao5grnrnKGjru698"

print("=== GET /api/v1/users/{id} ===")
r=requests.get(f"{base}/api/v1/users/{uid}",headers=h)
print("Status:",r.status_code)
print("User:",r.json()["profile"]["login"])
print("Status:",r.json()["status"])

print("\n=== GET /api/v1/users/{id}/groups ===")
r=requests.get(f"{base}/api/v1/users/{uid}/groups",headers=h)
print("Status:",r.status_code)
for g in r.json():
    print("-",g["profile"]["name"],g["type"])

print("\n=== GET /api/v1/users/{id}/appLinks ===")
r=requests.get(f"{base}/api/v1/users/{uid}/appLinks",headers=h)
print("Status:",r.status_code)
for a in r.json():
    print("-",a.get("label"))
if not r.json():
    print("- No appLinks remaining")
