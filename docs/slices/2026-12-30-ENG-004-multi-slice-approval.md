# ENG-004 — Multi-slice approval

Implemented December 30, 2026 Pacific in IBKR. [Issue #9, Slice 3](https://github.com/jaybagc/agentic_harness/issues/9) uses the same approval recorded at 2026-12-31T04:19:56.3399329Z in [Slice 2](./2026-12-30-ENG-004-cloudpulse-cutover.md). Jay requested Slices 2 and 3. Slice 1 was already complete. Cloudpulse is the sole board. Issue #9 resumed in In Progress with owner:codex after matching issue identity and scope across the cutover.

The [active ENG-004 standard](../../AGENTS.md) and feature request template describe one issue approval for all existing slices and preserve explicit pickup, scope-change review and the production request and acceptance steps.

## Fixture walkthrough

| Scenario | Result under ENG-004 |
| --- | --- |
| Approval includes 1, 2 and 3. Jay requests 2 and 3. | Execute 2 then 3 under the recorded approval. Do not run 1 again. |
| Approval includes 1 and 2. Jay initially requests 1 only. | Hold 2 until requested. If Jay later requests 2 and unchanged work remains In Progress with verified ownership, retain the same approval. |
| Restart with unchanged recorded scope and verified owner. | Resume the requested approved slice. |
| Board cutover verifies the same issue and scope. | Retain the pickup and approval on the destination board. |
| A new slice is added or a requirement changes. | Pause and return to review. Verify Awaiting approval and owner:jay before appending the revision. Require fresh approval and request. |
| Wording changes without changing requirements. | Retain the existing approval. |
| Production deployment has not been explicitly requested. | Wait. Jay moves the card to Accepted after successful production verification. |

These are policy fixtures. No live issue was advanced to exercise them.
