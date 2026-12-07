import json
import time

from openai import OpenAI, OpenAIError

from app import config

from app.diff_parser import added_lines


client = OpenAI(
    api_key=config.LLM_API_KEY,
    base_url=config.LLM_BASE_URL
)


SYSTEM = """
You are a careful senior code reviewer.

Review ONLY the lines given.

Report:
- Real bugs
- Security problems
- Missing error handling
- Missing validation

Do not comment on style or personal preference.

Return ONLY valid JSON.

Use this format:

{
    "issues": [
        {
            "line": 12,
            "severity": "high",
            "title": "SQL Injection",
            "explanation": "User input is directly inserted into SQL.",
            "fix": "Use parameterized SQL queries.",
            "confidence": 0.95
        }
    ]
}

Use only line numbers shown in the input.

If there are no real problems, return:

{"issues": []}
"""


def _call_llm(messages: list[dict]):

    """
    Call Gemini and retry if errors occur.
    """

    for attempt in range(3):

        try:

            return client.chat.completions.create(

                model=config.LLM_MODEL,

                messages=messages,

                temperature=0.1

            )

        except OpenAIError:

            time.sleep(2 ** (attempt + 1))

    return None


def _parse_json(text: str) -> dict:

    text = text.strip()

    text = (
        text
        .removeprefix("```json")
        .removeprefix("```")
        .removesuffix("```")
        .strip()
    )

    return json.loads(text)


def review_file(path: str, patch: str) -> list[dict]:

    lines = added_lines(patch)

    if not lines:

        return []

    numbered = "\n".join(
        f"L{n}: {code}"
        for n, code in lines.items()
    )

    response = _call_llm(
        [
            {
                "role": "system",
                "content": SYSTEM
            },

            {
                "role": "user",
                "content": f"File: {path}\n{numbered}"
            }
        ]
    )

    if response is None:

        return []

    try:

        issues = _parse_json(
            response.choices[0].message.content or ""
        ).get("issues", [])

    except (json.JSONDecodeError, AttributeError):

        return []

    clean = []

    for issue in issues:

        try:

            line = int(issue.get("line"))

        except (TypeError, ValueError):

            continue

        if line in lines:

            clean.append({
                **issue,
                "line": line,
                "path": path
            })

    return clean