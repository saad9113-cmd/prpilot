import re


HUNK = re.compile(
    r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,\d+)? @@"
)


def added_lines(patch: str) -> dict[int, str]:

    """
    Return {new_file_line_number: code}
    for every added line in a patch.
    """

    result = {}

    new_line = None

    for raw in patch.splitlines():

        match = HUNK.match(raw)

        if match:

            new_line = int(match.group(1))

            continue

        if new_line is None:
            continue

        if raw.startswith("+"):

            result[new_line] = raw[1:]

            new_line += 1

        elif raw.startswith("-") or raw.startswith("\\"):

            continue

        else:

            new_line += 1

    return result