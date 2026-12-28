import requests
from get_okta_token import token
base="https://integrator-5888282.okta.com"
h={"Authorization":f"Bearer {token}","Accept":"application/json"}

print("=== GET /api/v1/users?limit=200 ===")
r=requests.get(f"{base}/api/v1/users",headers=h,params={"limit":200})
print("Status:",r.status_code)
u=[x for x in r.json() if "temp.contractor" in x["profile"]["login"]][0]
uid=u["id"]
print("User:",u["profile"]["login"])
print("ID:",uid)
print("Status:",u["status"])

print("\n=== GET /api/v1/users/{id}/appLinks ===")
r=requests.get(f"{base}/api/v1/users/{uid}/appLinks",headers=h)
print("Status:",r.status_code)
for a in r.json():
    print("-",a.get("label"))
