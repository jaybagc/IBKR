# Implementation slices

Search by ID, date, feature or file. Dates use America/Los_Angeles. The filename keeps the date work started. Each record tracks when code landed and where it shipped.

## Index

- 2027-01-01 [ENG-004 · Automated status labels](./2027-01-01-ENG-004-automated-status-labels.md)

- 2026-12-31 [ENG-004 · Change-only slice authoring](./2026-12-31-ENG-004-change-only-slice-authoring.md)
- 2026-12-31 [ENG-004 · Preview review handoff](./2026-12-31-ENG-004-preview-review-handoff.md)
- 2026-12-31 [ENG-004 · Commit receipts](./2026-12-31-ENG-004-commit-receipts.md)

- 2026-12-30 [ENG-004 · Multi-slice approval](./2026-12-30-ENG-004-multi-slice-approval.md)
- 2026-12-30 [ENG-004 · Cloudpulse board cutover](./2026-12-30-ENG-004-cloudpulse-cutover.md)
- 2026-12-30 [ENG-004 · Issue lifecycle](./2026-12-30-ENG-004-issue-lifecycle.md)
- 2026-12-30 [ENG-004 · Board status only](./2026-12-30-ENG-004-board-status-only.md)
- 2026-12-30 [ENG-004 · Approval label sync](./2026-12-30-ENG-004-approval-label-sync.md)
- 2026-12-30 [ENG-004 · Board approval](./2026-12-30-ENG-004-board-approval.md)
- 2026-12-29 [ENG-004 · Approved scope only](./2026-12-29-ENG-004-approved-scope.md)
- 2026-12-29 [ENG-001 · Regression prevention](./2026-12-29-ENG-001-regression-prevention.md)

## How to record a change

For each implementation slice, check docs/slices/README.md for related work. Create or update a dated Markdown record in docs/slices/ and link it from that index. Use YYYY-MM-DD-ID-short-title.md with the Pacific start date. Record the goal, requirements, decisions, affected paths, actual implementation date, commit or PR links, tests, limitations and separate preview and production dates when applicable. Keep planned work distinct from verified outcomes. Preserve older records. Update the record with the change and include it in authorized commits and pushes. Never include secrets, private data or raw chat transcripts. In new repositories establish this convention in AGENTS.md on the first slice.

Use a stable ID in the record, commit subject and PR. For changes spanning repositories, link the related records when visibility permits. Follow repository file allowlists and review each new path. If the code and record share a commit, use the ID to locate it in Git history and add the permalink at the next status update. Record deployments separately from merges.

## Record template

- ENG-004 — Issue, project item, observed board status (no mover identity check), approved bullets and numbered slices (keep private evidence in the owner’s private record)
- ID and title
- Started, implemented, preview, production (date each independently, use pending or unknown where appropriate)
- Problem and intended behavior
- Decisions, scope and affected files
- Branch, implementation commits or PR, related slices
- Baseline revision, behaviors to preserve and approved differences
- Regression checks with before and after evidence, known failures and unverified paths
- Acceptance checks, actual results, gaps and rollback if deployed
- Dated updates and next action
