"""Reconcile two stock counts without silently discarding conflicting rows."""
import csv
import sys


def reconcile(rows):
    counts, conflicts, invalid = {}, set(), []
    for number, row in enumerate(rows, 2):
        sku = (row.get("sku") or "").strip().upper()
        value = (row.get("count") or "").strip()
        if not sku or not value.isdecimal() or len(value) > 9:
            invalid.append(number)
            continue
        if counts.setdefault(sku, int(value)) != int(value):
            conflicts.add(sku)
    return {k: v for k, v in counts.items() if k not in conflicts}, sorted(conflicts), invalid


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as source:
        stock, disputed, rejected = reconcile(csv.DictReader(source))
    print("Ready:", stock, "Recount:", disputed, "Invalid records:", rejected)
