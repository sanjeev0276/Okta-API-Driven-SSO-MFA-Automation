import requests
from get_okta_token import token
base="https://integrator-5888282.okta.com"
h={"Authorization":f"Bearer {token}","Accept":"application/json"}

print("=== GET /api/v1/logs?limit=50 ===")
r=requests.get(f"{base}/api/v1/logs",headers=h,params={"limit":50,"sortOrder":"DESCENDING"})
print("Status:",r.status_code)
for e in r.json():
    actor=(e.get("actor") or {}).get("alternateId") or ""
    targets=[t.get("alternateId") or "" for t in e.get("target") or []]
    if "temp.contractor" in actor or any("temp.contractor" in t for t in targets):
        print(e.get("published"),e.get("eventType"),(e.get("outcome") or {}).get("result"))
