import glob
import json
import sys
import time

from app import config, filters, reviewer


def run(model: str):

    config.LLM_MODEL = model

    tp = 0

    fp = 0

    fn = 0

    for path in sorted(
        glob.glob("benchmark/cases/*.json")
    ):

        with open(path, "r", encoding="utf-8") as file:

            case = json.load(file)

        issues = filters.filter_issues(

            reviewer.review_file(

                case["file"],

                case["patch"]

            )

        )

        found = {
            issue["line"]
            for issue in issues
        }

        bugs = set(
            case["bug_lines"]
        )

        tp += len(found & bugs)

        fp += len(found - bugs)

        fn += len(bugs - found)

        time.sleep(4)

    detection = (
        tp / (tp + fn)
        if (tp + fn)
        else 0
    )

    false_alarm = (
        fp / (tp + fp)
        if (tp + fp)
        else 0
    )

    print(

        f"{model}: "

        f"detection {detection:.0%}, "

        f"false-alarm share {false_alarm:.0%} "

        f"(tp={tp}, fp={fp}, fn={fn})"

    )


if __name__ == "__main__":

    for model in sys.argv[1:]:

        run(model)