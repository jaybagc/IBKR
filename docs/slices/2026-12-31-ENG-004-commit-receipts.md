# ENG-004 — Commit receipts

Started and implemented 2026-12-31 Pacific. Preview and production deployment do not apply.

## Approval and scope

[Issue #14, Slice 1](https://github.com/jaybagc/agentic_harness/issues/14) was observed in **Approved** on Cloudpulse project `Cloudpulse-Innovations/1`, item `PVTI_lADOFmcOLc4BxsUEzhWz3mM`, at 2026-12-31T11:55:04.707Z. The full approved list and Jay's requested subset each contained Slice 1 only. The pickup read-back showed **In Progress** and `owner:codex`.

### Slice 1 — Require commit receipts on GitHub issues across all nine repositories

- Add the following rule to ENG-004 and the root AGENTS.md startup instructions of all nine repositories: Whenever Codex commits and successfully pushes changes for an approved numbered slice, post a comment on that slice's originating GitHub issue identifying the slice number and linking directly to each commit pushed for that slice. For a multi-repository slice, identify each repository and link its relevant commits on the same originating issue. Post subsequent commit receipts as additional changes are pushed. Do not wait for deployment or acceptance. A sample comment is:

  **Slice 2 — Commit receipt**
  - `owner/repository`: [`<commit SHA>`](https://github.com/owner/repository/commit/<full-sha>) — <brief change summary>

- Verify that the comment is posted to the correct issue and that the linked commits exist on GitHub. If the commit is local-only or the comment cannot be posted or verified, explicitly report the missing receipt; never fabricate a link or claim the receipt is recorded. Avoid reposting identical receipts on retries.
- Follow the existing ENG-004 issue lifecycle and ownership handoffs, including moving this issue to In Progress and changing its owner label to owner:codex at pickup. The new commit-receipt comment is implementation evidence, not approval. Preserve the existing engineering standards and dated slice records outside this amendment.
- Commit the documentation amendment to the verified default branches of agentic_harness, vol_surface_publisher, MarketPhysicsPublisher, MarketManifoldPhysics, MarketPhysicsCore, marketdiscovery-agents, agentic_vol_regime_app, marketdiscovery-launch and IBKR. Verify all nine published root AGENTS.md files and applicable ENG-004 standards contain the rule, preserving other content. Record dated verification and use the new rule on this originating issue for the nine commits.

## Implementation and verification

- Updated both the startup instructions and the active ENG-004 standard in `AGENTS.md`, added this record, and linked it from the slice index.
- Default branch `master` matched GitHub's repository setting and remote HEAD. [Baseline commit](https://github.com/jaybagc/IBKR/commit/abc2b5cbf0c5e5cde542572e5a53fc1ec1853e81).
- Checked that the baseline lacked the receipt rule and that removing the inserted text yields the original `AGENTS.md` and slice index byte for byte. Checked the commit touches only the three documentation files above. Runtime tests do not apply to this policy amendment.
- The [originating issue](https://github.com/jaybagc/agentic_harness/issues/14) is the publication record for dated default-branch verification and direct links to the nine implementation commits.
