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
The tests cover argument and environment handling. The later publication evidence below leaves account access and effective
loaded context unverified.
Legacy/raw calls keep their existing behavior. AGY/Gemini retain recorded unknown context limits. The shipped Codex host
has no exec reviewer route; the exec guidance belongs to hosts that actually invoke exec.

## Issue disposition and host evidence

Issue #39 is resolved for the fact check, canonical specification and Codex
implementation. C87 and [DL-186](../authoring/shared-dev-log.md#rows) record
the evidence by host.

- A/Claude's [PR #42](https://github.com/codefoundry-io/triad-dispatch-lib/pull/42)
  reports partial macOS evidence for a common bound input, retry, exec
  `--no-read-memories` and a live Claude subagent with `omitClaudeMd`. Its
  fixtures exercise Unicode, delimiters, CRLF and final LF. The report records
  that text-mode reads had normalized CRLF and that a running Claude Code session
  picked up an edited agent definition on its next turn. It supplies no
  corresponding host revision or Ubuntu, AGY, plugin preset or verdict-impact
  verification.
- A's [PR #43](https://github.com/codefoundry-io/triad-dispatch-lib/pull/43)
  and DL-188 record two additional limits. Gemini CLI's `-p` path can rewrite
  an eligible `@` token (an `@` followed by any run of characters outside the
  CLI's delimiter set, a second `@` included) to a matching file path and append
  the file's content.
  This was checked in source only. In one Claude Code 2.1.358 subagent run,
  instruction files from the reviewed tree and the enclosing checkout arrived
  on file reads despite `omitClaudeMd`. The option concerns startup context.
  DL-188 also records A's pre-dispatch refusal for installations missing required
  controls. It was open when #43 was written: the host documented its version
  floors and updates, and the dispatch-time error of an unsupported CLI does not
  satisfy the preflight rule. Triad `9d6dec5c` adds it: `prepare` refuses an outdated
  Codex or running Claude Code before the round exists. Host A released it in
  0.2.2032. Its recheck of the bound role before a native launch is the leader's:
  the launch check prints what to confirm. A role the session does not expose
  is not refused at `prepare` (open on A, DL-188).
- [B/Codex PR #53](https://github.com/codefoundry-io/triad-codex-dispatch/pull/53)
  at `b5d2a9f` passed 2,997 tests with five skips, 101 focused tests and four
  validators. The owner-approved two-person gate with Claude Fable at `xhigh`
  and Astra at `high` agreed on the joint library #40/#41 and Codex #53 scope.
  [Codex 0.2.568](https://github.com/codefoundry-io/triad-codex-dispatch/releases/tag/v0.2.568)
  was published at `ba3a79df0f2cd7e147349a33cbc3cc08927f3780`. Its
  [post-merge CI](https://github.com/codefoundry-io/triad-codex-dispatch/actions/runs/53142782711)
  passed. All 402 distributed files and 27 adopted hashes were verified.
  The tests used a simulated role catalog. Actual native role activation,
  effective provider context, token savings and installation remain unverified.
- AGY memory and instruction controls remain unverified. Record supported
  per-call controls and remaining route limits when evidence becomes available.
  Retain the route when no control is available.
- Follow-up, 2027-01-02: host A measured what an agy 1.6.7 review dispatch receives (DL-190). Rule files and a
  skills list arrive, no memory was observed, and the one control found, `inheritCustomizations: false` in the
  agent definition, also turns off workspace hooks. The route is retained; adopting the control is an owner choice.

No library release accompanies these records. The initial B source candidate
at `542c03f` had 23 focused cases and 2,994 passes with five skips; the later
exact-head evidence above supersedes it.

The cost preference for Haiku or Luna applies to exploratory tests, including token measurements.
Implementation, dedicated skill verification and formal review follow the owning project's existing rules.
Test actors do not select production reviewers or replace a required review. The earlier Luna checks on
PR #40 did not complete the library's formal review.
