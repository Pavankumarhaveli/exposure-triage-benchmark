"""Clock and authority decisions for the P2.5 paper replays."""
from .data import after, minutes


def response(now, *, start, deadline=None, manager=False, receipt=None):
    """Evaluate a reply against the current handoff, ignoring prior or future replies."""
    due = after(start, 10, deadline)
    observed = receipt if receipt and start <= receipt <= now else None
    if observed and observed <= due:
        return {"due": due, "status": "acknowledged", "received": observed}
    if minutes(now) < minutes(due):
        return {"due": due, "status": "pending"}
    return {"due": due, "status": "late" if observed else "missing",
            "received": observed, "escalate": "Shift Director" if manager else "Exposure Duty Manager",
            "reply_by": None if manager else after(due, 10, deadline)}


def treasury(now, *, proof=None, reduction=None, decision=None, deferred=None):
    """A scoped reduction cannot confer entitlement. Missing evidence is a separate branch."""
    cutoff = "12:15"
    if any(t and t > now for t in (proof, decision, deferred)):
        raise ValueError("No future records")
    if reduction not in (None, "accepted", "refused"):
        raise ValueError("Unknown approval state")
    if bool(reduction) != bool(decision) or (decision and (not proof or decision < proof)):
        raise ValueError("An exposure decision requires a prior scoped observation")
    result = {"urgent": reduction != "accepted", "proof_slot": int(not proof),
              "access": "deferred" if deferred else "on hold",
              "business_due": after(deferred, 20) if deferred else cutoff,
              "business_missed": (deferred or now) > cutoff or (now == cutoff and not deferred)}
    if not proof:
        result["next"] = "Cloud Assurance"
    elif reduction == "refused":
        result["next"] = "Exposure Reviewer"
        result["reassess_by"] = "12:20"
    elif reduction == "accepted":
        result["next"] = None
    elif now >= cutoff:
        result["next"] = "Deputy Exposure Approver"
    else:
        result["next"] = "Exposure Approver"
    return result
