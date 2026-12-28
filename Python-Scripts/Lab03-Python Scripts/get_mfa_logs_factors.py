import requests
from get_okta_token import token
base="https://integrator-5888282.okta.com"
h={"Authorization":f"Bearer {token}","Accept":"application/json"}
uid="00u1bem47ayB8Cy9w698"

print("=== GET /api/v1/users/{id}/factors ===")
r=requests.get(f"{base}/api/v1/users/{uid}/factors",headers=h)
print("Status:",r.status_code)
for f in r.json():
    print(f.get("factorType"), f.get("provider"), f.get("status"))

print("\n=== GET /api/v1/logs?limit=20 ===")
r=requests.get(f"{base}/api/v1/logs",headers=h,params={"limit":20,"sortOrder":"DESCENDING"})
print("Status:",r.status_code)
for e in r.json():
    actor=(e.get("actor") or {}).get("alternateId","")
    if "mfa.test" in actor or "MFA" in e.get("eventType","") or "auth" in e.get("eventType",""):
        print(e.get("published"), e.get("eventType"), actor, (e.get("outcome") or {}).get("result"))
