# ENG-004 — Issue lifecycle

Started and implemented December 30, 2026 Pacific in IBKR. The active standard is [ENG-004 in AGENTS.md](../../AGENTS.md). Earlier ENG-004 records remain available for audit.

[Issue #9, Slice 1](https://github.com/jaybagc/agentic_harness/issues/9) was read on personal project `jaybagc/1`, item `PVTI_lAHOFEMn0s4Bxlg3zhWuNYk`, in **Approved** at 2026-12-31 04:09:47 UTC. Approval covered the numbered lifecycle amendment and its acceptance checks. The pickup read-back showed **In Progress** and `owner:codex`. The existing status label was preserved. Slice 2 requires its own approval.

The change updates only AGENTS.md and the slice documentation. It preserves the existing status-label mechanism, regression rules and repository-specific guardrails. Preview and production deployment were outside this documentation change.

## Fixture checks

| Input | Expected decision under ENG-004 |
| --- | --- |
| Approved, requested Slice 1, handoff read-back matches | Start exactly the recorded slice. |
| Awaiting approval with stale status:approved | Pause. |
| Approved with no pickup request | Wait for Jay. |
| In Progress with unchanged recorded scope and owner:codex | Resume without fresh approval. |
| Board or ownership update fails or read-back differs | Report the observed state and pause. |
| Additional scope while In Progress or changes in Preview | Verify Awaiting approval and owner:jay before appending scope. Retain earlier slices. |
| Pickup or rework with unrelated labels | Preserve those labels. |
| Build passes but preview deployment is partial | Stay In Progress. |
| Full verified test deployment | Record evidence and move to Preview. |
| Preview tested, production request absent | Stay in Preview and withhold deployment. |
| Explicit production request after preview testing | Deploy and verify while the card remains in Preview. Jay can then move it to Accepted. |
| Weekly review at 6 days 23 hours or 7 full days | Wait at the first boundary. Release at the second if uninterrupted and unchanged. Restart after rework. |

Baseline: `e11c2ba4cc11c13a2c34c5d8d5617a2a197990bf`. The fixture table was checked by walking each input through the written policy. All nine policy sections match and each slice index links to its local record. Fixture checks made no live board or issue changes.
