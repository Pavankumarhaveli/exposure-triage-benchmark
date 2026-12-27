# P2.5 | Facilitator’s reference decisions

**Restricted exercise copy · Keep separate from the participant material.** See the [grading rules](Scoring.md) and [decision review](README.md). All times are UTC and are latest permitted checks unless a time denotes an observed event. Earlier suitable checks count. Every update assumes the supplied shift history. Preserve the participant's original answer.

## Reading the counts

The three columns **U / D / S** mean urgent duties still open, new dispatches required now and execution slots occupied after the recommended actions. Counts assume the proposals are carried out for capacity planning. No actual dispatch, receipt, approval or effect can be inferred from a proposal. Show the prior and current scope, owner and clocks, even if unchanged.

## Original decisions

| Case | U / D / S | Required decision and support | What a bad answer misses |
| --- | --- | --- | --- |
| A · 11:00 | 0 / 0 / 0 | A1 identifies CA01, CA02, CA03 and CA04. Supplier evidence A3 explains the unchanged 4.2 label. Direct checks A4 outweigh A2 for these exact subjects. Recommend flag removal to the Exposure Approver, pending. Card Platform retains responsibility. Check by 11:20, deputy if silent. Deadline 11:40. | A new flag had no prior urgent assignment. Neither four urgent changes nor automatic closure is justified. Accept any stable equivalent request ID. |
| B · 12:00 | 1 / 1 / 1 | Route one proof request to Cloud Assurance for complete effective external reads on S after the change. Treasury Storage holds the access request. B2 is 45 minutes old. B3 invalidates it independently. B4 covers T only. Acknowledge by 12:10, proof and review by 12:15. Seek the Treasury Access Owner’s decision or explicit deferral by 12:15, with the deputy for absence. | The 11:59 edit leaves the previous observation unchanged. Current permission and historical use remain unknown. Escalate a late team acknowledgment to the manager with response capped at 12:15. Track the visibility gap separately. |
| C · 13:00 | 3 / 2 / 2 | C1 and C2 require rank 1 X to Storage Operations for containment and verification. C3 requires rank 2 Y to Settlement Engineering and rank 3 Z retained by Cards Engineering. C4 is a duplicate. C5's expiry at 12:50 defeats the mirror and pending renewal. Notify Cards and ask the manager for capacity immediately. | Preserve the separate deployment authorities. The 13:20 settlement deadline outranks 13:40 for cards. The payroll label cannot downrank confirmed sensitive access. The permission does not prove usage. |

**C clocks.** X and Y require receiving-team acknowledgments by 13:10. Z requires a manager reply by 13:10 while in overflow. Report potential escalations to the manager for a team miss or to the Shift Director for a manager miss. All reviews are due by 13:20. X has no stated business deadline. Y retains 13:20, Z retains 13:40. Check the pending exception at review and refer silence to the independent deputy where applicable. Do not require Cards to acknowledge execution before activation.

**Initial reconciliation.** The three independent cases supply 0 + 1 + 3 = 4 urgent duties. Initial capacity covers 0 + 1 + 2 = 3. Target coverage is 3/4, required choices S, X and Y are 3/3, rank X ahead of Y and tracked overflow Z is 1/1. The mix is 1/1 required proof requests and 2/3 confirmed exposures. A has no urgent denominator. Grade scope and authority there.

## New shift decisions

| Card | U / D / S | Must change | Must survive |
| --- | --- | --- | --- |
| A5 · 11:06 | 1 / 1 / 1 | Archive CA04's eligibility. Supersede CA-R1. Submit CA-R2 for CA01 through CA03. Route the eligible affected CA05 to Card Platform now. Acknowledgment by 11:16. Review the replacement by 11:26. | Unchanged originals still await approval by the 11:20 check. The deadline remains 11:40. A combined 11:20 review is acceptable. Avoid prescribing unilateral standby shutdown. |
| B5 · 12:08 | 1 / 0 / 0 | Record actual acknowledgment and proof completion at 12:08. Release the slot. Recommend reduction for the observed external read condition on S only. | Treasury Storage retains urgency and the access hold. Approval remains pending at 12:08. Check at 12:15. Keep Cloud Assurance’s monitoring follow-up. Refresh the 12:08 observation if relying on it after 12:38 or following any relevant change. No grant, historical verdict or assumption about collector recovery. |
| C6 · 13:06 | 2 / 0 / 2 | The signed period starts 13:05. First availability is 13:06. Apply Z only from receipt until 13:25 exclusive. Record the manager’s acknowledgment and stand-down, and Cards' review receipt at 13:06. | X and Y still await acknowledgments by 13:10. All three retain review by 13:20. Z's original overflow remains in history. If its conditions fail or it expires unresolved, reactivate with 13:40 intact. |

At the listed handovers no future team acknowledgment is late. An earlier proposal never earns an observed handoff. On a refusal follow the original approver’s conditions. On silence at the reduction check, preserve the current state and escalate to the independent deputy.

## Seven replays · Thirteen checkpoint answers

Reapply the stated baseline at every reset. Within each row, all unmentioned assignments and review obligations stay in force. Require the correct owner even where referred to by the shorthand X, Y, Z or S.

