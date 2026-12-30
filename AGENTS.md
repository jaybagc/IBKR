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
