import glob, json, sys, time
from openai.resources.chat.completions import Completions
from app import config, filters, reviewer

ok = 0
original = Completions.create
def counted(*args, **kwargs):
    global ok
    result = original(*args, **kwargs)
    ok += 1
    return result
Completions.create = counted

def run(model):
    config.LLM_MODEL = model
    scores = {0.5: [0, 0, 0], 0.7: [0, 0, 0], 0.9: [0, 0, 0]}
    done = failed = 0
    for path in sorted(glob.glob("benchmark/cases/*.json")):
        case = json.load(open(path))
        before = ok
        issues = reviewer.review_file(case["file"], case["patch"])
        time.sleep(5)
        if ok == before:
            failed += 1
            print("API FAILED:", path)
            continue
        done += 1
        bugs = set(case["bug_lines"])
        for t, s in scores.items():
            config.CONFIDENCE_THRESHOLD = t
            found = {i["line"] for i in filters.filter_issues(issues)}
            s[0] += len(found & bugs); s[1] += len(found - bugs); s[2] += len(bugs - found)
            if t == 0.7 and found != bugs:
                print("check", path, "expected", sorted(bugs), "got", sorted(found))
    for t, (tp, fp, fn) in scores.items():
        det = tp / (tp + fn) if tp + fn else 0
        false = fp / (tp + fp) if tp + fp else 0
        print(f"{model} @ {t}: detection {det:.0%}, false-alarm share {false:.0%} (tp={tp} fp={fp} fn={fn})")
    print(f"cases scored: {done}, API failures: {failed}")

for m in sys.argv[1:]:
    run(m)
