# Redaction Policy

This snapshot is public. The generator applied conservative redaction before publication.

## Redacted / generalized

- Local home paths are replaced with `[LOCAL_HOME]`.
- Temporary paths: `/tmp` and `/private/tmp` → `[TMP]`
- Phone numbers → `[REDACTED_PHONE]`
- Email addresses → `[REDACTED_EMAIL]` except `openclaw.local` placeholders
- Private/Tailscale IPv4 addresses → `[REDACTED_PRIVATE_IP]`
- Token/API/secret/password/private-key-like values → `[REDACTED]` or `[REDACTED_TOKEN]`

## Not intentionally redacted

- Public GitHub repo names and issue/PR references.
- Agent names and high-level responsibilities.
- Peter/Blinc identity because the audit request explicitly concerns Peter's private AI operating system for Blinc Services.

## Important

Absence of a redaction marker is not proof a value is safe in live runtime. This repo is a review snapshot only, not deployable configuration.
