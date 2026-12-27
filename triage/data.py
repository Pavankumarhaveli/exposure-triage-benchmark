"""Scope each observation before exposing text to a model or a policy."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def minutes(t):
    h, m = map(int, t.split(":"))
    if not (0 <= h < 24 and 0 <= m < 60 and t == f"{h:02}:{m:02}"):
        raise ValueError(f"Expected same-day UTC time, received {t!r}")
    return h * 60 + m


def after(t, offset, deadline=None):
    end = minutes(t) + offset
    if deadline:
        end = min(end, minutes(deadline))
    if end >= 1440:
        raise ValueError("Day rollover outside exercise")
    return f"{end // 60:02}:{end % 60:02}"


def load_cases():
    cases = []
    for name in "ABC":
        item = json.loads((ROOT / "cases" / f"{name}.json").read_text())
        ids = [r["id"] for r in item["records"]]
        if item["id"] != name or len(ids) != len(set(ids)):
            raise ValueError("Inconsistent case or repeated evidence ID")
        for r in item["records"]:
            if minutes(r["observed"]) > minutes(r.get("available", r["observed"])):
                raise ValueError("Evidence was not yet observable")
        cases.append(item)
    return cases


def snapshot(case, now):
    minutes(now)
    seen = set()
    for a in case["assets"]:
        if not a.get("from", "00:00") <= now < a.get("until", "24:00"):
            continue
        target = set(a["subject"].split())
        if not target or target & seen:
            raise ValueError("Overlapping active subjects")
        seen.update(target)
        records = []
        for r in case["records"]:
            if r.get("available", r["observed"]) > now:
                continue
            scope = set(r["scope"].split())
            if target & scope and not target <= scope:
                raise ValueError("Split partially covered cohorts before making a decision")
            if target <= scope:
                records.append(r)
        yield a, sorted(records, key=lambda r: (r["observed"], r["id"]))


def bundle(now, a, records):
    return {"target": a["subject"], "time_utc": now, "kind": a["kind"],
            "records": [{k: r[k] for k in ("id", "observed", "text")} for r in records]}


def units():
    for case in load_cases():
        for t in case["cutoffs"]:
            for asset, records in snapshot(case, t):
                yield f'{case["id"]}/{t}/{asset["subject"]}', bundle(t, asset, records)
