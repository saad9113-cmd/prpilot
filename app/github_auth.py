import time
import jwt
import httpx

from app import config


def _app_jwt():

    now = int(time.time())

    payload = {
        "iat": now - 60,
        "exp": now + 540,
        "iss": config.GITHUB_APP_ID
    }

    return jwt.encode(
        payload,
        config.GITHUB_PRIVATE_KEY,
        algorithm="RS256"
    )


async def get_installation_token(installation_id):

    url = (
        f"https://api.github.com/app/installations/"
        f"{installation_id}/access_tokens"
    )

    headers = {
        "Authorization": f"Bearer {_app_jwt()}",
        "Accept": "application/vnd.github+json"
    }

    async with httpx.AsyncClient() as client:

        response = await client.post(
            url,
            headers=headers
        )

        response.raise_for_status()

        return response.json()["token"]