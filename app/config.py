import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_APP_ID = os.environ["GITHUB_APP_ID"]

GITHUB_WEBHOOK_SECRET = os.environ["GITHUB_WEBHOOK_SECRET"]

_key = os.environ.get("GITHUB_PRIVATE_KEY")
if _key:
    # on Render: the key comes from an environment variable, with \n for line breaks
    GITHUB_PRIVATE_KEY = _key.replace("\\n", "\n")
else:
    # on your laptop: the key comes from the .pem file
    with open(os.environ["GITHUB_PRIVATE_KEY_PATH"]) as f:
        GITHUB_PRIVATE_KEY = f.read()

LLM_API_KEY = os.environ["LLM_API_KEY"]

LLM_BASE_URL = os.environ["LLM_BASE_URL"]

LLM_MODEL = os.getenv("LLM_MODEL", "gemini-2.5-flash")

CONFIDENCE_THRESHOLD = float(
    os.getenv("CONFIDENCE_THRESHOLD", "0.7")
)

MAX_COMMENTS = int(os.getenv("MAX_COMMENTS", "8"))

MAX_FILES = int(os.getenv("MAX_FILES", "10"))