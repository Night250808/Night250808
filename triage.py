"""Route fictional shop support requests using nearest-neighbour matching."""
import re
from collections import Counter
from math import hypot

EXAMPLES = {
    "Accounts": ["can't sign in to till", "locked account password reset"],
    "Network": ["shop wifi keeps dropping", "lost internet connection"],
    "Hardware": ["receipt printer jam", "barcode scanner broken"],
}


def words(message):
    return Counter(re.findall(r"[a-z]+", message.lower()))


def similarity(left, right):
    length = hypot(*left.values()) * hypot(*right.values())
    return sum(left[w] * right[w] for w in left) / length if length else 0


def route(message):
    query = words(message)
    scores = {team: max(similarity(query, words(case)) for case in cases)
              for team, cases in EXAMPLES.items()}
    first, second = sorted(scores, key=scores.get, reverse=True)[:2]
    # Escalate unfamiliar and ambiguous requests to a person.
    if scores[first] < 0.35 or scores[first] - scores[second] < 0.12:
        return "Manual review"
    return first


if __name__ == "__main__":
    print(route(input("Describe the issue: ")))
