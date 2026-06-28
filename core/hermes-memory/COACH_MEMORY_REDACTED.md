OpenClaw heartbeat cadence is disabled; use silent local watchdogs, not user-facing `HEARTBEAT_OK`.
§
Fable is removed; preserve goal→loop→self-check patterns. Peter has a 128GB Mac Studio for local model tests; verify runtime claims live.
§
Claude Code project memory is tool-local state; promote durable knowledge through Memory V2/GitHub/AutoWiki before treating it as canonical.
§
Hermes script-only cron jobs should use `~/.hermes/scripts/` wrappers; healthy watchdogs deliver local/no_agent and emit zero stdout.
§
Run Claude/Oracle review-build work from clean repo worktrees or temp dirs, not live agent workspace cwd, unless project-local memory is intentional.
§
Legacy Oracle active-trader LaunchAgent is retired; current paper trading architecture uses Oracle2 with market/risk/protection loops.
§
`[LOCAL_HOME]/ai` is canonical; `.openclaw`/`.hermes` are live backends; archive `[LOCAL_HOME]` clutter under approved `ai/archives/` paths.
§
Hermes default model/provider is `openai-codex` / `gpt-5.5` per Peter's request; canary-verify if sessions switch back to a local coder model.
§
Agents’ “add to AutoWiki” means inbox candidate only until Coach promotion/index/log/DB+embedding verification. Peter prefers daily or twice-daily induction review.
§
Memory V2 Opus review gate must stay within Hermes script-only timeout; heavy MCG suites belong in builder evidence, not the bounded Opus gate.
§
AZHODL is a GitHub user account, not an org; blinc-coach app cannot create new user repos.
§
Memory V2 GH-HEALTH canary uses scoped `mcg_github_readonly`/`MCG_GH_TOKEN`, not ambient `gh`; redact tokens. Push 403 is write-path blocker, not canary failure.