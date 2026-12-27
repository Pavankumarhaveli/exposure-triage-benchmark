# Exposure Triage Benchmark

[![Compare triage](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/compare.yml/badge.svg)](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/compare.yml)
[![Evidence inference](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/evidence.yml/badge.svg)](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/workflows/evidence.yml)

**Can AI help an analyst decide whether a security exposure is still open?**

This benchmark compares rules that read structured records with a language model that reads the accompanying notes. It covers software vulnerabilities and cloud access across three fictional banking scenarios.

**The model agreed with the rules on 11 of 12 classifications.** In the remaining case, it missed a completed access check. The policy prevented a duplicate request. Analyst time was not measured.

[View the comparison](reports/comparison.md) · [Explore the cases](docs/cases.md) · [Run on GitHub](#run-on-github)

## Does Treasury need another access check?

At 11:57 UTC, monitoring lost visibility into a vault holding confidential statements. Two minutes later, a ticket said “no open findings.” A third party was waiting for read access.

| Evidence available | Rules | Model | Action under the policy |
| --- | --- | --- | --- |
| **12:00** · The last check predates a policy change. | Unknown | Unknown | Ask Cloud Assurance to check external access. Keep the request on hold. |
| **12:08** · A fresh check confirms external reads are blocked. | Clear | **Unknown** | Mark the check complete. Await exposure approval. |

“Clear” describes the vault’s current exposure. It grants no access. The Treasury Access Owner still had to decide or defer the request by 12:15.

[Source records](cases/B.json) · [Model output](reports/trace.json) · [Approval policy](spec/p2.5/Reviewer.md)

## Results across the three cases

Each case has two decision times. The [model](triage/model.py) labels each active asset or group **exposed**, **clear** or **unknown**. The [rules](triage/policy.py) use structured evidence types that the model never sees.

| Scenario | What the rules found | Model agreement | What the policy recommended |
| --- | --- | --- | --- |
| [Card payments](cases/A.json) | Three servers have the fix. A replacement standby lacks it. | 4 of 4 | Assign the replacement to Card Platform. Keep the other three pending approval. |
| [Treasury](cases/B.json) | Access was uncertain, then verified as blocked. | 1 of 2 | Finish the verification and await approval. |
| [Payroll, settlement and cards](cases/C.json) | All three services remain exposed. | 6 of 6 | With capacity for two actions, start payroll and settlement. Escalate cards, then defer it under a signed exception until 13:25. |

**Final actions match by design.** One policy sets priority, ownership and deadlines for both paths. It retains the rules-based action on any disagreement. The 12 classifications include repeated assets. They cannot establish production accuracy or better prioritization.

## Where AI could help next

**Proposed experiment** · Can analysts prepare a reliable handover faster when the notes conflict?

A template can use the existing fields to show **Vault S · External reads blocked · Await approval**. The work left for the analyst is explaining why the ticket was inconclusive and what remains unknown. That is where a draft with source links could help.

The current classifier returns a label. This illustrative AI draft was prepared separately and edited for clarity.

> **Treasury handover, 12:08 UTC**
>
> Monitoring [lost coverage at 11:57](cases/B.json#L40-L46), so the [11:59 ticket](cases/B.json#L47-L53) could not establish who had access. [Cloud Assurance’s 12:08 check](cases/B.json#L69-L76) confirmed external reads were blocked. Earlier use and monitoring recovery remain unknown.

**What if the 12:08 check never arrived?** Withhold that record and the draft should flag access as unknown and ask Cloud Assurance for verification. The ticket alone cannot justify closure.

### How to measure the benefit

1. **Compare the same task.** Give both groups the same rules, searchable records, links and prefilled template. Only one group gets an AI draft to verify and correct. Approval authority stays unchanged.
2. **Test unseen cases.** Randomly assign comparable cases across groups. No analyst sees two versions of a case. Independent reviewers grade handovers against an agreed answer key without knowing which tool was used.
3. **Measure accepted handovers per staff hour.** Include checking, corrections and follow-up by service teams. Track duplicate requests, unsupported claims, missed urgent work and model costs.

Set a minimum productivity gain and quality criteria before testing. Keep the template alone unless the draft meets both targets and covers its cost. Pause if a draft causes an unsafe closure or missed urgent action.

## Run on GitHub

Fork the repository, enable **Actions**, select a workflow and choose **Run workflow**. No model API key is required.

| Workflow | What it does | Download |
| --- | --- | --- |
| [Compare triage](.github/workflows/compare.yml) | Runs the policy tests and replays the saved labels at all six decision times. Checks the report against the committed version. | `triage-comparison` |
| [Evidence inference](.github/workflows/evidence.yml) | Runs a pinned Qwen2.5-1.5B-Instruct model on a CPU and generates a new comparison. | `evidence-trace` |

Both workflows show the comparison in the run summary. A [second inference run](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/runs/52098432130) reproduced all 12 labels from the [original run](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/runs/52097585808), including the Treasury disagreement.

<details>
<summary>Replay with Python 3.12</summary>

From the repository root, run the tests and regenerate the report using the standard library.

```sh
python -m unittest discover -s tests -v
python -m triage.report --strict
```

For new model output, follow the [CPU setup](.github/workflows/evidence.yml) first.

```sh
python -m triage.infer
python -m triage.report --trace reports/live.json --strict
```

</details>

[Method and limitations](docs/method.md) · [Repeat trace](reports/repeat.json) · [Scoring criteria](spec/p2.5/Scoring.md) · [Seven replay tests](spec/p2.5/Replays.md) · [Contributing](CONTRIBUTING.md)

**Synthetic data only.** This benchmark cannot scan systems, send tickets, change access or approve remediation. Keep real findings and personal data out of the repository. See the [security boundaries](SECURITY.md).
