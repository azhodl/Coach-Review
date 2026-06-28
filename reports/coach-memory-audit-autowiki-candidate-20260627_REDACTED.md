---
title: Coach Memory Audit and AutoWiki Candidate Extracts — 2026-06-27
owner_agent: coach
domain: infra
sensitivity: internal
review_state: candidate
tags:
  - coach
  - memory
  - autowiki
  - openclaw
  - memory-v2
source: Coach persistent memory audit requested by Peter on 2026-06-27
canonical_path_intent: knowledge/wiki/coach-operational-memory.md
---

# Coach Memory Audit and AutoWiki Candidate Extracts — 2026-06-27

## Purpose

Peter asked Coach to audit persistent Coach memory, clean it up, and move lower-priority durable system knowledge into AutoWiki candidate intake. This file preserves details that are useful as system knowledge but too verbose or stale for always-injected Coach memory.

## Durable knowledge extracted from Coach memory

### AutoWiki induction policy

Agent requests such as “add this to AutoWiki” mean: create an inbox candidate for Coach induction. A submission is not canonical AutoWiki until Coach promotes it, updates index/log surfaces, ingests it into the DB, and verifies DB/embedding readback.

Peter prefers actual AutoWiki candidate induction/review on a daily or twice-daily cadence. Fast 15-minute checks are appropriate for inbox routing and placement guards, not for automatic promotion.

### Hermes cron/watchdog conventions

Hermes script-only cron jobs should use wrappers under `~/.hermes/scripts/` and pass relative script filenames. Healthy watchdogs should run local/no_agent and emit zero stdout when no alert is needed.

OpenClaw default agent heartbeat cadence is disabled in `.openclaw/openclaw.json`; operational liveness should use silent watchdogs rather than user-facing `HEARTBEAT_OK` messages.

### Memory V2 review and GitHub health canaries

The Memory V2 Opus review gate needs to stay within Hermes script-only scheduler limits. Heavy MCG suites belong in builder evidence; Opus review gates should run focused smoke tests and use an inner Claude timeout shorter than the scheduler ceiling so slow/unavailable Opus yields a bounded failure artifact instead of a scheduler timeout.

Memory V2 GitHub-health canaries should use approved scoped `mcg_github_readonly` / `MCG_GH_TOKEN` credential paths rather than ambient `gh` auth. Token material must be redacted. A scoped read token may pass `gh repo view` while `git push` still returns 403; treat that as a write-path credential blocker, not a canary failure.

### Claude Code / project memory conventions

Claude Code `~/.claude/projects/*/memory/*.md` files are local tool state, not OpenClaw canonical memory. Classify and migrate durable knowledge through Memory V2, GitHub, or AutoWiki before treating it as canonical.

Claude Code sessions for Oracle review/build work should run from clean repo worktrees or temporary directories, not the live OpenClaw agent workspace cwd, unless project-local Claude memory is intentionally desired.

### Runtime and workspace organization

`[LOCAL_HOME]/ai` is the canonical visible namespace. `.openclaw` and `.hermes` are live backend homes. Non-Apple clutter under `[LOCAL_HOME]` should be archived under `ai/archives/coaches-hoarding-junk-drawer/` or another approved archive namespace.

### Oracle runtime note

The incumbent active-trader LaunchAgent `io.hal.oracle-active-trader` was intentionally retired via `.retired-20260611-path-a`. Current paper trading architecture uses Oracle2 as the sole trader with market-watch/data-refresh/risk-guard/protection loops loaded.

### Local model and self-improvement notes

Fable was removed, but goal→loop→self-check workflow patterns remain useful for Claude/Opus/Codex/Grok/OpenCode. Grok Build runs from Peter’s MacBook; runtime claims require Coach verification. Peter has a 128GB Mac Studio available for local model tests.

Self-improvement design should be built around offline evaluation, failure capture, critic review, and regression gates for the local/agent stack. Do not implement live model self-modification. Fine-tune data should come only from human-reviewed successes and failures.

### GitHub account note

AZHODL is a GitHub user account, not an organization. The `blinc-coach` GitHub App can manage existing repos but cannot create new user repos; Peter must create empty repos or provide a repo-capable PAT when new user repos are needed.

## Review recommendation

Promote the stable policy/procedure sections into a canonical AutoWiki page such as `coach-operational-memory.md`, then keep Coach’s injected memory limited to compact reminders and Peter preferences.
