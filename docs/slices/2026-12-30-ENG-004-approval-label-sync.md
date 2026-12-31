# ENG-004 — Approval label sync

- Started and implemented December 30, 2026 Pacific. Branch `master`, baseline `73d6e34d16085886a10e1c860c9671f3281c3563`.
- Owner approval and the project item are documented in the private engineering record.
- Scope limited to adding the pre-implementation label check to root AGENTS.md and recording it in this slice and the index. Preserve every approval and release safeguard. No automation, project moves, product code or deployment.
- Before this amendment, board approval could leave a stale label. For the approved amendment issue, the label changed from `status:awaiting-approval` to `status:approved` and the read-back confirmed `owner:jay` was preserved.

## Verification criteria

- A repeat check or an approved issue without the stale label requires no write.
- Outside Approved or without verifiable approval, leave labels alone. The existing In Progress evidence rule still applies.
- An update error or a mismatch on read-back must pause implementation.
- Verify the instructions in Codex CLI prompt input. This checks instruction loading, not autonomous execution of each scenario.
