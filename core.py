"""Pure, offline audit logic. No external service calls."""
from datetime import datetime, timezone
import math

def integer(v, low=0, high=10**12):
    if type(v) is not int or not low<=v<=high: raise ValueError("invalid integer")
    return v

def number(v, low, high):
    if type(v) not in (int,float) or not low<=v<=high or not math.isfinite(v): raise ValueError("invalid number")
    return v

def sequence(v, limit=10000):
    if not isinstance(v,list) or len(v)>limit: raise ValueError("invalid list")
    return v

def label(v):
    if not isinstance(v,str) or not v.strip() or len(v)>256: raise ValueError("invalid identifier")
    return v

def digest(v):
    if not isinstance(v,str) or len(v)!=64 or any(c not in "0123456789abcdef" for c in v): raise ValueError("invalid SHA256")
    return v

def instant(v):
    if not isinstance(v,str): raise ValueError("invalid timestamp")
    t=datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t.astimezone(timezone.utc)

def audit(d):
    def index(rows):
        result={}
        for r in sequence(rows):
            k=label(r["id"]); digest(r["sha256"])
            if k in result: raise ValueError("duplicate scene id")
            result[k]=r["sha256"]
        if not result: raise ValueError("empty revision")
        return result
    a=index(d["before"]); b=index(d["after"])
    expected=set(label(x) for x in sequence(d["expected_changes"]))
    if not expected or not expected<=a.keys(): raise ValueError("unknown expected change")
    changed={k for k in a.keys()&b.keys() if a[k]!=b[k]}
    added=set(b)-set(a); removed=set(a)-set(b)
    reordered=list(a)!=list(b) and not added and not removed
    unexpected=changed-expected
    missing=expected-changed
    return {"allowed":not (unexpected or missing or added or removed or reordered),"unexpected_changes":sorted(unexpected),"missing_changes":sorted(missing),"added":sorted(added),"removed":sorted(removed),"reordered":reordered}
