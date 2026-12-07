from app import config


SEVERITY_ORDER = {
    "high": 0,
    "medium": 1,
    "low": 2
}


LABELS = {
    "high": "[HIGH]",
    "medium": "[MEDIUM]",
    "low": "[LOW]"
}


def filter_issues(issues: list[dict]) -> list[dict]:

    # Remove low-confidence comments

    kept = []

    for issue in issues:

        try:

            if float(issue.get("confidence", 0)) >= config.CONFIDENCE_THRESHOLD:

                kept.append(issue)

        except (TypeError, ValueError):

            continue

    # Remove duplicate comments

    seen = set()

    unique = []

    for issue in kept:

        key = (
            issue["path"],
            issue["line"]
        )

        if key not in seen:

            seen.add(key)

            unique.append(issue)

    # Sort by severity

    unique.sort(
        key=lambda i: SEVERITY_ORDER.get(
            i.get("severity", "low"),
            2
        )
    )

    return unique[:config.MAX_COMMENTS]


def format_comment(issue: dict) -> str:

    label = LABELS.get(
        issue.get("severity", "low"),
        "[LOW]"
    )

    confidence = float(
        issue.get("confidence", 0)
    )

    return (

        f"**{label} {issue.get('title', 'Issue')}** "
        f"(confidence {confidence:.0%})\n\n"

        f"{issue.get('explanation', '')}\n\n"

        f"**Suggested fix:**\n"
        f"{issue.get('fix', '')}"

    )