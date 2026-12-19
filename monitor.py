"""Local security dashboard for synthetic sign-in events."""
from collections import defaultdict, deque
from html import escape
from pathlib import Path
import csv
import sys


def alerts(events):
    recent = defaultdict(deque)
    for second, user, result in sorted(events):
        queue = recent[user]
        while queue and second - queue[0] > 300:
            queue.popleft()
        if result == "fail":
            queue.append(second)
        elif result == "ok":
            if len(queue) >= 3:
                yield user, len(queue), second
            queue.clear()


if __name__ == "__main__":
    with open(sys.argv[1], newline="") as source:
        events = [(int(t), u, r) for t, u, r in csv.reader(source)]
    rows = "".join(f"<tr><td>{escape(u)}</td><td>{n}</td><td>{t}</td></tr>"
                   for u, n, t in alerts(events))
    Path("report.html").write_text("""<!doctype html><meta charset="utf-8">
    <title>Login review</title><style>body{font:18px system-ui;margin:8%;color:#143350}
    td,th{padding:16px;border-bottom:1px solid #ccc;text-align:left}</style>
    <h1>Sign-ins for review</h1><p>Successful login after 3+ failures in five minutes</p>
    <table><tr><th>Account</th><th>Failures</th><th>Elapsed seconds</th></tr>"""
    + (rows or '<tr><td colspan="3">No matches</td></tr>') + "</table>", encoding="utf8")
