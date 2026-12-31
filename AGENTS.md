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

## ENG-004 — Approved scope only

- Before implementation, find or open a GitHub feature request for each distinct change. Use the [issue template](.github/ISSUE_TEMPLATE/feature-request.md). Include the affected repositories and short, specific bullets for the requested behavior and matching acceptance checks.
- If anything is ambiguous, ask. Do not add requirements, omit requested behavior or turn suggestions into tasks.
- The issue being in **Approved** on the owner’s shared GitHub project board is sufficient approval for its current scope. Do not check who moved the card or request proof of who moved it. This supersedes earlier ENG-004 identity and transition evidence requirements. No approval comment is required. Labels, comments, assignment and issue creation alone do not authorize work. Never approve on the owner’s behalf.
- Before editing, verify the project item, its board status and the approved issue bullets and numbered slices. Record the item, observed board status and approved scope in the dated slice before moving to In Progress. A recorded approval remains valid in In Progress for the same scope unless withdrawn. If approval cannot be verified, pause and ask for clarification. A scope change requires fresh board approval. Keep private board links and evidence in the owner’s private record.
- Before starting a slice, check the issue’s current project column. Only if the column is **Approved** and the issue has `status:awaiting-approval`, replace only that label with `status:approved`. Preserve every other label, including ownership. Read the issue back and verify the exact resulting label set before implementation. If the update or verification fails, pause and report the blocker.
- Otherwise leave all labels unchanged, including on repeat runs and in In Progress. Apply the existing approval rules above. Never move a card into Approved or use a label as proof of approval.
- Implement every approved bullet and preserve all other behavior. Do not include unrelated fixes, refactors, redesigns or new restrictions. If the scope changes, stop, update the issue and obtain fresh approval. Keep separate requests in separate issues.
- Follow existing regression and documentation standards. Record the issue and board approval evidence as described above. Reference the issue in the implementation commit or PR and report results against each approved bullet. Release permissions remain unchanged.
