from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import jwt
import os

print("=" * 50)
print("RUNNING THIS FILE:")
print(__file__)
print("=" * 50)

app = FastAPI()

app = FastAPI()

ISSUER = "https://idp.exam.local"

AUDIENCE = "tds-5k31m3mi.apps.exam.local"

PUBLIC_KEY = """
-----BEGIN PUBLIC KEY-----
YOUR_PUBLIC_KEY_HERE
-----END PUBLIC KEY-----
"""


class TokenRequest(BaseModel):
    token: str


@app.post("/verify")
def verify(request: TokenRequest):

    try:

        payload = jwt.decode(
            request.token,
            PUBLIC_KEY,
            algorithms=["RS256"],
            issuer=ISSUER,
            audience=AUDIENCE
        )

        return {
            "valid": True,
            "email": payload.get("email"),
            "sub": payload.get("sub"),
            "aud": payload.get("aud")
        }

    except Exception:

        raise HTTPException(
            status_code=401,
            detail={"valid": False}
        )