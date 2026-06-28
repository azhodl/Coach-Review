# Coach Memory

## 2026-06-27 — Hal/Ornith S128 timeout mitigation
- Evidence: OpenClaw main Hal session `27028105-c1ed-4c06-83c7-cc1d6240f38d` on `studio128-ornith5/default_model` timed out at exactly 15 minutes (`request timed out`) during a large PR/research task.
- Fix applied: `[LOCAL_HOME]/.openclaw/openclaw.json` now has `agents.defaults.timeoutSeconds=1800` and `models.providers.studio128-ornith5.timeoutSeconds=1800`; backup at `[LOCAL_HOME]/.openclaw/openclaw.json.coach-timeoutfix-20260627T152946.bak`.
- S128 cleanup: killed stale duplicate Qwen3-Coder server PID 70461 on port 8017; retained active PID 70669, Ornith PID 50378 on 8035, Qwen27 alias PID 47210 on 8027.
- Verification: `openclaw config validate` passed; `openclaw gateway restart` sent; canary `openclaw agent --model studio128-ornith5/default_model` returned `ORNITH_TIMEOUT_CANARY_OK` in 8209ms; gateway health OK/event loop not degraded.
