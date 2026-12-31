# ENG-004 — Board approval

- Started and implemented 2026-12-30 Pacific on `master`. Baseline `d48f3c8132115b19e571783129505873bd8b2919`. No application or deployment changes.
- The owner confirmed the move to Approved. Board status verified. The issue, item and approval evidence are retained in the private engineering record.
- Approved scope covers replacing comment approval with owner board approval in AGENTS.md, the feature request template and slice instructions. Preserve all other engineering standards and historical records.
- Before this change the root instructions required a comment. After this change, verified owner approval permits only the approved scope. Carry evidence forward when work begins.

## Decision checks

| Situation | Required behavior |
|---|---|
| Owner moved the issue to Approved with no comment and an outdated label | Proceed with the approved slice |
| Awaiting approval with only a label or a comment | Pause |
| In Progress with recorded approval and unchanged scope | Continue |
| Scope changed after approval | Pause for fresh owner approval |
| Approval evidence is unavailable | Pause and ask for clarification |

These are instruction checks. No automatic GitHub enforcement was added.
