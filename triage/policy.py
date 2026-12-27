"""Policy P2.5 for fictional time-bounded snapshots. No external actions."""
from __future__ import annotations

from .data import after, bundle, minutes, snapshot
from .model import LABELS, fingerprint

VERDICTS = {"affected": "exposed", "permitted": "exposed",
            "corrected": "clear", "blocked": "clear", "gap": "unknown", "change": "unknown"}


def condition(records, now):
    observations = [r for r in records if r["type"] in VERDICTS]
    if not observations:
        return "unknown", []
    last = max(r["observed"] for r in observations)
    decisive = [r for r in observations if r["observed"] == last]
    states = {VERDICTS[r["type"]] for r in decisive}
    # A stale negative never clears a condition. A known exposure stays visible.
    fact = states.pop() if len(states) == 1 else "unknown"
    if fact == "clear" and minutes(now) - minutes(last) > 30:
        fact = "unknown"
    return fact, [r["id"] for r in decisive]


def waiver(records, now):
    entries = [r for r in records if r["type"] == "waiver"]
    if not entries:
        return None
    r = entries[-1]
    if ({"risk", "exposure"} <= set(r.get("approvals", []))
            and r.get("conditions") is True and r.get("start") and r.get("end")
            and max(r["start"], r.get("available", r["observed"])) <= now < r["end"]):
        return r
    return None


def effective_approval(records, asset):
    requests = [r for r in records if r["type"] == "request"]
    if not requests:
        return False
    request = requests[-1]
    members = set(request["scope"].split())
    if any(r["type"] == "withdraw" and members.intersection(r["scope"].split())
           and r["observed"] >= request["observed"] for r in records):
        return False
    decisions = [r for r in records if r["type"] in {"approve", "refuse"}
                 and r.get("revision") and r["revision"] == request.get("revision")
                 and r["observed"] >= request["observed"]
                 and r.get("authority") == "exposure"
                 and set(r["scope"].split()) == members]
    return bool(decisions and decisions[-1]["type"] == "approve"
                and set(asset["subject"].split()) <= members)


def disposition(fact, records, exception, approved):
    if fact == "unknown":
        return "verify"
    if fact == "clear":
        if approved:
            return "accepted"
        if any(r["type"] == "assignment" for r in records):
            return "hold"
        return "propose"
    return "defer" if exception else "act"


def read_model(trace, key, inputs):
    observation = trace.get(key)
    if not isinstance(observation, dict):
        return "missing"
    if observation.get("fingerprint") != fingerprint(inputs):
        return "stale"
    value = observation.get("label")
    return value if value in LABELS else "invalid"


def assess(case, now, trace=None):
    """Compare model extraction with direct observations before applying a reduction."""
    active = [r for r in case["records"] if r.get("available", r["observed"]) <= now]
    output = []
    for asset, records in snapshot(case, now):
        key = f'{case["id"]}/{now}/{asset["subject"]}'
        fact, basis = condition(records, now)
        exception = waiver(records, now)
        # Check withdrawals across the entire request, including former members.
        scoped = records + [r for r in active if r["type"] == "withdraw" and r not in records]
        approved = effective_approval(scoped, asset)
        rule = disposition(fact, records, exception, approved)
        prediction = read_model(trace or {}, key, bundle(now, asset, records))
        proposal = (disposition(prediction, records, exception, approved)
                    if prediction in LABELS else None)
        if trace is None:
            check = "rules only"
        elif prediction not in LABELS:
            check = "fallback"
        elif prediction != fact:
            check = "challenge"
        else:
            check = "supported"
        # Technical disagreement is surfaced even when the operational choice agrees.
        final = proposal if check == "supported" else rule
        assignment = next((r for r in reversed(records) if r["type"] == "assignment"), None)
        initial = max(asset.get("from", "00:00"), case["cutoffs"][0])
        review = after(initial, 20, asset.get("due"))
        row = dict(key=key, subject=asset["subject"], job=asset["job"],
                   owner=asset["owner"], kind=asset["kind"], due=asset.get("due"),
                   evidence=basis, sources=[r["id"] for r in records],
                   rules_fact=fact, model_fact=prediction,
                   rule=rule, proposal=proposal, check=check, decision=final,
                   executor=asset.get("executor", asset["owner"]),
                   first_seen=min((r.get("available", r["observed"]) for r in records
                                   if r["id"] in basis), default=now),
                   review=review, assignment=assignment["observed"] if assignment else None,
                   receipt=next((r["ack"] for r in reversed(records) if r.get("ack")), None),
                   exception=exception["id"] if exception else None)
        if exception:
            row["until"] = exception["end"]
            row["review"] = min(review, exception["end"])
        row["investigator"] = asset.get("investigator", asset["owner"])
        output.append(row)
    return output


def plan(rows, now, field="decision", capacity=2):
    """Group only jointly authorized work. Existing assignments cannot be preempted."""
    if capacity < 0:
        raise ValueError("Negative capacity")
    jobs = {}
    for r in rows:
        choice = r[field]
        if choice not in ("act", "verify"):
            continue
        job_id = r["job"] if choice == "act" else "verify-" + r["job"]
        owner = r["executor"] if choice == "act" else r["investigator"]
        started = None if choice == "verify" and r["receipt"] else r["assignment"]
        item = jobs.setdefault(job_id, dict(id=job_id, executor=owner, subjects=[],
                                          due=None, first_seen=r["first_seen"],
                                          assignment=started, cloud=False))
        if item["executor"] != owner or item["assignment"] != started:
            raise ValueError("Conflicting execution scopes. Split the work.")
        item["subjects"].extend(r["subject"].split())
        if r["due"]:
            item["due"] = min(item["due"] or r["due"], r["due"])
        item["cloud"] |= r["kind"] == "cloud" and choice == "act"
        item["first_seen"] = min(item["first_seen"], r["first_seen"])
    ordered = sorted(jobs.values(), key=lambda j: (
        not j["cloud"], j["due"] or "24:00", j["first_seen"], min(j["subjects"])))
    free = capacity - sum(bool(j["assignment"]) for j in ordered)
    if free < 0:
        raise ValueError("Existing assignments exceed capacity")
    for rank, j in enumerate(ordered, 1):
        j["rank"] = rank
        if j["assignment"]:
            j["state"] = "continue"
        elif free:
            j["state"] = "dispatch"
            free -= 1
        else:
            j["state"] = "overflow"
        j["ack_by"] = after(j["assignment"] or now, 10, j["due"])
        j["ack_from"] = ("Exposure Duty Manager" if j["state"] == "overflow"
                         else j["executor"])
    holds = sum(r[field] == "hold" for r in rows)
    return {"work": ordered, "urgent": len(ordered) + holds,
            "new": sum(j["state"] == "dispatch" for j in ordered),
            "slots": capacity - free, "holds": holds}
