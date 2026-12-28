@'
import requests
from get_okta_token import token

base = "https://integrator-5888282.okta.com"
h = {"Authorization": f"Bearer {token}", "Accept": "application/json"}

print("=== GET /api/v1/apps?q=OIDC-SSO-App ===")
r = requests.get(f"{base}/api/v1/apps", headers=h, params={"q": "OIDC-SSO-App"})
print("Status:", r.status_code)

for app in r.json():
    if app.get("label") == "OIDC-SSO-App":
        cid = app["credentials"]["oauthClient"]["client_id"]
        print("App:", app.get("label"))
        print("Client ID:", cid)
        print("\nOIDC Login URL:")
        print(f"{base}/oauth2/v1/authorize?client_id={cid}&response_type=code&scope=openid%20profile%20email&redirect_uri=https://oidcdebugger.com/debug&state=lab03&nonce=lab03")
'@ | Set-Content .\get_oidc_login_url.py

python .\get_oidc_login_url.py