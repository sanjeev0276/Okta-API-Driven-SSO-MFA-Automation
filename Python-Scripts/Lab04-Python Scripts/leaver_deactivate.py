import requests
from get_okta_token import token
base="https://integrator-5888282.okta.com"
h={"Authorization":f"Bearer {token}","Accept":"application/json"}
uid="00u1ao5grnrnKGjru698"

print("=== POST /api/v1/users/{id}/lifecycle/deactivate ===")
r=requests.post(f"{base}/api/v1/users/{uid}/lifecycle/deactivate",headers=h)
print("Status:",r.status_code)
print("User: temp.contractor@FictionalCorp.local")

print("\n=== DELETE /api/v1/users/{id}/sessions ===")
r=requests.delete(f"{base}/api/v1/users/{uid}/sessions",headers=h)
print("Status:",r.status_code)
print("Sessions revoked" if r.status_code==204 else r.text[:300])
