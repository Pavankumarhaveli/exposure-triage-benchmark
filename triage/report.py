"""Reconcile a real inference trace with the rules baseline. Never invent AI output."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

from .data import ROOT, load_cases, units
from .model import MODEL, REVISION
from .policy import assess, plan
from .score import first_wave

LABEL = {"act": "Urgent", "verify": "Request proof", "hold": "Await approval",
         "propose": "Propose reduction", "defer": "Timed deferral", "accepted": "Accepted"}
STATES = {"dispatch": "Start", "continue": "Continue", "overflow": "Escalate"}


def compare(trace, cases):
    if trace.get("model") != MODEL or trace.get("revision") != REVISION:
        raise ValueError("Unrecognized model or revision")
    records = trace["observations"]
    results = []
    for case in cases:
        for t in case["cutoffs"]:
            rows = assess(case, t, records)
            complete = all(r["proposal"] is not None for r in rows)
            results.append(dict(case=case["id"], title=case["title"], time=t, rows=rows,
                                rules=plan(rows, t, "rule"),
                                suggested=plan(rows, t, "proposal") if complete else None,
                                assisted=plan(rows, t)))
    return results


def summary(entry, field):
    result = entry[field]
    if result is None:
        return "Unavailable"
    parts = []
    for job in result["work"]:
        subjects = ", ".join(job["subjects"])
        if job["id"].startswith("verify-"):
            parts.append(f"Request proof for {subjects}")
        else:
            parts.append(f'{STATES[job["state"]]} {subjects}')
    column = {"rules": "rule", "suggested": "proposal", "assisted": "decision"}[field]
    for row in entry["rows"]:
        choice = row[column]
        if choice in ("act", "verify"):
            continue
        name = ", ".join(row["subject"].split())
        suffix = " until " + row["until"] if choice == "defer" else ""
        parts.append(f'{LABEL[choice]} for {name}{suffix}')
    return "<br>".join(parts)


def markdown(items, trace):
    rows = [r for item in items for r in item["rows"]]
    challenged = sum(r["check"] == "challenge" for r in rows)
    missing = sum(r["check"] == "fallback" for r in rows)
    supported = len(rows) - challenged - missing
    lines = [
        "# Rules and AI-assisted triage",
        "",
        f'P2.5 · {MODEL} · [inference run](https://github.com/Pavankumarhaveli/'
        f'exposure-triage-benchmark/actions/runs/{trace["run"]}) · UTC',
        "",
        f"**{supported}/{len(rows)}** technical labels matched the structured evidence. "
        f"**{challenged}** challenged. **{missing}** unavailable.",
        "",
        "The raw proposal shows what the model label would imply under the same policy. "
        "The assisted column retains the structured decision for a conflict or missing result. "
        "Counts show urgent duties, new dispatches and occupied slots in that order.",
        "",
        "| Cutoff | Rules | AI proposal | Assisted after checks | Urgent / new / slots |",
        "| --- | --- | --- | --- | --- |",
    ]
    for it in items:
        a = it["assisted"]
        lines.append(f'| {it["case"]} · {it["time"]} | {summary(it, "rules")} | '
                     f'{summary(it, "suggested")} | {summary(it, "assisted")} | '
                     f'{a["urgent"]} / {a["new"]} / {a["slots"]} |')
    lines += ["", "## First wave only", "",
              "| Path | Urgent work selected | Required choices | X before Y | Z tracked in overflow |",
              "| --- | --- | --- | --- | --- |"]
    for field, heading in [("rules", "Rules"), ("suggested", "AI proposal"),
                           ("assisted", "Assisted after checks")]:
        scores = first_wave(items, field)
        if scores is None:
            lines.append(f"| {heading} | Unavailable | n/a | n/a | n/a |")
        else:
            rank = "Yes" if scores["rank"] else "No"
            overflow = "Yes" if scores["overflow"] else "No"
            lines.append(f'| {heading} | {scores["coverage"]}/4 | {scores["required"]}/3 | '
                         f'{rank} | {overflow} |')
    lines += ["", "## Evidence checks", "",
              "| Time | Subjects | Observation IDs | Direct evidence | Model | Result |",
              "| --- | --- | --- | --- | --- | --- |"]
    for it in items:
        for r in it["rows"]:
            citation = ", ".join(r["evidence"]) or "No observation"
            lines.append(f'| {it["time"]} | {r["subject"]} | {citation} | '
                         f'{r["rules_fact"]} | {r["model_fact"]} | {r["check"]} |')
    lines += ["", "## Handoffs", "",
              "| Time | Rank | Action | Executor | State | Expected reply from | Reply by |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
    for it in items:
        for j in it["assisted"]["work"]:
            lines.append(f'| {it["time"]} | {j["rank"]} | {", ".join(j["subjects"])} | {j["executor"]} | '
                         f'{j["state"]} | {j["ack_from"]} | {j["ack_by"]} |')
    lines += ["", "All cases are fictional. These are proposals, with no messages sent or access granted. "
              "An agreement over repeated subjects does not measure human accuracy or time saved.", ""]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trace", type=Path, default=ROOT / "reports" / "trace.json")
    parser.add_argument("--strict", action="store_true", help="Reject incomplete or stale replay")
    args = parser.parse_args()
    trace = json.loads(args.trace.read_text())
    items = compare(trace, load_cases())
    report = markdown(items, trace)
    output = ROOT / "reports"
    output.mkdir(exist_ok=True)
    (output / "comparison.md").write_text(report)
    (output / "decisions.json").write_text(json.dumps(items, indent=2) + "\n")
    print("REPORT_START")
    print(report, end="")
    print("REPORT_END")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as stream:
            stream.write(report)
    if args.strict:
        if set(trace["observations"]) != {k for k, _ in units()}:
            raise SystemExit("Unexpected subject set")
        if any(r["check"] == "fallback" for it in items for r in it["rows"]):
            raise SystemExit("Stale or missing inference. See the evidence table.")


if __name__ == "__main__":
    main()
