"""Reconcile balance-sheet equations and cash-flow roll-forwards with configurable tolerances."""

import argparse
import json
import sys
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from collections import defaultdict, Counter
from bisect import bisect_right
import re

def number(value):
    if isinstance(value, bool) or value is None:
        raise ValueError("expected finite number")
    try:
        n = Decimal(str(value))
    except (InvalidOperation, TypeError):
        raise ValueError(f"invalid number: {value!r}") from None
    if not n.is_finite():
        raise ValueError("non-finite number")
    return n

def positive(value):
    x = number(value)
    if x <= 0:
        raise ValueError("expected positive number")
    return x

def stamp(value):
    try:
        t = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (ValueError, AttributeError):
        raise ValueError(f"invalid timestamp: {value!r}") from None
    if t.tzinfo is None or t.utcoffset() is None:
        raise ValueError("timestamps must include a UTC offset")
    return t.astimezone(timezone.utc)

def day(value):
    return date.fromisoformat(value)

def fmt(value):
    return format(value, "f")


def audit(data):
    tolerance=number(data.get("tolerance","0"))
    if tolerance<0: raise ValueError("negative tolerance")
    rows,issues=[],[]
    for i,r in enumerate(data["statements"]):
        kind=r["type"]
        if kind=="balance_sheet":
            reported=number(r["assets"])
            computed=number(r["liabilities"])+number(r["equity"])
        elif kind=="cash_flow":
            reported=number(r["closing"])
            computed=sum((number(r[k]) for k in ("opening","operating","investing","financing","other")),Decimal(0))
        else: raise ValueError("unknown statement type")
        diff=reported-computed
        rows.append({"row":i,"type":kind,"reported":fmt(reported),"computed":fmt(computed),"difference":fmt(diff)})
        if abs(diff)>tolerance:
            issues.append({"row":i,"type":"reconciliation_gap","difference":fmt(diff)})
    return {"rows":rows,"issues":issues}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", help="JSON input file or - for stdin")
    args = p.parse_args()
    try:
        if args.input == "-":
            data = json.load(sys.stdin)
        else:
            with open(args.input, encoding="utf-8") as source:
                data = json.load(source)
        result = audit(data)
        print(json.dumps(result, indent=2, sort_keys=True))
        return int(bool(result.get("issues")))
    except (ValueError, TypeError, KeyError, InvalidOperation, OSError, OverflowError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
