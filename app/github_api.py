import httpx


API = "https://api.github.com"


def _headers(token: str) -> dict:

    return {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }


async def get_pr_files(token: str, repo: str, pr: int) -> list[dict]:

    files = []

    page = 1

    async with httpx.AsyncClient() as client:

        while True:

            response = await client.get(
                f"{API}/repos/{repo}/pulls/{pr}/files",
                headers=_headers(token),
                params={
                    "per_page": 100,
                    "page": page
                }
            )

            response.raise_for_status()

            batch = response.json()

            files += batch

            if len(batch) < 100:
                break

            page += 1

    return files


async def post_review(
    token,
    repo,
    pr,
    commit_sha,
    summary,
    comments
):

    body = {
        "commit_id": commit_sha,
        "body": summary,
        "event": "COMMENT",

        "comments": [
            {
                "path": c["path"],
                "line": c["line"],
                "side": "RIGHT",
                "body": c["body"]
            }

            for c in comments
        ]
    }

    async with httpx.AsyncClient() as client:

        response = await client.post(
            f"{API}/repos/{repo}/pulls/{pr}/reviews",
            headers=_headers(token),
            json=body
        )

        response.raise_for_status()

        return response.json()