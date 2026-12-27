# Method and limitations

[Run comparison](../reports/comparison.md) · [Case walkthrough](cases.md) · [P2.5 reference](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/tree/b655aa99d23e09950f5d678c13cc2592592364dc/spec/p2.5)

## What the experiment tests

Can a compact language model extract a technical condition from short banking records consistently enough to support an existing policy? The model interprets evidence. The policy decides the action. This is a test of classification and queue behavior on fictional data, with no live analyst trial.

1. [Scope](../triage/data.py) selects only observations available by each cutoff that apply to the entire subject group. A partial match forces a split. Withdrawn subjects drop out of the current queue. An ID may remain in the history of a prior request.
2. [Rules](../triage/policy.py) map structured findings, verified corrections, visibility changes and access checks to exposed, clear or unknown. Stale safety evidence is insufficient. A supplied record type is an authored fact, so the baseline has a structured representation advantage.
3. [AI extraction](../triage/model.py) sees the target, asset kind, cutoff, narrative records, observation times and source IDs. It receives neither the structured verdict types, reference decisions, grade nor later records. Qwen scores three next-token alternatives with a fixed instruction. The highest logit selects a label. The saved weights are normalized over those three alternatives only and are **not calibrated probabilities**.
4. [Comparison](../triage/report.py) applies the same ownership, urgency, approvals, exception and capacity logic to each classification. The raw AI proposal is the policy result implied by the model label. The model does not independently choose an owner or execute an action.
5. A matching label can be used. On disagreement the report records a challenge and retains the structured decision for the analyst to inspect. On absent or mismatched per-bundle evidence the assisted path falls back and strict replay fails. An unreadable file or an unrecognized model stops replay. The reference evidence IDs come from the policy. They are not claims of model-generated citations.
6. [Scoring](../triage/score.py) counts initial selections separately from rank, overflow and safety failures. [Human grading](../spec/p2.5/Scoring.md) remains necessary for meaning, authority and evidence quality. There is no model grader.

## How to reproduce the snapshot

The [original CPU run](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/runs/52097585808) produced [trace.json](../reports/trace.json). The file records the run and commit, runtime versions, Qwen revision, per-bundle fingerprint, label and relative weights. The fingerprint covers the instruction, model identity, revision and the text bundle. Code and structured policy changes must also be checked against Git history. The replay reads only the recorded observations and uses no model download. The fresh workflow downloads model files, uses safe tensors with remote model code disabled and runs on a GitHub-hosted CPU. Timing and scores may vary by runner. Both workflows have read-only repository permissions.

The [model snapshot](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306) is pinned. Runtime dependencies are versioned directly. The install is not a complete transitive dependency lock. A workflow infrastructure failure must be recorded as unavailable. Do not replace a failed live run with replay and label it live.

## Repeat run

A [second fresh inference job](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/runs/52098432130) used the same 12 input fingerprints and model revision. All labels agreed with the first run, including the unknown at 12:08. The relative weights can differ between CPU runners. Compare the [first trace](../reports/trace.json) and [second trace](../reports/repeat.json). This is a repeatability check on the same examples, with no new evaluation population.

## Why there are twelve classifications

Case A evaluates one cohort of three live nodes and one standby at each cutoff. B evaluates one vault twice. C evaluates three separately owned subjects twice. That makes 4 + 2 + 6 = 12. Repeated records are correlated. The 11 agreements do not imply 91.7% production accuracy. The final policy choices match by construction because conflicts are held back.

## Boundaries

The six main checkpoints have model output. The [seven replay families](../spec/p2.5/Replays.md) and [ten calibration controls](../spec/p2.5/Calibration.md) exercise decision rules through tests. They are not additional live model runs. The automated tests assert selected invariants of those scenarios. The written key covers human responsibilities that software cannot establish. There is no tested bank integration, protection against malicious real-world inputs, time-savings evidence or independently adjudicated production result.

## Design precedents

| Reference | Pattern applied here |
| --- | --- |
| [CERT/CC SSVC](https://github.com/CERTCC/SSVC) | Explicit decisions with a stated stakeholder perspective. P2.5 has its own policy. |
| [Prowler](https://github.com/prowler-cloud/prowler) | Show a first result quickly and link to detailed findings. This project consumes fictional records instead of scanning an account. |
| [Promptfoo](https://github.com/promptfoo/promptfoo) | Display different approaches on the same examples, including disagreements. |
| [Inspect AI](https://github.com/UKGovernmentBEIS/inspect_ai) | Separate evidence, inference and evaluation artifacts so a result can be traced. |
| [Capital One VulnHunter](https://github.com/capitalone/VulnHunter) | Challenge a conclusion against evidence. Scope here is decision support after a finding already exists. |

These are design references. No performance comparison with these projects was conducted.
