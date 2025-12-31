import secrets
import base64
import hashlib
import requests
from datetime import datetime, timedelta

from fastapi import APIRouter, HTTPException

from backend.app.config import X_CLIENT_ID, X_CLIENT_SECRET, REDIRECT_URI
from backend.app.database import SessionLocal
from backend.app.models import Token, OAuthState


# ----------------------------------------
# Create router FIRST
# ----------------------------------------
router = APIRouter()


# ----------------------------------------
# PKCE helpers
# ----------------------------------------
def generate_pkce():
    verifier = secrets.token_urlsafe(32)
    challenge = base64.urlsafe_b64encode(
        hashlib.sha256(verifier.encode()).digest()
    ).rstrip(b"=").decode("utf-8")
    return verifier, challenge


# ----------------------------------------
# Login (start OAuth)
# ----------------------------------------
def start_login():
    verifier, challenge = generate_pkce()
    state = secrets.token_urlsafe(16)

    db = SessionLocal()
    db.add(OAuthState(state=state, verifier=verifier))
    db.commit()

    auth_url = (
        "https://twitter.com/i/oauth2/authorize"
        "?response_type=code"
        f"&client_id={X_CLIENT_ID}"
        f"&redirect_uri={REDIRECT_URI}"
        "&scope=tweet.read%20tweet.write%20users.read%20offline.access"
        f"&state={state}"
        f"&code_challenge={challenge}"
        "&code_challenge_method=S256"
    )

    return auth_url


# ----------------------------------------
# OAuth callback
# ----------------------------------------
@router.get("/callback")
def callback(code: str, state: str):
    db = SessionLocal()

    record = db.query(OAuthState).filter_by(state=state).first()
    if not record:
        raise HTTPException(status_code=400, detail="Invalid OAuth state")

    token_response = requests.post(
        "https://api.twitter.com/2/oauth2/token",
        headers={"Content-Type": "application/x-www-form-urlencoded"},
        data={
            "client_id": X_CLIENT_ID,
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": REDIRECT_URI,
            "code_verifier": record.verifier,
        },
    )

    data = token_response.json()

    if "access_token" not in data:
        raise HTTPException(
            status_code=400,
            detail=f"OAuth failed: {data}"
        )

    token = Token(
        username="default",
        access_token=data["access_token"],
        refresh_token=data.get("refresh_token"),
        expires_at=datetime.utcnow() + timedelta(seconds=data["expires_in"]),
    )

    db.add(token)
    db.delete(record)
    db.commit()

    return {"status": "authenticated"}
