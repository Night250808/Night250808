"""Score saved model replies against an answer key with required and forbidden phrases."""
import json
import sys


def check(case):
    answer = " ".join(case["reply"].casefold().split())
    missing = [s for s in case["required"] if s.casefold() not in answer]
    blocked = [s for s in case["forbidden"] if s.casefold() in answer]
    return missing, blocked


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf8") as source:
        cases = json.load(source)
    passed = 0
    for case in cases:
        missing, blocked = check(case)
        passed += not (missing or blocked)
        print(case["id"], "missing:", missing, "forbidden:", blocked)
    print(f"{passed}/{len(cases)} passed")
