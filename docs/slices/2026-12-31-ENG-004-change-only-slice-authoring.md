# ENG-004 — Change-only slice authoring

Started and implemented 2026-12-31 Pacific. Preview and production deployments do not apply to this documentation change.

## Approval and scope

[Issue #15, Slice 1](https://github.com/jaybagc/agentic_harness/issues/15) was observed in **Approved** on Cloudpulse project Cloudpulse-Innovations/1, item PVTI_lADOFmcOLc4BxsUEzhWz-Yk, at 2026-12-31T12:22:16.694Z. Slice 1 was the full approved list and the requested subset. The pickup read-back showed **In Progress** and **owner:codex**.

### Slice 1 — Change-only slice authoring

- Update the Agentic Product Factory Engineering Operating Model, the applicable ENG-004 standard and root AGENTS.md across all nine repositories so that every slice author (ChatGPT or Codex) reads the current governing instructions before drafting or revising a slice.
- A slice must specify only the requested change and its change-specific acceptance criteria or dependencies. Do not repeat existing engineering standards, lifecycle requirements or generic safeguards. Include a deviation only when explicitly agreed by Jay; clarify any conflict rather than inventing an exception.
- Before submitting a slice for review, compare every bullet against Jay's request and the current governing instructions. Remove redundant or unrequested requirements; resolve contradictions with Jay before submitting the slice. Verify the rule in the published documents and all nine default-branch AGENTS.md files.

Affected repositories: agentic_harness, vol_surface_publisher, MarketPhysicsPublisher, MarketManifoldPhysics, MarketPhysicsCore, marketdiscovery-agents, agentic_vol_regime_app, marketdiscovery-launch, IBKR.

## Implementation and verification

- Added the authoring rule to the startup instructions and active ENG-004 standard in AGENTS.md. Updated the authoring workflow and issue outline in the shared [Operating Model](https://github.com/jaybagc/agentic_harness/blob/main/docs/AGENTIC_PRODUCT_FACTORY_OPERATING_MODEL.md).
- Default branch **master** matched GitHub's repository setting and remote HEAD. [Baseline](https://github.com/jaybagc/IBKR/commit/c118a1c889f11c25ba9076660a4d567c4acde063).
- Checked the wording against the approved cases. Drafting and revisions both begin by reading current instructions. A slice includes the requested change and its specific acceptance criteria or dependencies. Repeated safeguards and unrequested bullets are removed. Contradictions go to Jay before review, and deviations require his explicit agreement.
- Checked that removing the two additions from AGENTS.md reproduces the original bytes. Verified the commit changes only the intended documentation paths and preserves prior dated records. Runtime tests do not apply. The [originating issue](https://github.com/jaybagc/agentic_harness/issues/15) records the published commit receipts.
