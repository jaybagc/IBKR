# ENG-004 — Preview review handoff

Started and implemented 2026-12-31 Pacific. Preview and production deployment do not apply to this documentation change.

## Approval and scope

[Issue #16, Slice 1](https://github.com/jaybagc/agentic_harness/issues/16) was observed in **Approved** on Cloudpulse project Cloudpulse-Innovations/1, item PVTI_lADOFmcOLc4BxsUEzhW0L80, at 2026-12-31T12:12:31.452Z. Slice 1 was the full approved list and the requested subset. The pickup read-back showed **In Progress** and **owner:codex**.

### Slice 1 — Decouple GitHub Preview from deployment environments

- Define the GitHub Preview lane as completed implementation ready for Jay's review, independent of whether a preview deployment environment exists. When Codex completes the ticket and has posted its verified commit receipt(s), move the ticket from In Progress to Preview, replace owner:codex with owner:jay, and verify both. Posting a receipt for an intermediate or incomplete slice does not trigger the handoff.
- Remove the requirement for a test-environment deployment as a prerequisite to the GitHub Preview lane. Jay can review and accept completed non-deployment work directly from Preview; where deployment is applicable, the existing environment-specific release and verification requirements still apply.
- Update the Operating Model, ENG-004 and root AGENTS.md across all nine repositories, replacing contradictory Preview-lane definitions. Verify the same handoff rule on all nine default branches.

Affected repositories: agentic_harness, vol_surface_publisher, MarketPhysicsPublisher, MarketManifoldPhysics, MarketPhysicsCore, marketdiscovery-agents, agentic_vol_regime_app, marketdiscovery-launch, IBKR.

## Implementation and verification

- Updated the startup instructions and active ENG-004 standard in AGENTS.md. The shared [Operating Model](https://github.com/jaybagc/agentic_harness/blob/main/docs/AGENTIC_PRODUCT_FACTORY_OPERATING_MODEL.md) is maintained in agentic_harness.
- Default branch **master** matched GitHub's repository setting and remote HEAD. [Baseline](https://github.com/jaybagc/IBKR/commit/e1ab6559c255c6e6893aae633bc845b8166c0bd2).
- Checked the documentation for four cases. Completed work with verified receipts is ready for Jay in Preview. An intermediate receipt leaves the ticket in progress. Work without deployment can be accepted after Jay's review. Work with deployments retains the existing preview testing, production authorization and verification requirements.
- Checked the exact changed paths and preserved existing numbered slice records and commit-receipt requirements. Runtime tests do not apply. The [originating issue](https://github.com/jaybagc/agentic_harness/issues/16) records published commit receipts and the review handoff.
