import requests
from backend.app.tokens.service import get_valid_access_token


def post_tweet(text: str):
    token = get_valid_access_token()

    if not token:
        raise Exception("No valid access token found")

    url = "https://api.twitter.com/2/tweets"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    payload = {
        "text": text
    }

    response = requests.post(url, headers=headers, json=payload)

    if response.status_code not in (200, 201):
        raise Exception(f"Twitter API error: {response.text}")

    return response.json()
