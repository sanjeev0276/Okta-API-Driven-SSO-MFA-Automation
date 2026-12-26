import json, base64
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization

key = rsa.generate_private_key(public_exponent=65537, key_size=4096)
open("okta-api-automation-private.pem", "wb").write(key.private_bytes(
    serialization.Encoding.PEM,
    serialization.PrivateFormat.PKCS8,
    serialization.NoEncryption()))

n = key.public_key().public_numbers().n
e = key.public_key().public_numbers().e
b64 = lambda x: base64.urlsafe_b64encode(x.to_bytes((x.bit_length()+7)//8, "big")).rstrip(b"=").decode()

print(json.dumps({"kty":"RSA","kid":"okta-api-automation-2026-12-26",
                  "use":"sig","alg":"RS256","n":b64(n),"e":b64(e)}, indent=2))