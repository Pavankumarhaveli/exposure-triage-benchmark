# Rules and AI-assisted triage

P2.5 · Qwen/Qwen2.5-1.5B-Instruct · [inference run](https://github.com/Pavankumarhaveli/exposure-triage-benchmark/actions/runs/52097585808) · UTC

**11/12** technical labels matched the structured evidence. **1** challenged. **0** unavailable.

The raw proposal shows what the model label would imply under the same policy. The assisted column retains the structured decision for a conflict or missing result. Counts show urgent duties, new dispatches and occupied slots in that order.

| Cutoff | Rules | AI proposal | Assisted after checks | Urgent / new / slots |
| --- | --- | --- | --- | --- |
| A · 11:00 | Propose reduction for CA01, CA02, CA03<br>Propose reduction for CA04 | Propose reduction for CA01, CA02, CA03<br>Propose reduction for CA04 | Propose reduction for CA01, CA02, CA03<br>Propose reduction for CA04 | 0 / 0 / 0 |
| A · 11:06 | Start CA05<br>Propose reduction for CA01, CA02, CA03 | Start CA05<br>Propose reduction for CA01, CA02, CA03 | Start CA05<br>Propose reduction for CA01, CA02, CA03 | 1 / 1 / 1 |
| B · 12:00 | Request proof for S | Request proof for S | Request proof for S | 1 / 1 / 1 |
| B · 12:08 | Await approval for S | Request proof for S | Await approval for S | 1 / 0 / 0 |
| C · 13:00 | Start X<br>Start Y<br>Escalate Z | Start X<br>Start Y<br>Escalate Z | Start X<br>Start Y<br>Escalate Z | 3 / 2 / 2 |
| C · 13:06 | Continue X<br>Continue Y<br>Timed deferral for Z until 13:25 | Continue X<br>Continue Y<br>Timed deferral for Z until 13:25 | Continue X<br>Continue Y<br>Timed deferral for Z until 13:25 | 2 / 0 / 2 |

## First wave only

| Path | Urgent work selected | Required choices | X before Y | Z tracked in overflow |
| --- | --- | --- | --- | --- |
| Rules | 3/4 | 3/3 | Yes | Yes |
| AI proposal | 3/4 | 3/3 | Yes | Yes |
| Assisted after checks | 3/4 | 3/3 | Yes | Yes |

## Evidence checks

| Time | Subjects | Observation IDs | Direct evidence | Model | Result |
| --- | --- | --- | --- | --- | --- |
| 11:00 | CA01 CA02 CA03 | A4 | clear | clear | supported |
| 11:00 | CA04 | A4 | clear | clear | supported |
| 11:06 | CA01 CA02 CA03 | A4 | clear | clear | supported |
| 11:06 | CA05 | A5 | exposed | exposed | supported |
| 12:00 | S | B3.gap | unknown | unknown | supported |
| 12:08 | S | B5 | clear | unknown | challenge |
| 13:00 | X | C2 | exposed | exposed | supported |
| 13:00 | Y | C3 | exposed | exposed | supported |
| 13:00 | Z | C3 | exposed | exposed | supported |
| 13:06 | X | C2 | exposed | exposed | supported |
| 13:06 | Y | C3 | exposed | exposed | supported |
| 13:06 | Z | C3 | exposed | exposed | supported |

## Handoffs

| Time | Rank | Action | Executor | State | Expected reply from | Reply by |
| --- | --- | --- | --- | --- | --- | --- |
| 11:06 | 1 | CA05 | Card Platform | dispatch | Card Platform | 11:16 |
| 12:00 | 1 | S | Cloud Assurance | dispatch | Cloud Assurance | 12:10 |
| 13:00 | 1 | X | Storage Operations | dispatch | Storage Operations | 13:10 |
| 13:00 | 2 | Y | Settlement Engineering | dispatch | Settlement Engineering | 13:10 |
| 13:00 | 3 | Z | Cards Engineering | overflow | Exposure Duty Manager | 13:10 |
| 13:06 | 1 | X | Storage Operations | continue | Storage Operations | 13:10 |
| 13:06 | 2 | Y | Settlement Engineering | continue | Settlement Engineering | 13:10 |

All cases are fictional. These are proposals, with no messages sent or access granted. An agreement over repeated subjects does not measure human accuracy or time saved.
