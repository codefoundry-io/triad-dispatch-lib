# Review instructions, memory and native inheritance

Owner direction, 2027-01-01: verify [issue 39](https://github.com/codefoundry-io/triad-dispatch-lib/issues/39), distinguish
exec autoload from native inheritance, update the canonical specification and implement the Codex host skill.
Use the latest stable version; do not implement compatibility fallbacks for older CLIs. This authorizes source work,
not a new release, workstation configuration change or global memory edit.

## Basis and fact check

Remote library main was fetched at `01d9a62`; Codex host main at `a62e4a5`.
Installed Codex and the current non-prerelease GitHub release were both **0.180.0**.
No Codex update was necessary at this check. The table separates documented/source behavior from issue-author captures.

| Claim | Assessment and evidence |
| --- | --- |
| Codex exec can omit memory reads | Confirmed by installed help and [upstream implementation/tests](https://github.com/openai/codex/pull/68947). `--no-read-memories` applies to a new local exec prompt/review; managed requirements that force memory reads reject the override. It is not a resume/fork or native-child flag. Memory generation is a separate setting. |
| Project limit zero omits all AGENTS instructions | False as a blanket claim. [Project loader](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/agents_md.rs) applies the limit to project files; [Codex-home provider](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/codex-home/src/instructions/mod.rs) separately loads global instructions. Empty override files do not disable fallback. |
| Native fresh conversation means no instructions | False. [Thread manager](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/thread_manager.rs) returns inherited instructions for a non-root agent; [instruction manager](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/agents_md_manager.rs) carries user/thread instructions without the root user provider. [Child config](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/agent/child_config.rs) carries base/developer instructions. Not rereading global AGENTS is different from not receiving its instructions. |
| Native memory has no available control | Too broad. [Custom agent documentation](https://learn.chatgpt.com/docs/agent-configuration/subagents#custom-agent-file-schema) supports `features.memories=false`; [feature mapping](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/features/src/lib.rs) maps `MemoryTool` to `memories`. Role configuration, current tool-catalog exposure and actual injected context are separate observations. This does not erase inherited instructions or memory already copied into them. |
| `--ignore-user-config` or `--ephemeral` establishes isolation | False: these respectively omit user config and session persistence. Neither asserts instruction or memory absence. See [exec documentation](https://learn.chatgpt.com/docs/non-interactive-mode) and [memory controls](https://learn.chatgpt.com/docs/customization/memories). |
| Claude `omitClaudeMd` applies to B's `--agent` call | False. [Subagent documentation](https://code.claude.com/docs/en/sub-agents) scopes it to actual subagents and says it is ignored for a main session started with `--agent`. Managed policy and later directory rules are separate. |
| Claude has supported call-scoped omission controls | The [environment reference](https://code.claude.com/docs/en/env-vars) documents `CLAUDE_CODE_DISABLE_CLAUDE_MDS=1` for instruction/auto-memory file loading and `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` for auto-memory generation/loading. Effective provider context remains unverified. |
| Claude safe mode is interchangeable with those controls | No. [CLI reference](https://code.claude.com/docs/en/cli-reference#cli-flags) disables additional customization including custom agents, MCP, plugins and hooks. Installed 2.1.358 help confirms the flag. B does not need this broader switch for this change. |
| Reported token reductions prove verdict quality improves | Unproven. The issue's token counts, native-Claude memory-index observation and residual decomposition are author-reported captures, not independently reproduced here. Verdict impact was not measured. |
| AGY memory omission is impossible, or lack of it invalidates every review | Unproven. The issue reports no discovered flag and a quota-blocked measurement. Record an uncontrolled/unknown limit; do not invent a control or automatic failed verdict. |

Claude installation was 2.1.358. Anthropic's npm metadata called it `latest`, while the delayed `stable` channel was
2.1.352; [installation documentation](https://code.claude.com/docs/en/setup) distinguishes those channels. Do not call
the issue's installed build a separately verified stable-channel build. No downgrade or global update was performed.

## Chosen implementation and alternatives

R-PROMPT/C87 use one explicitly supplied instruction block bound by the existing round digest. B transports it through
the existing v2 renderer as a JSON string, preserving decoded UTF-8/CRLF and avoiding delimiter ambiguity. Existing
role-specific tool and output instructions remain different. B labels the block as owner guidance outside the
untrusted data fence, using its existing host framing. The shared renderer, schemas and vendored payloads remain
unchanged. Automatic harvesting of home instructions would also harvest private/history material and is excluded.

B's optional native role selection requires the current spawn catalog and verified `features.memories=false` role
configuration. It records the requested control, not a proof of the effective loaded context. Without an exposed role,
B records the uncontrolled limit and keeps the native leg. An explicit unavailable/malformed selection refuses before
launch. Global configuration is not changed and native is never silently replaced by exec.
Before every native launch, including resumed or retried work, the leader rechecks current exposure/configuration
against the bound selection. Drift holds dispatch; changed controls require a new basis.

In [B's source candidate](https://github.com/codefoundry-io/triad-codex-dispatch/pull/53) at `542c03f`, Claude
preflight and v2 structured calls request the two switches only for the child, including calls with `--agent`.
The tests check argument and environment handling. They do not establish account access or effective loaded context.
Legacy/raw calls keep their existing behavior. AGY/Gemini retain recorded unknown context limits. The shipped Codex host
has no exec reviewer route; the exec guidance belongs to hosts that actually invoke exec.

## Host handoff and verification boundaries

- A/Claude: issue 39 reports native `omitClaudeMd`, exec `--no-read-memories` and instruction insertion work. These are
  host-attributed, not a fresh source/behavior certification here. Confirm actual subagent versus main `--agent` semantics,
  current CLI channel, common instruction bytes, later file discovery and residual context on A's own routes.
- B/Codex at `542c03f` passed 23 focused tests and four skill validators. The dedicated executor's macOS run
  passed 2,994 tests with five skips. The role scenario used a simulated catalog. Formal review, effective memory
  isolation, token savings and deployment remain unverified.
- AGY: verify any supported per-call memory/rules control against current official interfaces and record actual limits;
  retain the route if no control is available. No cross-host code or global settings are changed by this handoff.

The issue's author measurements do not replace this work's tests. Source checks do not prove service context, native
profile activation, distribution, installation, merge or publication. Cross-host review/adoption remains asynchronous
and is not reported as complete.

The cost preference for Haiku or Luna applies to exploratory tests, including token measurements.
Implementation, dedicated skill verification and formal review follow the owning project's existing rules.
Test actors do not select production reviewers or replace a required review. The earlier Luna checks on
PR #40 did not complete the library's formal review.
