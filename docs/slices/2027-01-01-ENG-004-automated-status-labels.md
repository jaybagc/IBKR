# ENG-004 — Automated status labels

January 1, 2027 Pacific.

[Issue #8](https://github.com/jaybagc/MarketPhysicsCore/issues/8), Cloudpulse-Innovations/1 item `PVTI_lADOFmcOLc4BxsUEzhXPUGc`, was verified Approved with `owner:jay` and `status:approved`. The approved and requested scope is Slice 1.

## Affected repositories

- jaybagc/agentic_harness
- jaybagc/vol_surface_publisher
- jaybagc/MarketPhysicsPublisher
- jaybagc/MarketManifoldPhysics
- jaybagc/MarketPhysicsCore
- jaybagc/marketdiscovery-agents
- jaybagc/agentic_vol_regime_app
- jaybagc/marketdiscovery-launch
- jaybagc/IBKR

## Requested change

Remove the manual status-label maintenance requirement that interrupted issue #5 after its board lane and ownership were verified. Apply the same rule across all Agentic Product Factory repositories.

## Slice 1 — Leave status-label synchronization to automation

- Update the active ENG-004 in root AGENTS.md across all nine repositories, the shared Engineering Operating Model, and any conflicting feature request template wording. Remove manual status-label synchronization and read-back from pickup and handoffs. Codex verifies the required board lane and ownership label and leaves status-label changes to the existing synchronization automation.
- Clarify that missing, stale or concurrently changed status labels do not block a handoff whose required board lane and ownership label have been verified.

## Acceptance checks

- Verify the published instructions agree across all nine default branches and the shared Operating Model.
- Verify that pickup can proceed after confirming In Progress and owner:codex when automation changes status:approved to status:in-progress, or when the status label is stale or absent.
- Verify that a wrong or unreadable lane or owner still blocks the handoff.

## Implementation and checks

- Implemented January 1, 2027 Pacific in IBKR, default branch `master`. [Baseline](https://github.com/jaybagc/IBKR/commit/2334e550f2c1612d2e2fbfcb2852fbcfe5f5fd77).
- Pickup read-back verified In Progress and `owner:codex`. The existing automation changed `status:approved` to `status:in-progress` during pickup.
- Updated AGENTS.md. The feature request template already states that approval does not require a label change.
- Reviewed the instructions for verified lane and owner with a synchronized, stale, absent, or concurrently updated status label. Each permits pickup. An incorrect or unreadable lane or owner still blocks pickup.
- Checked the documentation diff. Runtime tests and preview and production deployments do not apply. Published commit links are recorded on issue #8.
