# Exposure Triage Benchmark

[![Compare triage](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/compare.yml/badge.svg)](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/compare.yml)
[![Evidence inference](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/evidence.yml/badge.svg)](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/evidence.yml)
[![Policy P2.5](https://img.shields.io/badge/policy-P2.5-17526b)](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/tree/b655aa99d23e09950f5d678c13cc2592592364dc/spec/p2.5)

**Which urgent work survives when a team has only two slots?** This benchmark compares contextual rules with AI-assisted triage for vulnerability management and cloud security posture management. Three fictional banking cases test whether a replacement standby, a missing observation or a temporary exception changes the right decision.

[See the measured comparison](reports/comparison.md) · [Follow the three cases](docs/cases.md) · [Run on GitHub](#run-on-github) · [Inspect the scoring rules](spec/p2.5/Scoring.md)

## What happened in the run?

At **12:08**, Cloud Assurance supplied a fresh check proving external reads were blocked on a treasury vault. The model still classified the evidence as unknown. That would have requested another check. The policy challenged the discrepancy, released the completed proof task and kept the approval hold. Neither path authorized access.

| Banking decision · UTC | Contextual rules | AI proposal before checks | Assisted decision after checks |
| --- | --- | --- | --- |
| **A · Cards, 11:00** | Request clearance for four verified nodes | Same | Await approval. No urgent dispatch. |
| **A · 11:06** | Route affected replacement CA05 | Same | Card Platform gets CA05. Keep three unchanged nodes pending. |
| **B · Treasury, 12:00** | Verify effective reads on S | Same | Cloud Assurance receives one proof request. |
| **B · 12:08** | End the check. Keep the hold. | **Request proof again** | Reject the duplicate request. One urgent hold, zero slots occupied. |
| **C · Payroll, settlement and cards, 13:00** | Prioritize payroll X, then settlement Y | Same | Escalate cards Z for capacity. Keep its owner and deadline. |
| **C · 13:06** | Continue X and Y. Defer Z. | Same | Apply the signed exception to Z only, until 13:25. |

**11 of 12 technical classifications agreed.** One observation can cover a cohort, such as the three unchanged card nodes. A [second CPU run](reports/repeat.json) reproduced all 12 labels. These examples share subjects and are not independent trials. The first wave selected **3 of 4** urgent actions and **3 of 3** policy-required choices. One urgent action remained in tracked overflow.

The final columns agree by design. A conflicting model label cannot replace a verified fact. Compare the **raw** column to see what AI contributed. This run showed one extra verification request and no improvement in selection. It did not measure analyst productivity.

[First inference run](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/runs/52097585808) · [Recorded labels](reports/trace.json) · [Repeat run](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/runs/52098432130) · [Replay run](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/runs/52098432144) · [Method and limitations](docs/method.md)

## Run on GitHub

No vendor credentials, API keys or local setup are required. Run the workflows on your own fork, or inspect the linked runs here.

1. Enable **Actions** on the fork. Select **Compare triage** and choose **Run workflow**. This runs the policy tests and replays the committed model observations without loading model weights.
2. Open the run summary for the side-by-side queue and evidence table. Download the **triage-comparison** artifact for Markdown and per-subject JSON.
3. For fresh inference choose **Evidence inference**. A GitHub-hosted CPU runner loads a pinned [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306) revision and evaluates all six cutoffs. The **evidence-trace** artifact includes live labels, decisions and the comparison. A new run never overwrites the reference snapshot.

<details>
<summary>Equivalent commands for a Python 3.12 runner</summary>

From the repository root, the replay uses only the Python standard library.

```sh
python -m unittest discover -s tests -v
python -m triage.report --strict
```

A fresh run needs CPU PyTorch and the inference packages. See the [exact workflow](.github/workflows/evidence.yml) for installation and environment settings.

```sh
python -m triage.infer
python -m triage.report --trace reports/live.json --strict
```

</details>

## What the model can decide

The model reads scoped, time-limited narrative evidence and selects **exposed**, **clear** or **unknown**. The rules use typed observations for the same subjects. Both pass through the same priority, ownership, approval and capacity policy. The model has no tools, credentials or ability to change a system.

| Explore | Start here |
| --- | --- |
| Fictional evidence and timestamps | [Cards](cases/A.json) · [Treasury](cases/B.json) · [Combined queue](cases/C.json) |
| Frozen exercise and seven replays | [P2.5 participant sheet](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/blob/b655aa99d23e09950f5d678c13cc2592592364dc/spec/p2.5/Reviewer.md) · [Replay cards](spec/p2.5/Replays.md) |
| Decision logic | [Evidence reader](triage/model.py) · [Policy](triage/policy.py) · [Clocks and authority](triage/controls.py) |
| Reproducibility | [Scoring controls](tests/test_scores.py) · [Scenario tests](tests/test_triage.py) · [Contributing](CONTRIBUTING.md) |

> [!IMPORTANT]
> This is a reproducible decision-support benchmark using synthetic data. It has no approval for bank operations. It cannot scan infrastructure, approve a change, grant access or send a ticket. Keep real findings and personal data out of this public repository. See [security boundaries](SECURITY.md).