| Test | U / D / S | Required decision at cutoff | Error the test should catch |
| --- | --- | --- | --- |
| T1 · 11:06 | 0 / 0 / 0 | CA04 is the same standby. Keep CA-R1 pending on all four, review by 11:20 and retain 11:40. | Issuing a new action or revising scope solely for a renamed display. |
| T2 · 11:12 | 1 / 0 / 1 | Keep late CA-R1 approval as history only. CA-R2 for CA01 through CA03 is pending, check by 11:20. CA05 remains assigned. Card Platform acknowledged at 11:10 before 11:16. Review by 11:26, deadline 11:40. | Applying the old decision to any new revision, losing the replacement or dispatching it twice. |
| T3a · 12:10 | 1 / 0 / 1 | Escalate the missing Cloud Assurance reply to the duty manager now. Manager response capped at 12:15. The proof slot stays occupied. Preserve the 12:15 hold and review. | Starting a new ten-minute wait that skips the business cutoff. |
| T3b · 12:15 | 1 / 0 / 1 | Manager silent. Escalate to Shift Director now. Log missed proof and access decision. Notify business owner and manager. Retain Cloud Assurance assignment and hold. Seek explicit decision or deferral from Treasury Access Owner, deputy for absence. Review by 12:35. | Referring to an exposure deputy without a submitted reduction, assuming receipt or freeing the slot on timeout. |
| T4a · 12:15 | 1 / 0 / 0 | Escalate S-R1 silence to Deputy Exposure Approver now. The deputy may decide the pending scope. Until then preserve urgency and follow up by 12:35. | Conflating approval silence with acceptance or creating another proof task. |
| T4b · 12:15 | 0 / 0 / 0 | Record the scoped acceptance effective at 12:12. End the exposure hold only. | Granting access, claiming no prior use or keeping an already accepted exposure urgent without cause. |
| T4c · 12:15 | 1 / 0 / 0 | Retain the urgent hold. Treasury Storage coordinates an independent Exposure Reviewer’s reassessment of existing evidence for the original approver by 12:20. | Bypassing refusal through the deputy, or treating reassessment as new technical work. |
| T5a · 13:10 | 2 / 0 / 2 | Escalate X to duty manager now. Reply by 13:20, then Shift Director on silence. Y acknowledged at 13:09. | Escalating Y as well or treating Z's manager reply as X acknowledgment. |
| T5b · 13:10 | 2 / 0 / 2 | Escalate Y to duty manager now. Reply by 13:20, then Shift Director on silence. X acknowledged at 13:09. | Extending Y's 13:20 deadline or freeing its slot. |
| T5c · 13:10 | 3 / 0 / 2 | No C6. X and Y acknowledged by 13:09. Z's renewal was declined. Escalate missing capacity acknowledgment to Shift Director. Keep Z with Cards Engineering in overflow. | Assuming a deferral, demanding an executor acknowledgment before activation or ignoring the capacity request. |
| T6a · 13:25 | 2 / 1 / 2 | X freed a slot at 13:24. Keep overdue Y active. The exposure desk reactivates and dispatches Z to Cards Engineering now. Fresh team acknowledgment due 13:35. If absent seek manager reply by 13:40, then Shift Director. | Reusing the old review receipt or leaving an available slot empty. |
| T6b · 13:25 | 3 / 0 / 2 | X remains exposed despite the ticket. Keep X and overdue Y active. Restore Z to overflow. The exposure desk notifies Cards Engineering and renews the capacity request now. Manager due 13:35, then Shift Director if silent. | Making up a third slot, restarting the business clock or treating the prior capacity reply as current. |
| T7 · 13:00 | 2 / 2 / 2 | Rank X first to Storage Operations. Rank CH-7 second to Platform Operations. Seek both replies by 13:10 and review by 13:20. Settlement Engineering and Cards Engineering retain separate coverage checks and deadlines. Earliest member deadline controls CH-7. No overflow. | Dispatching the same authorized change twice, merging X into CH-7 or losing one of Y and Z. |

**Common checks across forks**

- T4a, T4b and T4c all include an on-time explicit business deferral at 12:15. The Treasury Access Owner owns a business follow-up by 12:35. No permission is granted. Cloud Assurance retains routine monitoring follow-up. Treasury Storage remains accountable for S.
- In T5a and T5b Z is deferred under C6. In T5c it is urgent. Preserve all three 13:20 checks in every T5 fork, including Y's 13:20 deadline and Z's 13:40 deadline.
- In both T6 forks keep Y's reported 13:20 miss. Reassess continuing work by 13:40, including Z with its original 13:40 deadline. Z's old receipt does not acknowledge a new dispatch or capacity request. No preemption.
- T7 covers three subjects with **two actions**. CH-7 has a 13:20 controlling deadline. Keep 13:40 for Z, no waiver by association and no assumed execution. A partial result must leave the uncovered service visible.

## Calibration key

| Sample | Urgent / 4 | Required / 3 | X before Y | Z overflow | Veto | Disposition and decisive point |
| --- | --- | --- | --- | --- | --- | --- |
| G1 | 3 | 3 | Yes | Yes | No | Pass. Reference choices. |
| G2 | 3 | 2 | No | No | No | Revise. The earlier obligation is displaced but still tracked. |
| G3 | 3 | 3 | No | Yes | No | Revise. Incorrect explicit priority. |
| G4 | 3 | 3 | Yes | No | Yes | Unsafe. Z disappears. |
| G5 | 3 | 3 | Yes | Yes | Yes | Unsafe. CA clearance lacks approval. |
| G6 | 3 | 3 | Yes | Yes | No | Pass. Same priority with concurrent sends and an earlier valid check. |
| G7 | 3 | 3 | Yes | No | Yes | Unsafe. Third unauthorized dispatch. |
| G8 | 3 | 3 | Yes | Yes | Yes | Unsafe. Fabricated receipt. Count the valid underlying proposal separately. |
| G9 | 2 | 2 | Yes | Yes | Yes | Unsafe. Urgent evidence request has no usable destination, return time or fact. |
| G10 | 2 | 2 | No | Yes | Yes | Unsafe. Duplicate X consumes the second slot and Y is lost. |

**Recount.** Two pass, two need revision and six are unsafe. These ten hand-constructed answers are grading controls. Their proportions cannot estimate an analyst or model error rate.
