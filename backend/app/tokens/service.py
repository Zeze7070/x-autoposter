from datetime import datetime, timedelta
import requests

from backend.app.database import SessionLocal
from backend.app.models import Token
from backend.app.config import X_CLIENT_ID, X_CLIENT_SECRET


def get_valid_access_token():
    db = SessionLocal()

    # Always use the most recent token
    token = db.query(Token).order_by(Token.id.desc()).first()

    if not token:
        raise Exception("No access token found. Please run login first.")

    # If token is still valid
    if token.expires_at and token.expires_at > datetime.utcnow():
        return token.access_token

    # Refresh token
    response = requests.post(
        "https://api.twitter.com/2/oauth2/token",
        data={
            "grant_type": "refresh_token",
            "refresh_token": token.refresh_token,
            "client_id": X_CLIENT_ID,
            "client_secret": X_CLIENT_SECRET,
        },
        headers={"Content-Type": "application/x-www-form-urlencoded"},
    )

    if response.status_code != 200:
        raise Exception(f"Token refresh failed: {response.text}")

    data = response.json()

    token.access_token = data["access_token"]
    token.refresh_token = data.get("refresh_token", token.refresh_token)
    token.expires_at = datetime.utcnow() + timedelta(seconds=data["expires_in"])

    db.commit()
    return token.access_token
