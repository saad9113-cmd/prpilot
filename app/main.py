import asyncio
import hashlib
import hmac
import time

from fastapi import (
    BackgroundTasks,
    FastAPI,
    HTTPException,
    Request
)

from fastapi.responses import FileResponse

from app import (
    config,
    db,
    filters,
    github_api,
    github_auth,
    reviewer
)


app = FastAPI(
    title="PRPilot",
    description="AI-powered GitHub Code Review Bot",
    version="1.0.0"
)


db.init()


SKIP_SUFFIXES = (
    ".md",
    ".lock",
    "package-lock.json",
    ".png",
    ".jpg",
    ".svg"
)


def verify_signature(
    body: bytes,
    signature: str | None
) -> bool:

    if not signature:

        return False

    expected = "sha256=" + hmac.new(

        config.GITHUB_WEBHOOK_SECRET.encode(),

        body,

        hashlib.sha256

    ).hexdigest()

    return hmac.compare_digest(
        expected,
        signature
    )


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "application": "PRPilot"
    }


@app.post("/webhook")
async def webhook(
    request: Request,
    background: BackgroundTasks
):

    body = await request.body()

    if not verify_signature(
        body,
        request.headers.get("X-Hub-Signature-256")
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid signature"
        )

    if request.headers.get("X-GitHub-Event") != "pull_request":

        return {
            "ignored": True
        }

    payload = await request.json()

    if payload["action"] not in (
        "opened",
        "synchronize",
        "reopened"
    ):

        return {
            "ignored": True
        }

    background.add_task(

        run_review,

        payload["installation"]["id"],

        payload["repository"]["full_name"],

        payload["pull_request"]["number"],

        payload["pull_request"]["head"]["sha"]

    )

    return {
        "queued": True
    }


async def run_review(
    installation_id: int,
    repo: str,
    pr: int,
    sha: str
):

    start = time.time()

    # Authenticate GitHub App

    token = await github_auth.get_installation_token(
        installation_id
    )

    # Fetch pull request files

    files = await github_api.get_pr_files(
        token,
        repo,
        pr
    )

    # Select reviewable files

    reviewable = [

        file

        for file in files

        if file.get("patch")
        and not file["filename"].endswith(SKIP_SUFFIXES)

    ][:config.MAX_FILES]

    all_issues = []

    # Review every changed file

    for file in reviewable:

        issues = await asyncio.to_thread(

            reviewer.review_file,

            file["filename"],

            file["patch"]

        )

        all_issues += issues

    # Filter issues

    final = filters.filter_issues(
        all_issues
    )

    # Format comments

    comments = [

        {
            "path": issue["path"],

            "line": issue["line"],

            "body": filters.format_comment(issue)

        }

        for issue in final

    ]

    high = sum(

        1

        for issue in final

        if issue.get("severity") == "high"

    )

    if final:

        summary = (

            f"**PRPilot review:** "
            f"{len(reviewable)} file(s) checked, "

            f"{len(final)} issue(s) found "

            f"({high} high severity)."

        )

    else:

        summary = (
            "**PRPilot review:** no significant issues found."
        )

    # Post review to GitHub

    await github_api.post_review(

        token,

        repo,

        pr,

        sha,

        summary,

        comments

    )

    # Save statistics

    db.save_review(

        repo,

        pr,

        len(comments),

        time.time() - start,

        config.LLM_MODEL

    )


@app.get("/api/stats")
def api_stats():

    return db.stats()


@app.get("/")
def dashboard():

    return FileResponse(
        "app/static/dashboard.html"
    )