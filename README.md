# Hermes Coach Core Review Snapshot — 2026

This public repository is a **sanitized review snapshot** for a Coach core-files audit requested by Peter Egyed.

## Purpose

Review Coach's identity, operating rules, memory surface, source-of-truth contracts, and recent audit/decision artifacts for coherence and quality.

This is **not** the live runtime and should not be treated as deployable configuration.

## What is included

- `core/coach-root/` — Coach front-door/root files currently exposed under the local AI namespace.
- `core/coach-memory/` — Coach memory/state notes selected for review.
- `core/hermes-memory/` — sanitized Hermes persistent-memory exports relevant to Coach behavior.
- `system/openclaw-workspace-AGENTS_REDACTED.md` — sanitized shared agent coordination file for system context.
- `reports/` — selected recent Coach/coherence audit outputs.
- `MANIFEST.json` — file list, original source path with local home redacted, and redacted-content hashes.
- `REDACTION_POLICY.md` — what was removed or generalized before publishing.

## Security boundary

This snapshot was generated for public review. It must not contain live secrets, credentials, API keys, broker/customer private data, raw production configs, private IPs, phone numbers, or unredacted local filesystem paths.

Known deliberate redactions:

- `[LOCAL_HOME]` replaces the local user home path.
- `[TMP]` replaces temporary paths.
- `[REDACTED_PHONE]`, `[REDACTED_EMAIL]`, `[REDACTED_PRIVATE_IP]`, `[REDACTED_TOKEN]`, and related markers replace sensitive values.

## Audit questions

Please audit for:

1. Strengths and weaknesses in Coach identity and role boundaries.
2. Conflicts between Coach, Hal, Oracle, Scout, Hermes, and OpenClaw responsibilities.
3. Missing or outdated safety rules.
4. Memory bloat, stale state, or unclear source-of-truth hierarchy.
5. Specific recommendations per file.
6. Revised versions where appropriate.
7. Overall coherence and quality assessment.

Generated: 2026-06-27T18:54:56-07:00
