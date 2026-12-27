# Contributing

Use a focused pull request with fictional records only. State which decision should change, the evidence that justifies it and one decision that must stay unchanged. Include a regression test for each.

- Keep the [P2.5 baseline](spec/p2.5/Reviewer.md) unchanged. Propose a new version for policy changes.
- Keep reference answers out of model inputs. Change the timestamp, scope or observed fact independently where possible.
- Run the Compare triage workflow on the proposed change. Inspect missed work and authorization errors even if the total is unchanged.
- If model inputs or the instruction change, produce a fresh trace on the proposed revision. Preserve the original run link and explain any different labels. Never edit a prediction to fit a desired outcome.
- Generated comparison text should match the replay output. Separate changes to the benchmark from results based on that change.

Only synthetic examples belong here. See the [security boundaries](SECURITY.md).
