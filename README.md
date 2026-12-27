# Exposure Triage Benchmark

[![Compare triage](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/compare.yml/badge.svg)](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/compare.yml)
[![Evidence inference](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/evidence.yml/badge.svg)](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/evidence.yml)

A reproducible comparison of rule-based and AI-assisted triage for software vulnerabilities and cloud access risks in three fictional banking scenarios.

[View the full report](reports/comparison.md) · [Explore the scenarios](docs/cases.md) · [Quick start](#quick-start) · [Method and limitations](docs/method.md)

## Results

The [rules](triage/policy.py) read structured security records. The [language model](triage/model.py) reads the corresponding notes. Both classify each asset or group as **exposed**, **clear** or **unknown**.

**The model matched the rules on 11 of 12 classifications.**

| Banking scenario | Rule-based assessment | Model agreement | Recommended action |
| --- | --- | --- | --- |
| [Card payments](cases/A.json) | Three servers have the fix. The replacement server lacks it. | 4 of 4 | Assign the replacement to the card platform team for remediation. |
| [Treasury vault](cases/B.json) | Access was unknown until a check confirmed external reads were blocked. | **1 of 2** | Mark the check complete. Keep the access request on hold for approval. |
| [Payroll, settlement and cards](cases/C.json) | All three services remain exposed. | 6 of 6 | Prioritize payroll and settlement. Defer the cards fix only when a signed exception applies. |

> **Why the Treasury result matters**
>
> The model still reported `unknown` after [Cloud Assurance verified the block](cases/B.json#L69-L76). Acting on that label would have triggered a duplicate request. The access request still needed separate approval.

Both paths use the same policy, which keeps the rules-based decision on disagreement. **Final actions match by design.** The sample includes repeated assets. These results measure agreement on the examples and cannot establish production accuracy or time saved.

## Quick start

Replay the saved predictions from the repository root with Python 3.12. No model download, API key or additional packages are required.

```sh
python -m triage.report --strict
```

The command prints the comparison and writes `reports/comparison.md` and `reports/decisions.json`.

### Run on GitHub

Fork the repository, enable **Actions**, select a workflow and choose **Run workflow**.

- [Compare triage](.github/workflows/compare.yml) runs the tests and checks that the replay reproduces the published report.
- [Evidence inference](.github/workflows/evidence.yml) runs Qwen2.5-1.5B-Instruct on a CPU and generates a fresh comparison.

## Proposed evaluation

Compare a prefilled handover template with the same template plus an AI summary that cites the source records. Measure accepted handovers per analyst hour, including corrections, and track duplicate requests and missed urgent work.

---

[Recorded predictions](reports/trace.json) · [Scoring criteria](spec/p2.5/Scoring.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

Use synthetic data only. The benchmark cannot scan infrastructure, change access or send tickets.
