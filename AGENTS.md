## Before any work on every run

- Read this entire file, including ENG-004 below, and all applicable repository instructions. Read `docs/slices/README.md` and the engineering standards indexed there, including ENG-001, ENG-004 and any applicable ENG-002 and ENG-003 visual standards. Repeat this on every run, including resumed work and retries. Do this before planning, editing, testing or deploying. If a required standard is missing or inaccessible, pause and identify it.
- Before implementation, read the GitHub issue, the requested numbered slice and its acceptance criteria. Verify board approval for the current scope as required by ENG-004. Work on that slice alone.
- Execute exactly what was approved. Do not improvise, make unapproved decisions, add or omit behavior, substitute a different workflow, or make incidental improvements. Preserve everything outside the approved scope. Report unrelated findings separately.
- If in doubt, pause the slice before acting. State the issue and slice number, the exact unclear or conflicting instruction, what remains blocked and the specific question the owner must answer. Wait for explicit clarification. Obtain fresh approval for any scope change. Never treat silence as permission.

# Repository guidance

## Regression prevention

Every slice must demonstrate the requested change and preservation of existing behavior outside the agreed scope.

1. Before editing, read related slice records. Identify affected users, callers and dependencies. Record a known-good revision, the behaviors to preserve and any intentional differences. For releases, compare against production and the last accepted preview where applicable. Use comparable inputs, settings and data cutoffs.
2. Reproduce defects before fixing them. Add a regression test that fails on the affected version and passes after the fix where practical. Otherwise document a repeatable manual check and the reason automation is impractical.
3. Run focused tests and relevant integration or end-to-end checks. Test behavior directly. For UI changes exercise interactions, motion, scrolling, accessibility and responsive layouts. For services check contracts, data accuracy, permissions, failure recovery and duplicate side effects as relevant. A static screenshot cannot verify motion. A successful build cannot verify a workflow.
4. Preserve existing safeguards and tests. Never disable features, weaken assertions or refresh expected results solely to make checks pass. If requirements conflict, surface the tradeoff before changing unrelated behavior.
5. Record evidence in the dated slice. Separate new failures, reproduced baseline failures and unverified checks. Fix regressions introduced by this change before declaring it ready. Do not promote a candidate with unresolved regressions or unverified critical paths. Follow existing release permissions and rollback procedures.

When initializing a new repository, carry forward this section and the dated slice convention.

## Dated implementation slices

For each implementation slice, check docs/slices/README.md for related work. Create or update a dated Markdown record in docs/slices/ and link it from that index. Use YYYY-MM-DD-ID-short-title.md with the Pacific start date. Record the goal, requirements, decisions, affected paths, actual implementation date, commit or PR links, tests, limitations and separate preview and production dates when applicable. Keep planned work distinct from verified outcomes. Preserve older records. Update the record with the change and include it in authorized commits and pushes. Never include secrets, private data or raw chat transcripts. In new repositories establish this convention in AGENTS.md on the first slice.

## ENG-004 — Issue lifecycle and approved scope

- Open or find a GitHub feature request for each distinct change using the [issue template](.github/ISSUE_TEMPLATE/feature-request.md). Name the affected repositories and record the numbered scope and acceptance checks. Clarify ambiguity before acting. Implement every approved bullet and preserve unrelated behavior.
- **Awaiting approval → Approved.** Jay reviews the numbered slice, requests revisions or moves the issue to Approved on the [Agentic Product Factory board](https://github.com/users/jaybagc/projects/1/views/1), personal project `jaybagc/1`. Keep `owner:jay` during review. The lane is sufficient approval of the current scope. Labels, comments and assignments cannot authorize work. No approval comment or mover identity check is required.
- **Approved → In Progress.** Pick up a specific issue and numbered slice only when Jay explicitly requests it. Verify the board item and Approved lane, then record the item, observed lane and exact approved scope in the dated slice. Apply this repository’s status-label rule below while the card is Approved. Move the card to In Progress and replace `owner:jay` with `owner:codex` while preserving unrelated labels. Read back the lane and owner before implementation. If a write or verification fails, report the actual state and pause. Resume an unchanged recorded slice in In Progress with verified ownership unless approval was withdrawn. No fresh approval is required for that resume.
- **In Progress or Preview → Awaiting approval.** Pause on changed scope or an additional slice. The assistant preparing the change moves the card to Awaiting approval, sets `owner:jay` and verifies both before appending the next numbered slice. Keep prior scope and evidence. Leave revisions in review until Jay moves the card to Approved and explicitly requests pickup again.
- **In Progress → Preview.** Move the card only after the complete approved change has been deployed to the test environment and verified there. Record the deployment and verification evidence. A build or partial deployment does not qualify.
- **Preview → production verification → Accepted.** Deploy to production only after preview testing and Jay’s explicit production request. Keep the card in Preview during production verification. Jay moves the issue to Accepted after successful verification. Changes return to Awaiting approval.
- **Accepted → Released.** Move only issues that have spent a full uninterrupted week in Accepted without requiring changes, and only during weekly review. Restart the interval after rework and renewed acceptance. Do not release or close issues automatically.
- Keep ownership unchanged outside the specified handoffs. The project lane, ownership label and status labels serve separate purposes. While the verified project lane is Approved, replace an existing `status:awaiting-approval` with `status:approved` and verify that only those status labels changed. Otherwise leave status labels alone. If the status-label write or read-back fails, report the actual state and pause. This preserves the existing status-label mechanism without changing the #7 pilot.
- Follow the regression and slice documentation standards. Reference the issue in the commit or PR and report results against each approved bullet.
