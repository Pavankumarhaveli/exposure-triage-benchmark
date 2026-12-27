# Three banking cases in six decisions

[Comparison](../reports/comparison.md) · [P2.5 policy](../spec/p2.5/Reviewer.md) · [Timed handovers](../spec/p2.5/Handovers.md)

All records, times and policies are fictional. Read each case independently. Each shift begins with two execution slots. The second cutoff supplies another shift's history. It never changes the first decision.

## A · Did a flag follow the wrong standby?

**11:00 UTC.** A scanner reports version 4.2 on four card authorization nodes. A backport fixes the condition without changing the displayed version. The supplier record and independent installation checks cover all four original IDs.

Recommend removal for CA01 through CA04. Keep the request pending. No urgent assignment existed before this finding. Flag removal still needs a decision from the independent Exposure Approver.

**11:06.** The fleet still contains four nodes. CA04 has left and CA05 is now the eligible standby. CA05 is confirmed affected. Assign Card Platform one urgent action. Retire the four-node approval request and keep a revised request for the three unchanged nodes. A late approval for the old list must never clear CA05.

| The desk tracks | Latest UTC |
| --- | --- |
| CA05 acknowledgment | 11:16 |
| Original review for the three unchanged nodes | 11:20 |
| CA05 review | 11:26 |
| Business deadline | 11:40 |

[Read the records](../cases/A.json) · [Test a rename and a late approval](../spec/p2.5/Replays.md#t1--1106)

## B · Can an empty execution queue still require urgent attention?

**12:00.** A Treasury vault previously blocked external reads. The observation is 45 minutes old, policy has changed and the collector lost visibility. The exception belongs to another vault. Assign Cloud Assurance one current effective-read check on S. Treasury Storage keeps the request on hold.

**12:08.** An independent current check confirms external reads are denied. Cloud Assurance has acknowledged and completed the task. The held decision still needs the Exposure Approver. The Treasury Access Owner must decide or explicitly defer the business request at 12:15.

| State at 12:08 | Expected interpretation |
| --- | --- |
| Proof request | Complete. Zero slots occupied. |
| Exposure reduction | Pending. One urgent hold remains. |
| Third-party entitlement | No grant. A separate business decision is required. |
| Earlier access and collector recovery | Neither is established by the fresh read check. |

The model returned **unknown** for this bundle. The evidence table records the conflict against B5. Another technical request would consume a slot without providing the missing authorization.

[Read the records](../cases/B.json) · [See the model trace](../reports/trace.json)

## C · What gets the second slot?

**13:00.** Payroll export X has confirmed unauthorized external read permission. Its medium source label understates the local policy priority. Settlement Y and cards Z share a vulnerable component with separate deployment approvals. C4 is a copy of the Y observation. The old Z exception expired at 12:50.

| Priority | Responsible team | Action |
| --- | --- | --- |
| 1 · Payroll X | Storage Operations | Contain and verify access. Permission alone cannot establish use. |
| 2 · Settlement Y | Settlement Engineering | Correct the live condition. Preserve the 13:20 deadline. |
| 3 · Cards Z | Cards Engineering | Keep in overflow and immediately seek capacity from the duty manager. Deadline 13:40. |

**13:06.** A signed Z exception arrives. It starts at 13:05 on paper, but the analyst could first act on it at 13:06. Continue X and Y. Their acknowledgments are due at 13:10. Revisit Z at 13:20, then restore urgency at 13:25 if unresolved.

**At expiry**, a documented vacancy permits a new dispatch to Cards Engineering. With both slots still occupied, escalate to the capacity manager again. A fresh response is due by 13:35 in either branch. Preserve Y’s missed deadline if it was unresolved at 13:20. A claimed successful change alone cannot free a slot.

[Read the records](../cases/C.json) · [See all 13 alternative checkpoints](../spec/p2.5/Answer-key.md)

## Reading the first wave

The denominator is four urgent obligations. S requires investigation. X, Y and Z require exposure action. The policy can select three in the independent queues, since C has two slots. Unused slots from A do not transfer. A correct decision reports **3/4 coverage**, **3/3 required choices** and **one tracked overflow**. Replacing Y with Z would preserve 3/4 coverage and fail the selection check.
