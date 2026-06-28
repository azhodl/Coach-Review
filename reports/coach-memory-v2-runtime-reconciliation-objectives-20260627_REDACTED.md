# Coach Objectives — Memory V2 + Runtime/Main Reconciliation

Generated: 2026-06-27T10:44:39-0700 MST
Owner: Coach
Scope: Complete Memory V2 readiness and reconcile local/runtime codebase to GitHub main before any OSSL/self-improvement work.

## Ground rule

PR #365 / OSSL is idea-only. No production self-improvement, no live scaffold promotion, no autonomous prompt/tool/memory mutation until Memory V2 and runtime↔main reconciliation are complete and verified.

## Track A — Memory V2 objective list

### A1. Establish current truth
- Read GitHub main for `projects/openclaw-memory-v2/README.md`, open/closed Memory V2 issues, and recent merged PRs.
- Run current Memory V2 acceptance summary, phase gate, canaries, and status scripts from a clean checkout.
- Produce a concise pass/blocker matrix with command output paths and hashes.

### A2. Complete active memory promotion executor gate
- Verify or build the reviewed executor slice for active memory promotion.
- Required guarantees:
  - proposer != verifier separation;
  - provenance fields enforced;
  - content hash/readback proof;
  - DB row and embedding proof when promotion writes to AutoWiki/Postgres;
  - rollback path documented and tested;
  - self-approval denied;
  - secret/private-data scan before promotion.
- No live durable write path may be enabled without tests and Coach review.

### A3. Confirm runtime policy boundaries
- Live prompt injection remains default-off unless a reviewed policy explicitly enables it.
- Durable writes remain gated.
- Critical actions fail closed when GitHub/API/current-state truth is stale.
- Runtime policy script must report clear allowed/blocked decisions with evidence.

### A4. Verify all agent contracts are current
- Regenerate/verify Memory V2 contract blocks for Hal/main, Oracle, Scout, Coach.
- Confirm loaded/runtime core files match committed generated contract hashes or produce a mismatch report.
- Confirm retired principals remain retired; The Book is not an active memory overlay.

### A5. AutoWiki/graph readiness
- Verify canonical AutoWiki path, DB row/chunk/link coverage, active/reviewed node gating, and stale/debt metrics.
- Ensure fallback path is canonical and documented.
- Prevent agents from using retired `/memory/wiki` as active source.

### A6. Operational canaries and watchdogs
- Ensure Memory V2 builder/maintainer/graph canaries run cleanly and write bounded evidence artifacts.
- Ensure healthy unchanged runs are quiet; failures produce actionable output.
- Remove or archive noisy/stale evidence artifacts only through an approved cleanup plan.

### A7. Completion definition
Memory V2 can be called complete only when:
- clean checkout tests/canaries pass;
- promotion executor gate is implemented or explicitly scoped out with documented no-go;
- live injection/durable writes are policy-gated and fail closed;
- GitHub issues/PRs reflect the final status;
- Coach can reproduce verification from GitHub main without relying on dirty local runtime files.

## Track B — Runtime ↔ GitHub main reconciliation objective list

### B1. Establish inventory
- Snapshot current runtime checkout status at `[LOCAL_HOME]/.openclaw/workspace/SuperHal`.
- Current observed baseline: local HEAD `7823209`, origin/main `24f548a`, dirty/untracked count `222`.
- Classify dirty/untracked items into:
  - intentional source changes needing PR;
  - generated evidence/log/canary artifacts;
  - runtime/private/local-only state;
  - stale worktree debris;
  - secrets/credential-adjacent items that must never enter git.

### B2. Protect runtime first
- Do not reset, clean, delete, or overwrite the runtime checkout without Coach/Peter approval.
- Do not expose secrets.
- Do not restart OpenClaw or agents as part of reconciliation unless explicitly approved.

### B3. Build source-of-truth map
- Compare GitHub main against runtime files for AGENTS.md, Memory V2, Blinc SMS, Oracle2, scripts/tests, runbooks.
- Identify which runtime changes are newer than GitHub and which GitHub changes are missing locally.
- Produce a risk-ranked reconciliation plan.

### B4. PR plan
- For source changes that belong in GitHub, create isolated clean worktrees/branches and PRs.
- Keep runtime evidence/logs/state out of PRs unless they are intentionally bounded evidence artifacts.
- Use `~/.hermes/scripts/coach_gh.sh` for all GitHub writes.

### B5. Runtime cleanup plan
- Propose, but do not execute destructive cleanup, for stale worktrees, generated artifacts, and local-only state.
- Cleanup plan must include archive/keep/delete classification, size impact, and false-positive risks.

### B6. Verification
- After each PR or reconciliation slice, verify:
  - `git status` in clean worktree;
  - relevant tests pass;
  - GitHub readback confirms PR/issue state;
  - runtime checkout still operational.

### B7. Completion definition
Runtime↔main reconciliation is complete only when:
- GitHub main has all intended source-of-truth changes;
- runtime checkout is either clean or has a documented local-only dirty set;
- stale worktrees/evidence debris have an approved cleanup plan;
- Coach can explain exactly why any remaining local divergence exists.

## Builder loop protocol

Two Codex builder loops run every 20 minutes:

1. `memory-v2-builder-loop` works Track A only.
2. `runtime-main-reconciliation-builder-loop` works Track B only.

Each 20-minute run must:
- pick one small objective slice;
- inspect current state fresh;
- prefer clean worktrees over the dirty runtime checkout;
- avoid destructive runtime changes;
- write a short report under `[LOCAL_HOME]/.openclaw/workspace/reports/builder-loops/YYYYMMDD/`;
- include commands run, files touched, GitHub links if any, blockers, and recommended next slice.

Coach hourly review must:
- read the latest builder reports;
- verify claims with tools/readback;
- set next-hour objectives;
- update Peter in Telegram once per hour.
