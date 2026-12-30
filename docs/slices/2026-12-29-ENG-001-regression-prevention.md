# ENG-001 — Regression prevention

Started and adopted on 2026-12-29 Pacific. Documentation only. Preview and production deployments do not apply.

## Goal

Make preservation of existing behavior an explicit part of each change. A fix can pass its own acceptance check while breaking an adjacent workflow.

## Implementation

Added [regression prevention](../../AGENTS.md#regression-prevention) to the root instructions and extended the [slice template](./README.md#record-template) with baseline and verification evidence. This establishes a review practice. Automated enforcement depends on each repository’s tests and CI.

Branch `master` · [Prior revision](https://github.com/jaybagc/IBKR/commit/05c711e26236adefde655835de43fafe3d9dd9f5) · [Find the ENG-001 commit](https://github.com/jaybagc/IBKR/commits/master/?query=ENG-001)

## Review

Checked that the existing guidance and indexed history are preserved, the template requests regression evidence and the index links to this record. No executable files changed. Runtime tests do not apply.
