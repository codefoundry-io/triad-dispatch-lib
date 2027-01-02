# Changelog

## The control of each review route, by host — 2027-01-02 (not tagged)

- R-PROMPT names the control of two more routes and links a table of routes by host in the review-context decision
  record. Claude print mode: the two environment switches and what they leave (DL-192). agy print mode:
  `excludeDefaultComponents: true` in the agent definition; `inheritCustomizations: false` is not set where admission
  depends on a workspace hook, unless the definition names the hook file (DL-190). No schema or package change.
- DL-192: host A measured a Claude Code 2.1.358 print-mode main session in host B's call shape. With both switches no
  instruction file and no memory index arrive, also after a file read; `omitClaudeMd` is ignored by a main session. The
  output of the operator's SessionStart hooks, MCP server instructions and the skills list still arrive. A check
  suggested to host B.

## What an agy review dispatch receives, measured — 2027-01-02 (not tagged)

- DL-190: host A measured agy 1.6.7 in print mode. The user's global rule file, the `AGENTS.md` and `GEMINI.md` of the start
  folder and of the folders above it up to the repository root, always-on files under `.agents/rules/` and a list of the
  installed skills reach a read-only review dispatch; no memory of an earlier conversation was observed. No flag or settings
  key turns them off. `excludeDefaultComponents: true` in the agent definition removes them and keeps workspace hooks (host
  B's agy review agents set it, host A's do not yet); `inheritCustomizations: false` removes them and also turns off
  workspace hooks.
  Workspace agent definitions load in print mode, and one with the name of a global agent replaces it. C87's host A evidence
  names the row. No rule, schema or package change.
- DL-190, added the same day: host A's own two agent bodies with the line, run through its wrapper, were admitted and
  returned the schema's object with no rule file and no skills list, and the hook ran.
- DL-191: with the line, the answer of an agy call without a schema began with a line holding `{}` in 3 of 9 runs (the
  model ends by calling `finish` with an empty object). A call with a schema is not affected. A check suggested to host B.

## Host A refuses an outdated installation before dispatch — 2027-01-01 (not tagged)

- DL-188: host A's `prepare` now refuses, before the round exists, a Codex that does not list
  `--no-read-memories` in `codex exec --help` and a running Claude Code older than 2.1.271 (triad
  `9d6dec5c`; released in host A's 0.2.2032). The row records how A observes the running session's version, that it
  can differ from the installed `claude`, and that an unobserved version is warned about, not refused.
- DL-188 also records that Gemini CLI's `@` token is wider than a word (a second `@` included) and that
  host A now refuses an `@` in the common instructions of a round with a gemini-route entry. C87's host A
  evidence names the host commits and the Ubuntu 24.04 fixture runs. No rule, schema or package change.
- DL-188 also records how host A meets R-PROMPT's sentences on the bound role: `retry` and the claude
  launch check ask the installation again, and the check names the bound agent type and tells the leader
  what no command sees. Open on A: a role the session does not expose is found at the launch check, not
  refused at `prepare`. Recorded limit: a plugin update between `prepare` and a native launch.

## Specification report closeout — 2027-01-01 (not tagged)

- Resolve issue #39's fact-check, specification and Codex implementation scope.
  Codex PR #53 passed source checks and the owner-approved two-person joint review
  with library PRs #40/#41, and was published in
  [0.2.568](https://github.com/codefoundry-io/triad-codex-dispatch/releases/tag/v0.2.568).
  C87 and DL-186 retain Host A's attributed observations and the limits on live
  native role activation, effective provider context, token savings and installation.
- C84 records Host A's measured AGY 1.5.3 results and Codex PR #50's bounded
  implementation, shipped in 0.2.567 and 0.2.568. Live custom-profile packet-read
  coverage and capabilities on later AGY versions are unverified.
- Issue #5 closed as deferred. L1/L4/L6/L8/L9 stay with the hosts.
  No new library release accompanies these records.

## Two facts from host A's C87 merge gate — 2027-01-01 (not tagged)

- DL-188 records two facts for R-PROMPT's limits. Gemini CLI source shows that its `-p` path can rewrite an
  eligible `@` reference and append content after a successful matching file read. A common instruction block may
  arrive changed on that route even when bound blocks match across distinct per-leg prompts. Gemini was not run.
  In one measured run a Claude Code subagent with
  `omitClaudeMd: true` still receives the reviewed tree's CLAUDE.md, and that of the checkout above it, once it
  reads a file there. No rule, schema or package change.
- DL-188 also records Host A's open C87 preflight work. A documents the version
  floors and required updates. Refusal before dispatch remains open for outdated
  Codex or Claude Code installations.

## Host A results for C87 — 2027-01-01 (not tagged)

- Host A reports PARTIAL C87 results for its common instruction input and per-call memory controls. DL-188 and
  PR #43 record remaining route limits and the open pre-dispatch refusal for outdated installations. DL-186
  records when a running Claude Code session uses an edited agent file and how text-mode reads affect CRLF. No rule, schema or package change.

## Review context distinction — 2027-01-01 (not tagged)

- R-PROMPT distinguishes exec file autoload, native inherited instructions, memory and conversation history.
- Bind one explicit common review-instruction input; apply available per-call controls and record remaining limits.
- [Issue 39 fact check](decisions/2027-01-01-review-context.md) separates confirmed interfaces from author-only
  measurements, defines C87 and the Codex implementation/other-host follow-ups. No schema, package or release change.

## Review tiers by what a round reviews — 2026-12-25 (not tagged)

- Owner decision `D-REVIEW-TIERS-20261225` (`decisions/owner-register.md`). R-ROSTER: a round runs at one of two
  tiers - a plan with major changes only: Carbon `high`, codex `xhigh`, the Claude leg `xhigh`; an ordinary code
  merge gate or a plan of ordinary difficulty: Neon `high`, codex `high`, the Claude leg `high`. The leader names
  the kind; the tier is roster data of the round. R-NOCOST and C18 allow these explicit AGY production pins
  while retaining Gemini CLI's separate route-valid selection and authentication. The no-override tier remains
  an owner decision. Dev-log DL-187.

## Review legs: codex default gpt-6.3-astra / high — 2026-12-25 (not tagged)

- Owner decision `D-REVIEW-LEGS-20261225` (`decisions/owner-register.md`). R-ROSTER: the recommended codex review
  default is `gpt-6.3-astra` / `high` on both hosts, replacing `gpt-6-astra` / `high`;
  `contracts/review-legs.example.json` and C35 follow. Reasoning stays `high`; the 2026-10-21 `xhigh` observation was
  made on `gpt-6-astra` and is not measured again. The Claude and Google legs are unchanged.
- Host A reported the new selection in its 2026-12-25 working tree. Codex 0.2.568 ships
  `gpt-5.6-terra` / `xhigh` in its default roster. Dev-log DL-189 records both alongside the recommendation.

## Host A results for C85 and C86 — 2026-12-20 (not tagged)

- Host A applies R-BIND's native call contract (C85) as leader procedure and a printed dispatch line
  (triad `54371eed`, corrected at `f3aa0a0a` after Host A's own three-family review). C85 `tests.A` is PARTIAL
  and DL-182 is `FIXED-A`; the launched-mismatch controls and the terminal CLI are not run.
- Host A's C86 compatibility check: it has no native file delivery and keeps inline delivery; three live rounds
  ran on the adopted toolkit. DL-183 is `CONFORMS-A`. Hidden submission fields and end-to-end replay of
  earlier inline attempts on Host B remain unverified.

## C86 release evidence — 2026-12-20 (not tagged)

- Host B shipped the retry and source observation fixes in
  [v0.2.567](https://github.com/codefoundry-io/triad-codex-dispatch/releases/tag/v0.2.567).
  C86 and DL-183 retain partial coverage. Host A runtime compatibility, hidden
  submission fields and end-to-end replay of earlier inline attempts remain unverified.

## Native Codex file delivery specification — 2026-12-18 (not tagged)

- R-BIND specifies the owner-selected Option B for new formal v2 native Codex
  allocations on Host B. It binds the short invocation to an attempt-specific
  file, requires host path and SHA-256 checks and one default-budget raw read,
  and uses existing optional read evidence for known delivery failures.
- C86 and DL-183 track acceptance. Known delivery failure blocks agreement
  even with SAFE. Unexposed observations stay unknown and diagnosed pure
  execution failures retain retry eligibility only with all earlier copies intact.
  Keep unrelated source-read observations even if they share report keys.
  At the time of this entry, Host B had partial test and probe evidence.
  Host A runtime compatibility and Host B release adoption were unverified.

## Native invocation evidence — 2026-12-17 (not tagged)

- R-BIND defines each host's native invocation contract and adds a leader gate
  rule. A confirmed mismatch in a call that launched a reviewer blocks gate
  use even if collection agreed. Preserve normal reply recording and sealing.
  Proven failures to launch follow R-RETRY on the unchanged basis.
- C85 and DL-182 record the cross-host conformance checks. A and B are both NOT RUN.

## agy `Third-party quota reached` is a subscription cap — 2026-11-29 (not tagged)

- One row in `contracts/vendor-failure-lines.json`: agy's stderr sentence `Third-party quota reached. Please switch
  to Gemini models or upgrade your subscription to increase your limits` (agy 1.5.19, a non-Google model the CLI
  offers, HTTP 429, vendor exit 3) is `cli-subscription-cap`; the countdown is left out of the match. Dev-log
  DL-185 (`FIXED-A`, triad `85cb17c0`; `CHECK-B`); the row reached `main` on 2026-12-20.

## Host A claude preset pair on the fable alias — 2026-11-29 (not tagged)

- R-ROSTER, R-MODEL and R-REVIEW-WEB name host A's closed claude preset list as four base presets and their
  `-web` twins: base, `-high` and `-max` on the `opus` alias and `-fable` on the `fable` alias (owner 2026-11-29).
  The shipped default roster still names the base preset. Dev-log DL-184 (`FIXED-A`, triad `0df52fe4`); the row
  reached `main` on 2026-12-20.

## agy web evidence ruling — 2026-11-08 (not tagged)

- Owner ruling [D-AGY-WEB-EVIDENCE-20261108](decisions/owner-register.md#D-AGY-WEB-EVIDENCE-20261108) (owner words
  verbatim, the leader's reading marked as such): web stays on for every review leg; Host A observed a DONE `search_web` step in agy 1.5.3 print mode
  with its existing `read_url(*)` allow and no settings change. The model reported no page-fetch tool
  in the probed profiles (vendor issue #1353 separately reports missing page fetch on Windows 1.4.8), so an agy leg's web fact is a search pointer and a web
  fact that decides a finding is verified on the raw page by a leg that can fetch (codex `--search`, the claude leg) or
  by the leader before it is acted on. Sentences added to R-REVIEW-WEB and R-INVEST.
- Evidence: `spikes/2026-11-08-agy-153-toolset.md` § Web-tool probes (source: [PR #31](https://github.com/codefoundry-io/triad-dispatch-lib/pull/31))
  (vendor stream: DONE search step and an unknown-tool abort; model report: the search-result shape, absence of an
  offered page-fetch tool and presence of `manage_task` with `excludeDefaultComponents: true`). A dated section appended to
  `decisions/2026-11-08-agy-153-toolset.md`.
- Dev-log: DL-179 `OWNER` → `RULED`; new DL-180 `OPEN (spec: next library release)` for `prompts/leg-google.md`,
  `prompts/investigation.md`, their packaged bundle copies and `tests/test_prompts.py`.
- Owner ruling [D-AGY-MIN-VERSION-20261108](decisions/owner-register.md#D-AGY-MIN-VERSION-20261108): no backward
  compatibility with older agy builds; R-CONTAIN now lets a host require agy >= 1.5.3 on the read-only path and refuse an
  older build with an update notice (host A does). New DL-181. Measured alias clash (`view_file` in `tools:` resolves to
  `read_file`; listing both aborts the run) recorded in the spike, the decision record and R-CONTAIN.
- Owner follow-up on D-AGY-MIN-VERSION-20261108 ("오류만 너그럽게 (추천)"): while the shared Google prompt names the
  retired read tools (DL-180), a host may file an errored retired-read step as an errored read; a DONE one still voids.
- No prompt, schema, contract, packaged-bundle or library-code change.

## agy 1.5.3 custom-agent tool set — 2026-11-08 (not tagged)

- R-CONTAIN (agy leg): record the measured agy 1.5.3 fact — a custom agent is offered only `read_file` (`Path`),
  `manage_task` and `finish` (+ `search_web` on the research agent), and a file read's stream and hook tool name is
  `read_file` — and the shared rule: a host's agy allow list, read-audit read classification and packet-read evidence
  accept `read_file` / `Path` beside `view_file` / `AbsolutePath`; `manage_task` stays off-list.
- Initial case C84 at this checkpoint (A and B NOT RUN); dev-log DL-178 (`RECORDED-SPEC`; `OPEN (A)`; `CHECK-B`) and DL-179 (`OWNER`: what the
  agy route does about web evidence now that `read_url_content` is not offered); decision
  `decisions/2026-11-08-agy-153-toolset.md`; evidence `spikes/2026-11-08-agy-153-toolset.md` with its measured files.
  A one-line newer-fact pointer is appended to `decisions/2026-10-09-agy-search-tools.md`.
- No prompt, schema, contract, packaged-bundle or library-code change: `prompts/leg-google.md` and
  `prompts/investigation.md` move with a library release after the owner's answer (DL-179).

## Host A dev7 adoption and shared-runtime inventory — 2026-10-24 (not tagged)

- Host A (the claude host) re-adopted v0.1.0.dev7 and renders `RosterError.instance_path` in its roster refusal line; its public distribution pins dev7 since [0.2.1987](https://github.com/codefoundry-io/triad-dispatch/releases/tag/v0.2.1987). README, host-adoption, releasing and status now say so where they reported Claude at dev5.
- DL-177: the host A inventory for C81-C83 (A installs no shared launcher, resolves no wrapper through PATH and calls no `runtime_compat` function); the C81-C83 rows stay NOT RUN and unchanged; whether A consumes the common runtime is an owner decision. No rule, schema, prompt or contract revision; nothing is ordered for B.

## Release and host status reconciliation — 2026-10-24 (documentation only, not a new release)

- Record published [dev6](https://github.com/codefoundry-io/triad-dispatch-lib/releases/tag/v0.1.0.dev6)
  and [dev7](https://github.com/codefoundry-io/triad-dispatch-lib/releases/tag/v0.1.0.dev7)
  and Codex [0.2.563](https://github.com/codefoundry-io/triad-codex-dispatch/releases/tag/v0.2.563),
  [0.2.564](https://github.com/codefoundry-io/triad-codex-dispatch/releases/tag/v0.2.564)
  and [0.2.565](https://github.com/codefoundry-io/triad-codex-dispatch/releases/tag/v0.2.565).
  These releases supersede the dated candidate/publication wording below.
- Preserve PR #26's host-attributed Claude dev5/C80 A evidence and then-current
  dev5 pin. See the later dev7 adoption and shared-runtime inventory above.
- Correct C80 B to the merged PR #47 release and record bounded later PR #49
  review, CI, installation and fresh-session evidence separately from the frozen
  C81-C83 NOT RUN rows. No universal conformance or post-install inference claim.
- Issues #9 and #25 are closed/completed by owner instruction. Dev7 supplies
  roster instance locations; additional diagnostic extensions are outside scope.
  Issue #5 was then open, OWNER-DEFERRED. The 2027-01-01 closure records no shared extraction.
- PRs #26/#27 carry this reconciliation, changing documentation/evidence
  only, with no runtime, normative rule, schema, prompt, dependency or version change.

## C80 adopted on host A — 2026-10-23 (not tagged)

- C80 / R-AGY-METADATA: host A (the claude host) re-adopted v0.1.0.dev5 and separates `toolAction` / `toolSummary` at its admission boundary for the bound `agy` route only, keeping verdict.json and the run-log unchanged; the case's `A` row now cites its tests and its AGREED round (DL-175). A also promoted the dev5 contract's agy quota sentence into its shipped classifier. No rule, schema, prompt or contract revision; nothing is ordered for B.

## dev7 roster instance location — 2026-10-23 (candidate, not tagged)

- Add `RosterError.instance_path`, a tuple copied from the same first selected
  schema error: canonical field names and integer indices, `()` at the evaluated
  root, or `None` for direct/non-schema errors. Resolved indices use merged order.
- Preserve constructors, codes, fixed messages, args, schema diagnostics, validation
  ordering, input copies, serialization behavior and all canonical schema bytes.
- Cover document attribution, indices 0/3, merged positions, Google aggregate and
  required errors, unknown-property privacy and the public package consumer.
- This unpublished `0.1.0.dev7` candidate does not alter published dev4-dev6
  artifacts or host pins. Exact-commit package/CI/review and publication evidence
  belong to [PR #23](https://github.com/codefoundry-io/triad-dispatch-lib/pull/23).
  Host formatting/adoption and arbitrary unknown-key spelling remain separate.

## dev6 common runtime compatibility — 2026-10-23 (candidate, not tagged)

- Add strict immutable runtime/consumer descriptions, exact consumer compatibility
  checking and explicit or established-legacy binding selection. Missing,
  ambiguous, unsupported and malformed context refuses without choosing another host.
- Add conservative runtime retention decisions: other consumers and active
  invocations protect their artifacts; unknown dependencies retain all assets.
- Preserve the dev4 public API floor, existing provider schemas/prompts and bundle
  identities. New public interfaces are documented in
  [runtime-compatibility-api.md](reference/runtime-compatibility-api.md).
- Hosts authenticate provenance and compatibility evidence and own filesystem
  transactions, native adapters and execution. These pure APIs are not a common
  launcher deployment or a host C81-C83 conformance claim.
- The owner selected library plus Codex implementation/release. Claude and AGY
  adoption remains separately owned; their source repositories are unchanged.

## Shared runtime backward compatibility — 2026-10-23 (candidate, not tagged)

- Add R-SHARED-RUNTIME-COMPAT under the existing R-PARITY boundary: compatible
  common launchers can serve multiple hosts; supported older calls survive
  upgrades; one consumer's lifecycle preserves other consumers and active calls.
- Add C81-C83, the shared-runtime-compatibility unit, an authoring map and a
  bounded three-host handoff. Every host implementation result remains NOT RUN.
- Keep Python API compatibility distinct from CLI/adapter/install compatibility.
  Native execution, authentication, configuration and installation mechanics
  stay host-owned. No runtime, schema, prompt, dependency or version changes.
- Record the owner's new specification request without reviving the previously
  withdrawn U8 investigation. Existing deployment is not declared compatible.

## dev5 candidate corrections and review — 2026-10-23 (not tagged)

- Clarify C23 recovery guidance: preserve original AGY bytes and separated
  metadata, apply the C80 projection when needed, then submit the payload through
  strict `native-final`. This corrects documentation; `native-final` itself does
  not remove metadata.
- Consolidate the PR #20/#22 adoption and release documentation with the C80
  implementation in [PR #24](https://github.com/codefoundry-io/triad-dispatch-lib/pull/24).
  The shared helper separates only undeclared top-level `toolAction` and
  `toolSummary`; declared/nested data, strict JSON, schema and binding checks,
  negative verdicts and terminal failures retain their contracts.
- Reviewed basis `3fbc14187bbe76f3f3807e570afdf3db2fbe8cee`: 1,397 local tests,
  [four native package CI jobs](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/39809642349)
  and [API CI](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/39809642412)
  passed. Round `20261023-lib-combined-r6-7a4d92` closed `AGREED` with all three
  required reviewers `SAFE TO MERGE` and `ROUND_INTEGRITY_OK`; the separate
  Astra comparison found no actionable defect. The previously disclosed,
  unobserved serializer-recursion hardening suggestion remains nonblocking.
- Library dev5 remains unpublished. Each host must verify and pin the exact
  published source/wheel and complete its own adoption, native checks and review.
  [Codex PR #47](https://github.com/codefoundry-io/triad-codex-dispatch/pull/47)
  has a separate `ADMITTED_NOT_SAFE` host review; library approval does not
  approve that adapter. Issue #9 diagnostics remain a separate proposal.

These dated results apply to the named reviewed basis. This release-note update
does not claim a new formal review, merge, publication or installation.

## AGY result metadata — 2026-10-22 (not tagged)

- R-AGY-METADATA / C80: preserve original AGY output while separating undeclared
  top-level toolAction/toolSummary from the payload subject to schema/binding
  validation. Canonical schema bytes stay unchanged. Unit: engine-transport.
  Library and host adoption evidence follow independently.

## Leg wording leftovers — 2026-10-21 (not tagged)

- The owner register's D-4/Q-L (at least three legs run), Q-S and Q1 (a Minor-only result
  releasable) rows carry an inline Superseded marker pointing at D-REVIEW-STRATEGY-20261002, which
  already superseded them: R-AGREE needs every selected leg's explicit approval and R-ROSTER takes any
  nonempty roster. C12 and its coverage row say "default" legs, not "standing" ones; the example
  roster's opt-in claude entry is a "second claude entry" (DL-174). Text only: no rule, schema,
  prompt or contract revision; nothing is ordered for B.

## LIB-ADOPT 2 on host A — 2026-10-18 (not tagged)

- R-BIND: on A the reply is admitted by `validate_verdict` on the original text behind
  `validate_binding`, the host keeping the duplicate-member name scan, the schema-location reason and
  the binding wording; the parse codes are exit 2 (two retryable once), schema / binding 1,
  `invalid_expected` / `ContractError` 64; a non-finite number is 2 (was 1) and a malformed pair
  beside an unparseable reply is 64 (was 2) (DL-169). R-ROSTER: the roster is merged by `merge_roster`
  and validated by `validate_resolved` with the host's checks on top; an unknown key is refused by its
  schema path and a duplicated override key by name; the roster CLI asks the host question itself
  (DL-170). R-RECEIPT: every run-log's transport object is judged by `validate_transport_receipt`
  before the executed-command comparison — a new refusal class on A (DL-171). The three On-A pointer
  sets re-pointed (DL-172). No prompt, schema or contract revision; nothing is ordered for B beyond
  three checks.

## LIB-ADOPT 1b on host A — 2026-10-17 (not tagged)

- R-BIND: on A a library-refused EXPECTED pair (`invalid_expected`) or a `ContractError` at
  `validate_binding` is a host fault 64 (the reply never judged), never a refused reply; B's
  classification stays its own (DL-165). R-PROMPT / R-REVIEW-WEB: the On-A pointers name the 1b
  adapter — the review clauses render through the vendored library's `render_review_clauses`
  behind the host's data-side (64) and spec-side (2, bundle drift) identity checks (DL-166).
- R-PREPARE facts S3 and S9: A's toolkit map covers the vendored package and its record; the
  one-copy rule's nine pairs are checked at every render (DL-167). R-ROSTER: A asks the library's
  dependency floors before the roster (DL-168). No prompt, schema or contract revision; nothing
  is ordered for B beyond two checks.

## Bound packet availability — 2026-10-12 (not tagged)

- Clarify R-PREPARE / C79: necessary bound inputs must be available to permitted
  native file tools in the actual launch context. Preserve related-source reads,
  coverage-gap reporting, six result bindings and existing read-only controls.
- Record B issue 42 and its narrow Gemini packet-directory propagation under
  review-lifecycle; A retains packet co-location. No prompt/schema revision,
  adoption or release is implied.

## Draft evidence and current dispositions — 2026-10-11 (not tagged)

- Reconcile PR12 d805b50d's A implementation/test facts and DL118..153 with
  PR13's current R-TERMINAL/C78 replacement, R-AGENT-ROLES, Gemini0.63 floor and
  B completion/withdrawal evidence. Older tests do not certify later replacement
  contracts; A pending/service/platform limits remain explicit.
- Preserve both C34 model-transport and observed-selection clauses. C6's former
  machine-settings restoration scenario is historical under the approved U7
  removal; C68/C72 own current no-mutation/profile behavior. No case is deleted.
- Align R-AGREE final collection with R-TERMINAL; correct stale B review-date,
  web/settings maps and A classify/binding/cleanup/retired-route descriptions.
  A-only mechanisms remain host facts; no native port or speculative campaign.
- Keep record consistency checks while removing obsolete completion assumptions.
  This untagged reconciliation does not change prompt payloads, schema shapes,
  adopted revisions, installation or publication authority.

## Claude read/search clarification — 2026-10-11 (not tagged)

- Align `claude-tree-entry` with R-AGENT-ROLES/R-PROMPT/R-CONTAIN and C70:
  use host-provided read/search tools, including read-only shell inspection when
  available; candidate code/tests/builds, writes and delegation remain prohibited.
  The prompts unit changes no native tools, provider permissions or agent definition.
  B's bounded decision evidence precedes vendoring; adoption remains separate.

## Vendor invocation replacement — 2026-10-11 (not tagged)

- Replace R-TERMINAL's reader-thread/process-group prescription with vendor-owned
  lifecycle, direct-call supervision and final result collection. C1/C2/C9 and
  engine-transport follow this contract; earlier expectations are historical.
- Input complete means exact full input availability, not vendor consumption.
  No early-close surveillance, normal-exit descendant sweep or live mirror is
  required. Preserve cancellation failure, auth STOP and result validation.
- Owner approved the recommendation and requested replacement guidance rather
  than host correction demands. Both native legs remain host-owned; no adoption.

## Bounded prompt development — 2026-10-09 (not tagged)

- Record the owner's two-to-three-pass, substantial-defect and observed-behavior
  approach for prompt work. Owner accepts B U4a residual wording/test demands and
  authorizes U4b; original review results and collector semantics are unchanged.

## Repair web research — 2026-10-09 (not tagged)

- R-CLASSIFY/C76 permits failure-driven web search/fetch by read-only repair
  analyzers on both hosts; observed run evidence remains the proposal basis.
  Engine-transport ownership includes source/distributed repair instructions.
  Record D-REPAIR-WEB-20261009. B U4a has bounded source capability and behavior
  evidence; A remains pending. Full C76 stored-record conformance stays open.

## Child environment name filtering — 2026-10-09 (not tagged)

- C75 makes existing R-AUTH/R-NOCOST name-before-value filtering explicit;
  record B route-set gaps before implementation and request A verification.
  No new authentication route, native mechanism or environment name.

## B authentication-carrier evidence — 2026-10-09 (not tagged)

- Record bounded C37/C74 implementation and verification on B, including the
  reflected-input correction; DL-75/95 candidate complete, DL-92 partial.
  Full C37/C43 and A verification remain open. No revision adoption or release.

## Reflected denied-command text — 2026-10-09 (not tagged)

- R-CLASSIFY/C74 makes the existing reflected-tool-text exclusion explicit for
  AGY permission-denial command text and Claude permission_denials. Preserve
  admission and error-classification inputs; no new carrier or native mechanism.
  Source evidence and the A verification request are recorded before B correction.

## Owner Gemini support boundary — 2026-10-09 (not tagged)

- D-GEMINI-FLOOR-20261009: both hosts support Gemini CLI from 0.63.0 on raw,
  legacy and v2 routes. One model-independent floor replaces older floors;
  no catalog probe or allowlist returns. R-GOOGLE/R-NOCOST, R-CLI-VERSION,
  C16/C18/C65. Existing capability, authentication and containment checks stay.

## Owed rows from host A's conformance work — 2026-10-08 (not tagged)

- Reconciliation after the R-MODEL merge (owner rulings 2026-09-27 and 2026-10-08):
  - R-NOCOST: a different Google model (C18) is the user's pin, passed as written — no `agy models` call and no packaged list as a gate (a packaged list is display data); a refused model is R-MODEL's one terminal record; the Pro-high default and the recorded model stay; host A's agy catalog call and gemini list gate and host B's `agy models` preflight and gemini list gate are written as code that goes. C18 expected (rule R-MODEL added), R-TERMINAL and R-CLASSIFY (A's catalog call no longer described as present behaviour), `contracts/review-legs.example.json` notes, `contracts/README.md` and the `agy models` row's carrier agree. DL-116 (OPEN A, OPEN B); DL-21 status brought to the present state and pointed at DL-116; DL-81 / DL-83 catalog parts withdrawn.
  - DL-20 (CONFORMS-A: host A's review SKILL carries the subscription-cap clause) and DL-22 (readings 1-2 superseded by D-DELETION-BY-CODE-20261004; CHECK-B) status cells in the current grammar.
  - DL-117: the vendor-failure rows no host list fully carries — codex's usage-limit sentence (B change), agy's AI-credits sentence (A and B change), agy's `result.error` sign-in carrier (CHECK-B); the signed-out `agy models` sentence is a fact only.
  - DL-115: R-AGREE's On-A remedy text and R-REVIEW-WEB's v1-path layout text change with host A's move to a fresh review root.
  - C12 and C34 by alias (D-OWNER-ANSWERS-20261008 item 17): the Claude default is Opus at `xhigh` named by `opus`; an older model only where a route takes a full model name; C34 restated for alias selection (rule R-MODEL added; `tests.B` unchanged). R-ROSTER's deviation note and its refusal sentence aligned. DL-100 FIXED-SPEC (leaves the owner list); DL-114 notes B's C34 test pins Opus 5.5 by full ID.
  - Dev-log footer lists regenerated; the id-hold note reads DL-23–DL-38.
- Owner answer 2026-10-08 "읽기 확인만 남김 (권장)" (D-AGY-SETTINGS-UNTOUCHED-20261008): host A keeps a read-only agy web prerequisite check — before a review-web round with an agy leg (prepare, and retry of such a leg) it reads `settings.json` and refuses before inference when `read_url(*)` is not allowed or is denied; it writes no agy settings file, takes no lock and reads nothing else. R-REVIEW-WEB restores the check as a present rule (`_v2_agy_web_refusal`) and drops the recorded limit the previous pass wrote; the target computes the settings path without the `_agy_settings` import (DL-112). DL-58 FIXED-A (the preflight stays); DL-107 CHECK-B (B needs the same read-only check once it drops its settings transaction); C6 and C32 `tests.A` aligned.

- Merged the R-MODEL branch (PR #6, owner rulings 2026-09-27): R-MODEL (models are user-pinned data; no model-list or
  model-availability probe on the review or dispatch path; a refused model is one terminal record), R-ROSTER's adapter
  validation against the supported option vocabulary, owner register D-RULINGS-20260927B / C, dev-log DL-20 to DL-22.
  R-CLEANUP keeps this branch's declared-root text (D-DELETION-BY-CODE-20261004 supersedes the name-shaped `rmdir`).
- Spec-completion pass for the owner's 2026-10-08 decisions (spec first; implementation and tests follow):
  - R-THREAT: two concurrency levels — none inside one working folder; different folders and the two hosts run at the same time and meet at machine-level state, where a guard is in scope (D-CONCURRENCY-FACT-20261008); case C68 names the new evidence pointer.
  - `prompts/common-clauses.md`: `deployment-context` takes the owner-approved wording verbatim; `severity-instruction` gains one clause (vendor output means a shape a run has shown; a shape no run has shown is a recorded limit, HARDENING-SUGGESTION). No schema change. DL-93: spec fixed for the prompt half; A and B re-vendor (B's copy lacks `deployment-context`). The prompt-payload test now pins the approved text (its "at most three sentences" shape is gone with the owner's wording).
  - R-CONTAIN: the agy `finish` resubmission rule for both hosts (an errored `finish` followed by a successful one in the same run is admitted; structured fields only); R-CLASSIFY On A aligned; DL-113 (B change). No case id minted.
  - Host A has no claude CLI route: R-INVEST, R-TERMINAL, R-CLASSIFY, C31 `tests.A` (n/a), `units.json` selected-investigations; DL-110 (A removes the wrapper bundle).
  - R-BIND: the executed-command receipt at collection is the common check; a pre-spawn marker check is a host's own addition (B keeps its own); host A's review-argv digest goes. R-REVIEW-WEB On A, C32 expected and `tests.A`, `units.json` review-web-authorization; DL-111.
  - R-REVIEW-WEB: host A never touches the machine-wide agy settings (no heal, guard, lock, lease or settings preflight); the `read_url(*)` allow is the operator's own setting, unchecked on A (a recorded limit); B's stale `.agybak` is B's to heal. R-CLI-VERSION's lock-timeout example goes; C6 `tests.A` n/a; DL-112; DL-58 (A's preflight withdrawn), DL-107 and DL-109 (A moot) updated.
  - R-ROSTER: alias over exact model ID wherever a CLI accepts one (measured: claude `opus` / `sonnet`; codex and agy not measured, their defaults stay); the Claude default is named by `opus`; `contracts/review-legs.example.json` claude `opus` with its test; DL-114 (B change).
  - R-PREPARE: the layout per host — a fresh review root per round on B and, as the target, on A (no per-gate packet dir, no re-pin); R-CLEANUP's re-pin note; DL-115.
  - DL-105: host A's decision made (off) — OPEN (A).
  - `contracts/vendor-failure-lines.json`: agy "Your AI credits balance is too low to continue." → `cli-subscription-cap` (agy changelog 1.2.15, the vendor's own source, read 2026-10-08; stream position not captured).
  - Host-A-only removals (daily drift checks, migration starter, codex-host assembler, gemini leader skills, post-edit hook): no spec sentence cited them as host A's present behaviour; nothing written.
- Owner register D-OWNER-ANSWERS-20261008B (verbatim): auth STOP unchanged (measured), C40 admitted on both hosts, fresh review root per round on A, the two prompt clauses reworded.
- Owner register D-AGY-SETTINGS-UNTOUCHED-20261008 (verbatim): host A removes all agy settings handling; its read-only leg is an allowlisted agent with `--add-dir`.
- Dev log DL-107 (B's per-call global agy deny transaction meets host A's concurrent web legs and interactive agy; lock waits), DL-108 (same-named wrapper launchers on PATH; A invokes by plugin path), DL-109 (A's uninstall must not remove the shared agy lock; B's config.toml publish window) — from the owner's concurrency fact.
- Owner register D-CONCURRENCY-FACT-20261008 (verbatim): different folders and the two hosts run concurrently on one machine; one folder does not — corrects D-THREAT-MODEL-20261003's no-concurrency for machine-level shared state (R-THREAT and the deployment-context clause to be rewritten).
- `contracts/vendor-failure-lines.json`: the measured signed-out agy print-mode run (agy 1.3.1) — the stderr banner line and the stream-json `result.error` `authentication failed or timed out` → `oauth-env`; vendor exit 1, no auth-specific code; R-CLASSIFY's "no stream-json capture yet" fact replaced by the capture.
- Owner register D-OWNER-ANSWERS-20261008 (verbatim answers; removals on host A; alias over exact model ID wherever the alias works; spec first, tests after).
- `contracts/vendor-failure-lines.json`: the measured signed-out `agy models` sentence ("Please sign in to view available models") → `oauth-env` (owner capture 2026-10-08; exit code not captured).
- Owner register D-REPAIR-LOOP-KEEP-20261008 (verbatim): the self-improving classifier repair loop stays on both hosts; its extras go.
- R-CLASSIFY: a phrase a host learns through its repair loop is promoted to a `contracts/vendor-failure-lines.json` row with the run record as evidence.
- DL-104 decided: both hosts drop the timeout routing and the malicious-analyzer caps (lock kept), verify a proposal on the stored record, promote learned phrases (OPEN A, OPEN B).

## Owed rows from host A's conformance work — 2026-10-07 (not tagged)

- Dev log DL-104 (both hosts route a timeout to the repair analyzer and cap the applier against a malicious analyzer; owner decision D2 pending), DL-105 (both hosts' vendor-binary pin and hardened pydantic import gate; owner decision D6 pending), DL-106 (dead classifier code both hosts inherited) — from the 2026-10-07 over-design audit.

- `contracts/vendor-failure-lines.json`: the measured rows host A keeps — gemini `model_capacity_exhausted` /
  `resource_exhausted` / `ratelimitexceeded` (server-capacity), `your quota will reset after` and the IneligibleTier
  pair (cli-subscription-cap); claude `overloaded_error`; agy `unavailable (code 503)`; codex `exceeded retry limit,
  last status: 429`, `you've hit your usage limit`, `invalid schema for response_format`; agy `timeout waiting for
  response` (vendor-timeout). R-CLASSIFY: the rows hold every phrase a host keeps today (DL-86 spec item closed).
- R-CLASSIFY: a run the wrapper ended at its timeout is `timeout` (exit 2) before the vendor exit map and every phrase
  list, on both hosts; agy's own-line `<truncated N>` fold is `truncated-answer` / 65, agy's turn timeout is
  `vendor-timeout` / 65 and a nonzero vendor exit with an answer is `vendor-error` / 65 on A (with the read-only route's
  admission exception), with B's current behaviour stated.
- R-TERMINAL: a run whose output readers did not all finish fails closed at a vendor exit 0 on both hosts — A
  `truncated-answer` / 65, B `unknown` / 1 (a fact).
- R-NOCOST: C11's agreed child-environment set as data — the loader / interpreter names and the credential / endpoint /
  model-selector names, the gemini-route project keep-set, the names not removed, and each host's list (DL-65 spec item
  FIXED-SPEC).
- R-TOKENS: a dispatch may print more than one summary line; the last one is its verdict, with the recorded limits where
  the process exit differs; the forbidden line is one whose pair the contract does not hold.
- R-CONTAIN (agy leg): A's setup-once read-only agents (`triad-readonly-review` / `triad-readonly-research`),
  `--add-dir <--cwd>`, the byte-identical agent-file check, the `--cwd` refusal and the measured `--agent` facts (a name
  agy cannot resolve runs the write-capable default agent; the tool registry is not narrowed by `tools:`); A's
  allow-list census and `admission-refused` / 65 (a fact, not an obligation for B).
- R-CONTAIN (all wrappers): path text on a wrapper's stderr lines — A percent-escapes it with one formatter, B prints the
  resolved paths raw on their own line (a fact).
- R-BIND known limits: a run-log that cannot be written is one stderr line; the answer is published and the attempt is
  INVALID at collection with its retry open (replaces the stale "paid answer is lost" clause).
- R-CLEANUP: A's deletion command, its exits and its configuration lookup (replaces "in progress (Task 23)"); C69
  tests.A names t72 / t73 / harness t3.
- R-CLI-VERSION: the agy minimum versions per host — A's three floors (1.1.8, 1.1.10, 1.1.18), B's one floor (1.1.20).
- `units.json` review-lifecycle exceptions (d): how collection reports its outcome on each host (a fact).
- `decisions/rev-2-implementation-spec.md` projection bullet: the measured producer refusals and each host's producer
  projection; C30 points to it.
- Cases C12 / C34 tests.A: the shipped alias presets and t28 axis 4 as it tests today (C12 / C34 expected stay with
  DL-100).
- Dev-log: DL-101 (B: read agy's network-issue row on its carrier), DL-102 (B: agy turn timeout and truncation marker),
  DL-103 (B check: agy v2 `--json-schema` with the full contract); DL-65 and DL-86 spec status cells updated.

## Owed rows from host A's conformance work — 2026-10-06 (not tagged)

- Owner register D-PRESET-ALIASES-20261006; R-ROSTER host-A text: presets name the model by the `opus` alias, the older-model
  pair removed; DL-100 proposes the C12 / C34 / R-ROSTER change (DL-94 superseded).
- R-REVIEW-WEB per-host agy settings fact: both hosts share one settings file, `.agybak` sentinel and lock / lease files
  on one machine; A heals a stale sentinel only at `--setup-agents` or a non-hardened permissive call, never at a review
  leg; the sentinel is healed, never deleted; a failed `--setup-agents` heal still exits 0 (recorded limit).

## Owed rows from host A's conformance work — 2026-10-05 (not tagged)

- Owner register: D-MEASURED-SHAPES-20261005, D-TASK-MODE-REMOVED-20261005, D-SHIPPED-PRESETS-20261005 (verbatim
  quotes).
- R-CLASSIFY: the "Recorded limits" paragraph — a host codes only a MEASURED vendor shape (a capture, a contract row, the
  vendor's own source) and ordinary operator actions; a constructed shape is recorded, never coded; three guarantees
  replace per-shape code (a measured authentication STOP, no usable answer discarded, classification never raises and
  always writes the record). The plain-fragment rule covers EVERY raw-text list; every phrase is per-CLI; no raw-text
  authentication phrase is kept after a MEASURED false STOP; codex's own `exceeded retry limit, last status: 429`,
  `invalid schema for response_format` and `you've hit your usage limit` sentences (DL-86, DL-90, DL-92).
- R-THREAT: "a bad vendor answer" is one a run has shown (DL-93).
- R-TOKENS / `contracts/exit-tokens.json`: the codex wrapper's `--task` mode is removed — exits 68 / 69 and the tokens
  `fanout-spawn-error` / `fanout-partial` leave; `task-blocked` (65), the claude permission-denial class on both hosts,
  stays (DL-91; DL-72 superseded in part).
- Cases C37 / C43 tests.A and DL-74 follow the per-CLI, no-raw-text-authentication rule.
- Host A's R-ROSTER / R-REVIEW-WEB, C12 / C19 / C32 / C34 and DL-49 text for the closed list of shipped claude presets
  (D-SHIPPED-PRESETS-20261005; host A @ triad `3894879`; DL-94).
- R-ROSTER: operator-level Claude Code settings (a forcing sub-agent model setting, the effort environment variable, an
  effort cap) outrank a preset's pins; a host records the requested pins, not what ran (DL-96).
- R-CLASSIFY host-A anchors after 26a final fix 1 (triad `fdd7029`): one guard per wrapper `main`; the codex `-o`
  file is the answer; a signalled run's output reaches the auth-carrier rung (DL-95, B change); extension exit-code
  tokens limited to the exit-code proposal classes (DL-97, B change).
- Owner narrowing 2026-10-05 (register addendum to D-MEASURED-SHAPES-20261005): DL-98 a recorded fact (no change on
  either host); R-TERMINAL states A's signalled-run auth read and its agy / gemini-41 limits; host-A anchors at triad
  `d966ab0` (the codex text-type check and the extension parse cache removed).
- R-TERMINAL: on A gemini's exit code 41 is read inside the auth-carrier rung, also on a signalled run (triad `8909103`);
  a signalled agy run's carriers stay a recorded limit.

## Owed rows from host A's conformance work — 2026-10-04 (not tagged)

- What the codex host must learn, written into the spec (owner 2026-10-04, D-DECISION-ORDER-20261004): new process
  rule `R-DECISION-ORDER` (spec → the other host's code → a fact or limit both lack recorded without a question → the
  owner only for a design choice; what the other host must learn goes here in the same turn).
- Owner register: D-PRE-RECORD-REPLY-20261003, D-ENV-DROPPED-LINE-20261003, D-ONE-ENVIRONMENT-20261003,
  D-LATE-ANSWER-20261004, D-DECISION-ORDER-20261004 (verbatim quotes); the two-site framing of Q-G / Q-J / Q-N
  superseded as current state; WEB-A-2's reason and the WEB-A-1 record reworded.
- R-AGREE: collection runs the round integrity check before agreement on both hosts (DL-52 superseded); A's
  cause-named remedies, host faults (64) and `close`'s fresh, never-refusing check; known limit + operator rule for a
  late answer after collection's last custody check (both hosts).
- R-BIND: A's seal states (valid / invalid / failed-to-run), sealed refused replies, saved replies recorded before any
  retry or agreement, retry sealing the replaced attempt from the bytes it judged, re-derived admissions, the sealed
  run-log; C66 limits re-triaged ((2), (5) closed; (3) a fact); known limit for a reply replaced before any host write
  (both hosts); the executed-command receipt as a common rule (A pre-spawn + collect; B before inference and at record) with the known limit
  for a line with every review marker removed. R-REVIEW-WEB On A, R-THREAT re-triage sentence follow.
- R-PREPARE: A's symlink mechanism stated (committed links and, on a working-tree range, untracked nonignored links
  disclosed in the bound brief with lexical gap marks; the round-copy guard is the one refusal that stays; DL-53, A fixed
  at aec571f, verification pending).
- R-CLASSIFY + `contracts/vendor-failure-lines.json`: agy's print-timeout row (token `timeout`), its carrier, the oauth-env-over-print-timeout
  rule and the shared classifier order with its known limit; new record tests in `tests/test_spec_records.py`.
- R-NOCOST (C11 agreed set not yet data; GOOGLE_CLOUD_PROJECT on A's gemini route open), R-CLI-VERSION (null when not
  observed). Cases C11, C13, C26, C32, C43, C66 tests.A; `units.json` review-lifecycle, review-web-authorization.
- Dev log: DL-60–DL-69; DL-19, DL-44, DL-52, DL-53, DL-55, DL-59 notes and statuses.
- Round 2: cases C3, C4, C5, C7, C63 tests.A (host A stage 2, three legs) with C63's manifest and contracts README mirrors;
  R-CLEANUP On A / On B activity refresh; R-TERMINAL and C1: a signalled wrapper mid-dispatch records `unknown` / exit 1
  (host B's shape; A pending merge, DL-70); DL-71 CHECK-B for B's auth-class gate and formal-only credential removal
  (C37); owner register D-REVIEW-TIMEOUTS-20261004 and DL-5 (A: 3600 s, in progress); DL-61 A operator rule fixed.
- Fix round 1 after verification SPEC-A1: C26 restored to the frozen decision (A's untracked nonignored link listing in
  progress; the leader's earlier ruling withdrawn, DL-53); R-BIND On A re-cited at triad cbc67f6 with the saved-reply
  guard stated exactly (retry's own removals; Z1 in progress), present-form known limits and two run-log facts; the
  executed-command paragraph corrected for host B (B refuses before inference: bound_wrapper and validate_review_web;
  DL-63 CONFORMS-B — the earlier "record time only" reading was wrong); R-CLASSIFY: an oauth-env sentence outranks agy's
  print-timeout rung (R-AUTH; A in progress, DL-62); R-TERMINAL covers the whole dispatch (A's windows in progress; CHECK-B,
  DL-70); R-TOKENS: A's codex wrapper-direct exceptions and the provisional summary pair (DL-72); a codex
  `unexpected status 401 unauthorized: incorrect api key` row (DL-74); R-PLATFORM: A's record place (DL-73); R-CLI-VERSION: B's claude preparation probe;
  R-NOCOST: the geminicli.com page and A's wider gemini-route removals (DL-65); D-ONE-ENVIRONMENT scoped to host A;
  C32's unrun line is MISSING; C66 axes regrouped; DL-39's "superseded" note (round 1) listed here; the agy print-timeout
  carrier widened to an empty answer.
- Fix round 2 after verification SPEC-A2: R-PREPARE On A states the disclosure of untracked links on a working-tree
  range (A FIXED aec571f, verification pending; the patch stays committed content; the round-copy guard is the one refusal
  that stays; a case-insensitive-volume fact); R-BIND On A re-cited at triad ce30d82 (Z1-Z4 fixed, verification pending;
  Z5 in progress); R-TERMINAL defines "inside a dispatch"; R-TOKENS names listed exceptions; R-CLASSIFY narrowed to
  oauth-env over the print-timeout rung, with the shared classifier order and its known limit (DL-75); the codex 401 row
  matches the measured vendor wording (DL-74, CONFORMS-B); agy's unrecorded version on one argument refusal (L5); DL-70
  and DL-72 name B's change; DL-5: A sets 3600 s (922d019, not merged); register and WEB-A-2 wording corrected.
- Absolute law (owner 2026-10-04, D-AUTH-ABSOLUTE-20261004): R-AUTH outranks every other rule (no host, case or owner
  exception); enforcement (i) the child-environment scrub and (iii) an observed authentication failure (missing or
  expired login, API-key-shaped credential) STOPs the attempt before any other classification, with no retry or other
  attempt — A in progress, B to check (DL-76); no pre-call login check (owner correction of the same day,
  D-AUTH-JUDGE-STOP-20261004; DL-16's preflight WITHDRAWN); R-DECISION-ORDER: an absolute law is never a design choice or
  a shared limit; DL-75 re-triaged from a limit to a defect both hosts fix; C37 expected and tests; units.json.
- Deletion by code (owner 2026-10-04, D-DELETION-BY-CODE-20261004): R-CLEANUP — only host code deletes, from roots declared
  in one JSON configuration file (role, root, ownership proof, age floor); an AI at most chooses a declared role and a
  folder; no prompt, skill, agent text, printed remedy or operator procedure carries its own removal command; self-created
  temporaries need no declaration. New `contracts/cleanup-roots.schema.json` / `.example.json` (tests), case C69, DL-77
  (A in progress, Task 23; B to adopt the file and fix two README passages); R-AGREE / R-BIND / R-CONTAIN pointers;
  PRD-RETENTION; rev-2 spec; units.json; the policy `.verify.toml` `on_fail` texts. A missing or invalid configuration
  file deletes nothing (owner 2026-10-04: the command refuses, prunes skip with a note, a default file ships); a wrapper
  run-log after a repair is left to the coded sweep, never removed by an AI (owner 2026-10-04).
- Rows owed after host A's merges (docs audit 2026-10-04): R-TERMINAL On A for every window and the verdict precedence,
  the between-attempts record and the bounded pipe close (both hosts); R-TOKENS On A emits the contract code; R-AGREE —
  a host fault in `collect` / `retry` stops the step (A exit 64, B exit 2 as a fact); R-BIND — a `binding.json` that no
  longer binds the entry is INVALID and `retry` refuses (A Z5 / Z6); R-CONTAIN — unresolvable inputs and configuration
  refusals; R-RECEIPT — an unspawned agy re-run turn on A; R-CLEANUP — the run-log sweep floor as host data;
  `contracts/gemini-readonly.toml` header without the two-site wording (new `policy_sha256`); C66 tests.A; DL-5, DL-15,
  DL-60, DL-68, DL-70, DL-72, DL-74, DL-76, DL-78, DL-81 statuses and facts; new DL-85 (B's retention texts).

## Spec gaps exposed by host A's conformance work — 2026-10-03 (not tagged)

- Owner answers 2026-10-03 (DL-59 RULED): reading (b) confirmed — every AI leg may use web search, for model
  research and the review of prompt-engineering techniques (R-INVEST points at the answer); host A's legacy entry points
  are to be retired later (non-conformance stays a fact until then; B's legacy renderers stay B's decision); R-THREAT's
  two leader-added exclusions REJECTED — a stop at any point (a crash, a token or usage limit) and an odd layout of
  files the leader creates by hand are ordinary failures; only deliberate tampering and a concurrent operation stay
  out of scope. Prompt payload: the `deployment-context` clause revised (both hosts re-vendor; DL-56). Facts recorded
  under the earlier wording are listed in DL-59 for the hosts to re-triage. Owner quotes verbatim in the register.
- Branch fix round 16 (pointers and wording only): the v1 path's dispatch citations, DL-44's raw-reply range labelled
  @ 4af44cf, "above", both hosts' legacy entry points named in the register reading, the DL-52 / R-THREAT attribution
  split, and the v1 refusal range.
- Branch fix round 15: both hosts' legacy entry points that do not bind the standing review-web authorization are
  non-conformance facts with one keep-or-retire owner item (DL-59); DL-39's A action reworded; the v1 path's no-web
  citations corrected; the small path's legacy agreement contract also counts a non-blocking MERGE WITH FIXES; R-AGREE
  and DL-52 reconcile a skipped verify with R-THREAT (the leader's ruling).
- Branch fix round 14: host A's legacy entry points recorded as a non-conformance fact (no exception) with the
  keep-or-retire question as an owner item; reading (c) removed; the open owner items gathered in DL-59 (reading (b),
  legacy keep-or-retire, R-THREAT's two added exclusions, now labelled the leader's reading); superseded A NOT RUN lines
  in the strategy records marked in place; "adoption" defined in R-PREPARE and A's launch-switch check stated exactly
  (orphan adoption only); C32 names DL-58 open; the register states its date convention (KST dates, UTC timestamps);
  web twins described for a rebuild; B's legacy consumers' web status; C31 probes stated without a fetch claim;
  citation fix.
- Branch fix round 13: WEB-A-3's reason names the half that needs a revocation; reference/README points recommended
  defaults at R-ROSTER; D-REVIEW-LEGS reading (c) records the legacy paths' web exception for the owner to confirm; A's
  launch-switch check is stated exactly (dispatch record only, a hand-edited command is an R-THREAT fact); A's missing
  per-round agy web prerequisite check opened as DL-58; A's web-profile header pointer explained; spec-authoring and
  review-strategy's result channel follow the round-12 scope; R-INVEST points at the reading awaiting confirmation;
  citation and test-comment fixes.
- Branch fix round 12: the R-GOOGLE convention covers the policy manifests (those carrying `policy_sha256`); the
  service and conformance manifests (`review-web.verify.toml`, `review-strategy.verify.toml`) name their own
  `result_channel`; every check carries the seven fields (tests pin the scope); review-strategy states host A's
  provider-free evidence at triad `faeb86b`; WEB-A-3 records why it needs an owner revocation; the 모든leg line has its
  own lead-in; C31's live probes cite their two sources.
- Branch fix round 11: every check of every `contracts/*.verify.toml` carries id/case/what/brief/expect/on_fail/status
  (tests widened; round 12 narrows the R-GOOGLE convention back to the policy manifests); WEB-A-1 split — WEB-A-1 (true condition,
  live) RUN, new WEB-A-3 (absent/false/mismatched, live) NOT RUN; an editorial mark stays outside a quotation; the
  question behind the 웹 지원 answer recorded verbatim; README shows host A's SPEC_REVISION line verbatim; how a
  revocation reaches each host stated as a fact; C31 sync — host A's claude worker `--web` (triad `38a036d`, t63, live
  probe), DL-39 FIXED-A for every A item.
- Branch fix round 10: WEB-A-1's RUN result recorded once in the owner register (the manifest's result channel) with pointers
  from the manifest, contracts/README, C32 and DL-39; the C66 limit attribution mirrored everywhere ((1)-(3) owner,
  (4)-(5) leader under R-THREAT); every 2026-10-02/03 owner quote byte-exact against host A's leader session record (round 11: an editorial
  mark stays outside the quotation);
  README states the candidate line for any branch; the legacy small path's own mechanisms stated as facts; a change of
  the review-web authorization applies to rounds prepared after it (R-REVIEW-WEB, DL-57).
- C32 sync: host A adopted the standing review web on every v2 route (triad `67b7524`, `de1a078`, `b53409b`;
  t23, t62; WEB-A-1 RUN 2026-10-03 (host A b53409b), result in
  `decisions/owner-register.md#review-web-a1-20261003`; WEB-A-3, WEB-B-1 and WEB-A-2 NOT RUN).
  R-REVIEW-WEB / R-CONTAIN / R-PREPARE / R-PROMPT "On A" state the carrier, renderer, launch switches, twins, hook and
  adoption check with file:line @ b53409b; C29 REVIEW arm closed on A (the legacy small path's --web stays a fact);
  C32, C67, C68 cells; DL-39 web items, DL-45, DL-46, DL-56 FIXED-A; DL-57 records when a revocation applies (fact).
- Branch fix round 9: DL-9 dated and B CONFORMS-B (it records and checks init.model); WB2 narrowed to its named denies
  (WA2 already claims only named denies); R-PREPARE names the round (verify, then collect); C66 limits (1)-(3) owner,
  (4)-(5) leader under R-THREAT; reading (b) of "Ai기능 관련은" is not a topic limit (leader's reading, owner to confirm);
  D-C66-LIMITS source described without an unreachable path; R-CONTAIN annotates B's web-profile header; A_shipped line
  citations labelled @ 0acfe7a; C29's small-path --web stated as a legacy fact; units.json discloses each host's
  permissive-route flag (R-CONTAIN).
- Branch fix round 8 (verify-before-claim): DL-19 states A's deliberate drop of root-level scratch expiry (R-CLEANUP)
  and cites the fixed items' file:line; every units.json A_shipped cell checked against the export 0acfe7a (it carries
  the v2 path; its default roster predates host A's 8cb890f); A cells say "todo" where no host test names the case and
  NOT RUN only for live service runs; units.json states B's fencing and REVIEW web default as today's code; in-place
  marks on decisions/host-b-evidence-custody-proposal.md and four spikes; owner-register :105 names the leader's
  reading; D-C66-LIMITS cites the verbatim ledger record; DL-2 marked superseded by DL-39; rule 4 allows one term per
  named item; DL-9, DL-42, DL-43 optional B parts are CHECK-B and the footer is re-derived.
- Branch fix round 7 (class sweep): in-place supersession marks on every record whose REVIEW no-web or codex-baseline
  statement was replaced (owner-register rows D-9, D-9 r2, D-9 RULED, the 2026-09-25 directive; seven decision records),
  contracts/README current text; units.json declares the remaining refusal differences (R-PARITY) and corrects host-A
  entries (prompts_v2 renderer, review-web sources, investigation web options); dev-log rule 4 gains RULED, WITHDRAWN,
  RECORDED-SPEC, CONFORMS-A/B, CHECK-A/B, IN-PROGRESS and every status cell uses the vocabulary; the footer is derived
  from the status cells (tested); owner quotes carry elision marks or are whole; D-C66-LIMITS quotes the chosen option
  and its description and names DL-55 again; D-REVIEW-LEGS reading (b) keeps "Ai기능 관련은".
- Branch fix round 6: the 2026-08-15 quote whole, labelled Argus precedent; the invalid-answer retry difference declared
  as a `units.json` review-lifecycle exception (R-PARITY) and removed from D-C66-LIMITS's effects; C67 states the
  host-testable part; A's empty `.pruning` rmdir moved out of R-CONTAIN's guard example into an open exception (DL-54);
  the 2026-09-21 owner record marked superseded in place; R-REVIEW-WEB names each host's agy settings fact for what it
  is; C32 says what refuses; citations corrected (roster 971-972, guard/noclobber lines, B test :305, B settings
  guard :571-591); DL-39 status in the log's vocabulary.
- C35 sync: host A adopted the codex default `gpt-6-astra` / `high` with one codex leg (triad `8cb890f`) and records the
  requested reasoning beside the model on the summary line and audit row (`725dfb7`); C35 tests.A and DL-39 updated
  (DL-39 stays OPEN for A's web items and for B).
- Branch fix round 5: R-THREAT and the `deployment-context` clause are scoped to reviews of a TRIAD host's own code
  (other targets: the brief's context, R-CONTEXT); the clause carries its evidence pointer (R-THREAT /
  D-THREAT-MODEL-20261003) so it agrees with `severity-instruction` (payload change, re-vendor); R-REVIEW-WEB and C32: a
  caller's false is ignored under the standing authorization and a non-boolean stays a refusal; C68 states only the
  host-testable part; host A citations re-checked at `4af44cf`, with one convention stated at the top of
  `reference/review-rules.md`.
- G11 threat model (owner `D-THREAT-MODEL-20261003`): NEW R-THREAT — one operator on a stable machine, no concurrent
  operation (concurrency inside one operation stays covered), no malicious actor; guards defend against ordinary
  failures; tampering, concurrent-operation, unusual-layout and exact-instant-crash findings are recorded facts. R-VERIFY
  and the C66 limits point to it. Prompt payload (re-vendor obligation, `units.json` prompts): NEW shared clause
  `deployment-context` before `common:severity-instruction` in all three leg orders (out-of-context findings are labelled
  HARDENING-SUGGESTION). Case C68; dev-log DL-56; tests pin the clause and its order.
- C66 sync: host A seals recorded attempts at `4af44cf` (t15 axes 74, 81-89); its five known limits are
  facts in R-BIND's On A sentence — (1)-(3) by owner decision `D-C66-LIMITS-20261003`, (4)-(5) by the leader's ruling
  under R-THREAT; C21, C33, C66 tests cells and DL-42, DL-44 updated;
  DL-55 records that A retries an attempt sealed invalid while B refuses a completed invalid answer (fact, no change).
- Branch fix round 4: R-BIND states what holds on A's legacy small path (it never collects v2 results and keeps
  v2-shaped extra fields as shape notes; units.json and DL-50 agree); R-REVIEW-WEB scopes the settings prohibition to
  what the authorization grants a round, states each host's install-time prerequisite as a fact, and says hosts bind
  true whatever a caller passes until a revocation entry in the owner register; R-CONTAIN quotes B's no-web header
  comment too; C3 and C31 A tests cells corrected; DL-39 line cite; D-REVIEW-LEGS effect names C15 and its clauses.
- Branch fix round 3: host status removed from case texts into tests cells (C8, C11, C14, C15, C16) after checking it
  against both hosts; C6 and C12 tests cells corrected; C19 B negative arm (DL-49); C33/DL-42 aligned (A fix 4d3d667
  pending verification; B's identical collector shape). R-REVIEW-WEB restores "No permanent global settings change",
  states A's `read_url(*)` agy setting as an install-time fact and B's v2 temporary settings transaction; R-TOKENS cites
  both hosts' membership tests; R-PROMPT carries the round-date sentence (C67); the small path is described as a legacy
  fact (DL-39 drops its new obligation); A's empty `.pruning` rmdir recorded against the unpublished R-CLEANUP amendment
  (DL-54, pending PR #6); B's five manifest files over three commits; reference/README lists the web profiles.
- Branch fix round 2: a sweep of every host statement in `reference/review-rules.md`, `units.json` and the cases'
  tests cells (main text included) against A @ `ebc4dc7` and B 0.2.558 @ `7f75863`. Statements describing defects since
  fixed now state today's code: A resolves relative paths (C28), assigns the gemini hardened default before its checks,
  reaps the process group and fails closed on incomplete readers, reclaims `.pruning` with its `.claim` record (and rmdirs an empty unclaimed residue past the floor, DL-54),
  rejects duplicate members on every result path and pins its gemini model; A tests cells name the tests that carry
  C2-C11, C16-C18, C22, C23, C28, C62. Open items newly marked: the A symlink migration (DL-53), B's `agent` definition
  (DL-49), B's native codex investigation web (DL-39). Over-design corrected: R-AGREE's integrity location (DL-52) and
  R-BIND's collected attempt are FACTS, not new obligations; the sealed attempt stays a rule. R-REVIEW-WEB: the host
  binds `review_web_authorized` true for every review round under the standing authorization and records it. R-PREPARE:
  post-digest inputs are recorded at prepare (a mutable record suffices) and re-derived and compared. README: B's five
  manifest files over three spec commits (DL-47). C29 REVIEW arm open; C66 names t15 axes 74 and 76.
- Branch fix round 1 (whole-branch verification): every "On A:" / "On B:" statement now cites today's host code
  (A: triad `goal/spec-main-conformance` @ `ebc4dc7`; B: 0.2.558 @ `7f75863`) or is marked "(open, DL-n)". R-REVIEW-WEB's
  On A bullet separates the mechanisms that exist (codex `--search`, the two claude web twins, agy `--web` + hook
  `--web`, the small path) from the open v2 carrier, `-max` twin, gemini web profile and the web-evidence append;
  R-CONTAIN lists only shipped guards. R-RETRY refuses a changed condition, selection or control before an attempt is
  allocated (B's preparation receipts are setup evidence) and leaves changed reviewed bytes to the final integrity
  verification. R-BIND seals what each route records (native exemption, DL-18). R-CONTEXT and R-PREPARE state the exact
  A refusals, A's open collection re-derivation (DL-41) and B's toolkit exclusions. C13, C19 (preset arm), C20, C21, C35,
  C64 tests cells; `units.json` note; `reference/README.md` revision record; example roster `agent` note.
- Prompt payload (re-vendor obligation, `units.json` prompts): `current-basis`, `review-web-permission` and
  `codex-read-grant` allow fetched, cited web pages as evidence under the round's web authorization; the `leg-claude.md`
  preamble names the web twin.
- Dev-log rows renumbered DL-39–DL-52 (DL-20–DL-38 are held by other unpublished branches); rule 1 states that a row
  about the adoption record names no case.
- Owner decision `D-SPEC-GAPS-20261003` (`decisions/owner-register.md`).
- R-PREPARE defines the bound basis once (reviewed bytes, review conditions including the round date, selection,
  every resolved control from whatever source, installed clauses/schema/contract), what the content digest covers, what
  is recorded and re-derived, and each host's mechanism (On A / On B); a host change altering it makes earlier rounds
  non-retryable. R-RETRY, R-REREVIEW, R-PROMPT and R-REVIEW-WEB point to it; R-RETRY refuses a changed condition, selection or
  control before an attempt is allocated.
- R-PROMPT: the stage value is `review_kind`; its carrier is host-native (On A `prepare --v2 --review-kind`; On B the
  `v2-create` request member). R-ROSTER: an all-disabled roster is a preparation refusal, never an outcome; a control
  from a host-native source outside the roster file is a basis member (On A: the claude preset frontmatter, open).
- R-CONTEXT: a transported value includes its edges; framing keeps it recoverable; empty `prior_residual` is the absent
  value; a named framing-collision refusal is an allowed input check (On A / On B). R-BIND: a recorded attempt is sealed
  (On A: open); which attempt collection evaluates is recorded per host as a fact. R-REREVIEW: the leader chooses the
  reviewed range. R-AGREE: where each host runs the integrity check is recorded as a fact.
- Prompt payload (re-vendor obligation for both hosts, recorded in `units.json` prompts): NEW `current-date` clause with
  the `<review-date>` placeholder after `common:current-basis` in all three leg orders; NEW fenced `review-no-web`
  clause replacing the prose sentence; the three A-only clauses carry `A-only` in their header notes;
  `prompts/README.md` § Clause-file format.
- README § How a host uses a revision: the candidate `SPEC_REVISION` line (On A) and B's `source-manifest.json` record.
- `units.json`: host A's legacy entry points (v1 `prepare` without `--v2`, `review_small.py`); the stage carrier.
- Cases C13, C19 (negative arm), C20, C32, C33 (all-disabled roster; negative arm), C60, C61, C64 amended; NEW C66 (sealed
  attempt) and C67 (round date); authoring map lists both. Dev-log rows DL-40–DL-52. Payload and record tests
  `tests/test_prompt_payload.py`, `tests/test_spec_records.py`. No schema change; no revision tag.

## Review legs: codex Astra/high default; web search for every AI leg — 2026-10-03 (not tagged)

- Owner decision `D-REVIEW-LEGS-20261003` (`decisions/owner-register.md`).
- R-ROSTER: the recommended codex review default is `gpt-6-astra` / `high` on both hosts;
  `contracts/review-legs.example.json` codex entry follows. Exact IDs stay roster data; explicit-null and
  requested-versus-runtime identity rules are unchanged.
- R-REVIEW-WEB: review web is allowed for every selected review leg in every round by the owner's standing
  authorization; `review_web_authorized` is true for every round unless the owner revokes it. Binding, preflight,
  rendering, read-only containment, verdict, accounting and integrity mechanisms are unchanged.
- R-CONTAIN: the no-web posture (codex `web_search="disabled"`, agy without web tools, gemini deny rows) applies to
  a false condition; the gemini profile bytes are unchanged. R-INVEST: web search is allowed for every
  investigation/dispatch leg; the web-evidence rule (C29) is unchanged.
- Cases C29 (input wording), C32 and C35 aligned; host test cells say adoption is pending. PRD-REVIEW and
  SPEC-INVESTIGATION sentences aligned. Dev-log row DL-39 (OPEN for A and B). Schema test asserts the codex example
  entry.
- Follow-up owner rulings (same day): every route of every host supports review web (a missing capability stays a
  preflight refusal); host-only behaviour is written "On A: …" / "On B: …"; each host is rebuildable from the spec.
  NEW `contracts/gemini-readonly-web.toml` (A's complete web profile: only the two web tools move to allow) with check
  WEB-A-2 in `contracts/review-web.verify.toml`; R-REVIEW-WEB states each host's per-route web mechanism; R-CONTAIN
  names each host's false/true Gemini profile; `reference/spec-authoring.md` § 3 gains the host-statement rule.
- Prompt payload: `review-web-permission` (common-clauses) no longer refers to a per-round request;
  `google-a-hook-audit` (leg-google) names the two web tools the hook allows for an authorized round.
- units.json, contracts/README.md, C15/C32/C35 wording, the operating spec and two historical handoffs (marked
  superseded for review web) aligned. No schema change; no-web profile bytes unchanged; no revision tag.
- Fix round 2: NEW verification manifests `contracts/gemini-readonly-web.verify.toml` (A, WA1-WA2) and
  `contracts/gemini-readonly-web-b.verify.toml` (B, WB1-WB2) per the R-GOOGLE convention, listed there and pointed at
  by WEB-A-2 / WEB-B-1; authoring map REQ-REVIEW lists them. R-CONTAIN's gemini guard names each host's false/true
  profile; R-REVIEW-WEB names the `-max` claude web twin (open A item), states a one-time host setup prerequisite is not
  a per-round settings change; R-INVEST names A's per-route web options and the claude worker gap, and marks the
  every-leg reading as the leader's. Prompt payload (re-vendor obligation for both hosts, `units.json` prompts):
  `review-web-permission` now carries the rule never to send reviewed material, a local path or a person's name to a
  search or a page. Superseded sentences marked in the 2026-10-02 review strategy, README, the 2026-09-21 amendment and
  B's review-web verification record; PRD rows aligned; DL-39 restated (A's two codex entries, one-leg end state as the
  leader's reading, B at v0.2.558, `-max` web twin, claude worker web option); dev-log footer corrected.

## Review strategy candidate — 2026-10-02 (not tagged)

- R-AGREE/R-ROSTER now require explicit approval from every selected enabled leg on the current basis, without a
  minimum family count. Minor-only negative remains wire-valid but cannot pass collection; owner exception is separate.
- R-PROMPT/R-CONTEXT add short plan/code purposes using existing review-kind vocabulary and existing prose/evidence
  surfaces. R-REREVIEW carries current evidence rather than appended transcripts; R-VERIFY/R-SMELL/R-STOP distinguish
  evidence, minimal correction, verifiable progress and non-approved stopping. No prompt behavior experiment is implied.
- R-CLI-VERSION preserves required controls and justified floors without exact patch pins. Existing JSON roster and
  exact model IDs/defaults remain; R-CLEANUP extends existing host-specific custody to the new brief/evidence content.
- Revised C13/C20/C21/C25/C33 and new C60–C65; phase schema and focused schema tests; prompt order, process, active derived
  specs, owner register, authoring map and existing unit mappings aligned. B provider-free source verification is recorded; A remains NOT RUN.
- Direction reviewed by Astra/xhigh and Opus 5.5/xhigh; two material input/evidence gaps closed before editing.
  [Evidence, scope and deferred verification](decisions/2026-10-02-review-strategy.md). A implementation code was excluded
  by the owner. Later B source verification and the [Claude implementation guide](decisions/claude-review-strategy-handoff.md) are recorded here; installed payloads, revision tags and host adoption remain separate.


## R-CLASSIFY — a failed call is classified by the vendor's own sentence — 2026-09-28 (not tagged)

- `reference/review-rules.md` R-CLASSIFY (NEW rule, after R-TOKENS).
- `contracts/vendor-failure-lines.json` (NEW): two sentences, one of codex and
  one of agy, both `server-capacity`.
- `cases/cases.json` C43. `authoring/maps/claude-host-v2.json` REQ-CUSTODY gains
  the rule, the contract and the case. `units.json` exit-tokens names the
  contract. PRD-CUSTODY: one sentence and one row of the coverage map.
- Written in the present form only (`decisions/owner-register.md`
  D-RULINGS-20260928B): the rule, the data and the case, no development-log row.
- No schema, prompt payload or revision tag change.

## R-CLEANUP amended — an empty candidate may be removed by rmdir (owner ruling 2026-09-27) — 2026-09-27 (not tagged)

- `reference/review-rules.md` R-CLEANUP: one sentence added — an EMPTY
  name-shaped candidate past the age floor may be removed with `rmdir` alone
  (it removes no data); a directory holding any entry without its record stays
  preserved and reported. `authoring/shared-dev-log.md` DL-22 status;
  `decisions/owner-register.md` D-RULINGS-20260927C.
- Normative sentence ADDED (a permission, not an obligation); no schema,
  prompt payload, contract or revision tag change.

## Shared development log DL-22 — three R-CLEANUP readings from host A's retention slice — 2026-09-27 (not tagged)

- `authoring/shared-dev-log.md` DL-22 (C3, C4, C5): the owner's option-A
  decision on name-bound allocation records (root + name shape + the
  program-written record are the proof in a no-malicious-actor deployment);
  an EMPTY name-shaped residue past the floor is removed by `rmdir` only (no
  data is ever removed without a record); a failed removal restores the
  directory's mtime so the next sweep retries it. Record only; no rule text
  change. One check suggested for host B's cleanup.

## R-MODEL — models are user-pinned data; no catalog probe (owner ruling 2026-09-27) — 2026-09-27 (not tagged)

- `reference/review-rules.md` R-MODEL (NEW rule, after "Selected investigations"):
  a leg's model and effort are data the user pins and changes; a host never
  chooses, infers, substitutes or falls back, and runs no model-list or
  availability probe on the review or dispatch path; a packaged list is
  display data, never a gate; a refused pinned model ends as ONE terminal
  record naming the leg and the model (a roster change is a new basis); an
  exposed runtime identity that contradicts the request stays refused.
  R-ROSTER amended in two places ("supported option vocabulary" instead of
  "actual capabilities"; "requested" instead of "catalogued" explicit model ID).
- `authoring/shared-dev-log.md` DL-20 (quota-cap default = the answering
  families + the owner's decision; substitution is the user's explicit
  request; FACT: neither host has runtime compensation) and DL-21 (the R-MODEL
  ruling, A clean-ups, B's gates to decide). `decisions/owner-register.md`
  D-RULINGS-20260927B.
- Normative rule text ADDED (binds both hosts); no schema, prompt payload,
  contract or revision tag change.

## Owner rulings 2026-09-27 recorded — DL-17 / DL-18 / DL-19 (facts, no rule change) — 2026-09-27 (not tagged)

- `authoring/shared-dev-log.md` DL-17 (C7, C19): host A's refuse-before-write plus
  its committed ledger is ruled EQUIVALENT to B's start-failure record,
  preparation custody and export (PRD-OPERATIONS note). DL-18 (C9, C10): a
  native same-family sub-agent leg records no transport receipt; only the review
  history is kept (PRD-CUSTODY note). DL-19 (C4, C5, C7): the 2026-09-17
  retention ruling upheld; every log and worktree the program creates expires
  after a period (PRD-RETENTION host-A note; A retention slice in progress).
- `decisions/owner-register.md` D-RULINGS-20260927.
- No schema, prompt payload, contract, rule text or revision tag change.

## R-AUTH — CLI authentication is the user's own browser login only — 2026-09-26 (not tagged)

- `reference/review-rules.md` R-AUTH (NEW rule, a section of its own after "No
  cost, CLI only"): every vendor CLI is authenticated by the user's own
  interactive browser login and by nothing else; no host component ever issues,
  configures, reads, stores, sends or TRIES an API-key-shaped credential and no
  route has an API-key authentication fallback; a CLI OBSERVED presenting an
  API-key-shaped bearer (a `401 Incorrect API key` class error) is a STOP —
  terminal failed-to-run record, browser re-login by the owner, no retry on
  that basis, the credential store never inspected. Owner ruling 2026-09-26
  (billing risk), quoted verbatim in the rule; evidence host A round r18.
- `cases/cases.json` C37 (engine-transport; R-AUTH, R-NOCOST) with host A's
  tests and the live r18 evidence; `authoring/maps/claude-host-v2.json`
  REQ-CUSTODY gains R-NOCOST, R-AUTH and C37; `authoring/shared-dev-log.md`
  DL-16; `decisions/owner-register.md` records the ruling.
- Normative rule text ADDED; no schema, prompt payload, contract or revision
  tag change. Host adoption: A documents the rule in force (`CLAUDE.md`
  § Safety invariants, triad `39eabac`) and keeps its `oauth-env` terminal
  record as the STOP; an observed-auth-mode preflight for codex / claude is
  owner-gated; B: two checks suggested (DL-16).

## Shared development log DL-15 — timeout_s is per attempt (owner ruling) — 2026-09-26 (not tagged)

- `authoring/shared-dev-log.md` DL-15 (C1, C12): the roster's `timeout_s` had no
  stated semantics under a host-internal retry ladder. Host A first implemented
  "the field bounds the whole leg" (deadline arithmetic, a retry floor, rebuilt
  vendor timers); the OWNER ruled it over-design (zero observed harm, reduced
  automatic recovery) and host A reverted it. Recorded as a FACT, not a rule:
  `timeout_s` bounds one attempt; a ladder may add its N retries and backoffs.
- No schema, prompt payload, rule text, revision tag, host adoption or release
  changes.

## Shared development log DL-14 — agy 503 classification, wait-vs-new-round retry guard — 2026-09-26 (not tagged)

- `authoring/shared-dev-log.md` DL-14 (C1, C23, C33): the agy server-side
  deadline expiry (`UNAVAILABLE (code 503)`, rc 3, retryable) is a capacity
  shape and belongs in the SHIPPED classifier list, not only an operator's
  extension; a retry guard distinguishes "cannot ever certify" from "a sibling
  is still running" (WAIT); every in-process evidence read is size-bounded.
  Two checks suggested for host B. Record only; no rule text change.
- No schema, prompt payload, revision tag, host adoption or release changes.

## Shared development log DL-13 — finish-typed terminals, atomic evidence publish — 2026-09-26 (not tagged)

- `authoring/shared-dev-log.md` DL-13 (C1, C23, C33, C36): the agy stream's final
  `finish` call ends with a terminal update typed `finish`, not `tool` (measured
  live) — a marker paired on tool-typed terminals fired on every successful run
  and blinded a round; the fix pairs by index with last-state semantics and the
  marker blinds only the zero-step refusal. Also recorded: a size cap before
  reading evidence, a retry guard that runs the hook check itself, and atomic
  publication of the read audit (a suggestion for B's evidence files under C36).
  Record only; no rule text change.
- No schema, prompt payload, revision tag, host adoption or release changes.

## Shared development log DL-12 — round-wide retry refusal, in-flight step marker, parser isolation — 2026-09-26 (not tagged)

- `authoring/shared-dev-log.md` DL-12 (C1, C23, C33): host A round r18's three
  shapes — a retry refusal must mirror the ROUND's census (unanimous across
  three families), a run that exits with a tool step in flight carries an
  explicit `steps_open` marker (the DL-11 withdrawn rule stays withdrawn), and
  an over-nested evidence file is unreadable evidence, never a traceback that
  aborts a collection. Record only; no rule text change.
- No schema, prompt payload, revision tag, host adoption or release changes.

## Shared development log DL-11 — interrupted transcripts — 2026-09-26 (not tagged)

- `authoring/shared-dev-log.md` DL-11 (C1, C23): a wrapper-killed agy attempt's
  census row carries an explicit `interrupted` marker (host A fix wave 17), and
  the attribution check's incompleteness predicate is lost-events only — a
  vendor-ended run with no terminal result event is complete. Records the
  withdrawn over-reach ("no result event = prefix") so no host re-derives it.
- C1 `tests.A`: names host A's timeout/signal terminal-record tests on the agy
  route (the `todo` is closed for that route).
- No schema, prompt payload, rule text, revision tag, host adoption or release
  changes.

## Shared development log and codex review default — 2026-09-25 (not tagged)

- Add `authoring/shared-dev-log.md` (`R-DEV-LOG`): one row per defect or drift
  found while a host implements the common items, with the case id, the
  `file:line @ commit` observation, the host that acts and a status. Seeded with
  four rows from host A's implementation reading (spec: stale `units.json` A
  paths, codex default unspecified; A: requested codex model not on the
  dispatch record, reviewer presets on the moving `opus` alias).
- R-ROSTER: recommend the codex review default `gpt-5.6-terra` / `xhigh` as an
  explicit ID and require shipped default rosters to carry explicit IDs; a null
  request stays an operator override frozen as null; a comparison model is an
  ordinary opt-in entry whose difference is a ledger observation. Example roster
  and case C35 follow; the owner register records the 2026-09-25 decision.
- `units.json`: refresh host A's paths for roster, google-resolution,
  verdict-wire, review-lifecycle and agy-containment to its v2 libraries.
- No schema, prompt payload, revision tag, host adoption or release changes.

## Claude Opus 5.5 review default — 2026-09-25 (not tagged)

- Set the recommended Claude default to the explicit `claude-opus-5-5` model ID
  with the existing `xhigh` effort; retain named overrides, nullable selection,
  supported older models and host-specific raw invocation behavior.
- Update R-ROSTER, its example, C12 and C34 under the existing `roster` unit.
  Record evidence and host verification in
  [the model-default handoff](decisions/2026-09-25-opus-5-5-default.md).
- This authoring change does not tag a revision, adopt one on either host or
  install/release a host implementation.

## Shared PRD/Spec authoring map — 2026-09-22 (not tagged)

- Add a reference-only authoring schema and the current Claude v2 PRD/Spec
  bundle, with stable document anchors and offline file/anchor/case/unit checks.
  The schema governs authoring structure; shared runtime contracts stay unchanged.
- Keep AGENTS.md, CLAUDE.md and GEMINI.md as identical short link maps into the
  common guidance. Clarify current main publication and replace superseded
  unconditional no-web prose with the existing R-REVIEW-WEB pointer.
- Rules: R-PRD-SPEC and existing R-AUTHORING-SYNC. No host implementation,
  spec-to-code runner, revision tag or host adoption is introduced.

## Skipped-entry interpretation check — 2026-09-22 (not tagged)

- Reconcile PR #2 against merged main: existing R-AGREE/R-GOOGLE and v2
  collection already preserve missing enabled entries independently of family
  coverage. Retain the skipped-entry/successful-sibling input explicitly in C33.
  Record the refuted new-rule rationale and source evidence in
  `decisions/host-a-skipped-entry-outcome-gap.md`. No new rule or host fix is claimed.

## Codex + three Google operating handoff — 2026-09-21 (not tagged)

- Record the owner-requested four-entry/two-family profile under existing
  R-ROSTER/R-AGREE, a concrete B roster and shared-task emphasis mapping, and
  case C33. No schema, shared prompt, default roster or agreement-token changes.
  Keep owner approval separate from the machine result. Current A/B source
  differences and Claude's bounded follow-up are in
  `decisions/claude-codex-google-four-leg-handoff.md`.
- Record the owner-reported Gemini invocation once in `decisions/owner-register.md`.
  Exact four-leg live execution and Claude acknowledgement remain pending;
  no host adoption, main merge or revision tag is implied.

## Owner-requested all-leg review web candidate — 2026-09-21 (not tagged)

- R-REVIEW-WEB conditionally supersedes D-9 under the owner's direct-request-only clarification.
  Default REVIEW remains no-web; bind the transient common condition to the common basis, prompt and invocation.
  R-CONTAIN, common/family prompt clauses, cases C31/C32 and unit review-web-authorization record the boundary.
  Add the complete opt-in B Gemini web profile; preserve default policy bytes. No verdict schema, host-A runtime or installed revision changes. Same-commit maintainer review
  and host-A adoption remain pending; see `decisions/2026-09-21-owner-requested-claude-web.md`.

## rev-2 implementation candidate — 2026-09-20 (not tagged)

- Materialize settled D-B1/D-B2: a separate complete B Gemini profile preserves
  999/998 and Plan Mode controls with explicit REVIEW web denies; A payload and
  V1–V5 stay unchanged. B1–B3 remain NOT RUN. C28 success paths use existing
  masking; C29 uses existing audit/retention with no new permanent evidence store.
  The shared web-evidence clause itself is unchanged. R-CONTAIN/R-INVEST,
  C15/C28/C29 and units are aligned; host integration remains separate. See
  `decisions/2026-09-20-host-policy-and-evidence-amendment.md`.

- B `ce68780` implements the AGY C29 invocation repair: fresh RED/GREEN,
  macOS 1,348 / Ubuntu 1,346 plus two existing skips, and four SAFE reviewers
  with matching integrity. One live pair also exposed incomplete vendor page
  bodies; preserve that residual rather than claiming complete web research.
  Source lines, A follow-up and limits are in `spikes/2026-09-20-b-agy-web-evidence.md`.
- Record the owner's D-B1/D-B2/D-5 answers in
  `decisions/2026-09-20-owner-follow-up.md`: preserve distinct host profiles where
  usage differs, add no permanent investigation-evidence store, and select
  `.agents/triad-review-legs.json` for B. Common wording/composition amendments
  require the same-commit cross-host check; no runtime conformance is implied.
- Audit C1-C30 against B `56f0f665` and A `92c8afd`, separating runtime integration,
  unrun evidence and owner decisions. Correct stale B terminal/cleanup/platform
  descriptions and offline-v2 status; preserve behavioral expectations and
  revision/adoption boundaries. See `spikes/2026-09-20-b-contract-implementation-audit.md`.
- Record the settled AGY C29 trigger/clause repair independently of D-B2's full
  custody choice in `spikes/2026-09-20-b-agy-web-evidence.md`. No audit-redaction
  or REVIEW web permission change is implied.

- Owner-approved B PRs 35/36 merged; final main is `56f0f66`, with an identical reviewed tree, 1,330 merge-verification
  tests and successful merged-main CodeQL. The integration/draft-to-implementation briefing and grouped remaining
  work are recorded in `spikes/2026-09-20-b-wrapper-contracts.md`. D-B1/D-B2/D-5, public v2 activation and adoption remain open.

- B `6653bdc` completes shared exit-map parity and C28 loader resolution; source-pinned A follow-up and actual
  two-OS/four-leg evidence are in `spikes/2026-09-20-b-wrapper-contracts.md`. C28 evidence custody remains D-B2;
  D-5 project roster location is recorded as a pending proposal. No shared schema, prompt, expected case or tag changes.

- Materialize the aligned v2 verdict, named roster overrides/resolved roster and common transport vocabulary as JSON
  Schema Draft 2020-12. Validate with maintained `jsonschema`; preserve existing Pydantic boundaries and CLI-native
  capabilities without a new schema engine or vendor SDK. Rules: R-AGREE, R-ROSTER, R-BIND, R-RECEIPT; cases C9–C14,
  C19–C23. Host implementation and adoption are not claimed by schema tests.
- Align all three family prompt pins with required evidence/coverage/uncertainty and complete v2 binding. Resolve
  packet filenames through host mappings; retain A-only raw-tail and active hook/audit controls. REVIEW stays no-web;
  INVESTIGATION retains its authorized web trigger. Do not activate B's dormant hook.
- `decisions/rev-2-implementation-spec.md` defines the exact shared-first implementation boundary, legacy development
  gate compatibility and verification sequence. D-B1 policy composition and D-B2 private evidence custody remain
  pending owner decisions. rev-1 acknowledgement rows and normative pin are unchanged.
- Authoring checks include the reproduced terminal-newline path/binding rejection and the shipped example's schema
  identity. Units touched: verdict-wire, roster, engine-transport, prompts; common behavioral fixture C30 added.

## Unreleased authoring proposal — 2026-09-20

- Owner-requested `R-AUTHORING-SYNC`: latest remote source checks, same-commit cross-host design review, and three-family
  diagnosis for any omitted existing functionality. One normative location with identical shared agent-entry pointers.
- Owner-directed Codex-first sequencing: B develops and verifies, audits the corresponding A source at each change,
  and accumulates line-based follow-up instructions while A remains unchanged. A's implementation or reply does not
  block B work under settled contracts; unresolved common contract decisions retain their existing boundary.
- This proposal does not extend the acknowledgements on basis `bd506054`, adopt a host revision, tag a revision, or
  authorize a design change. Claude leader review of this new commit is pending. Host B's preimplementation audit is in
  `decisions/host-b-preimplementation-audit.md`; it records case mapping, evidence, remaining design questions and handoff.

## rev-1 (draft, unpushed as a tag) — 2026-09-19 late

Current verification amendment (Codex; owner-authorized publication):

- `R-GOOGLE`, C15, `contracts/gemini-readonly.verify.toml`: verification-only streaming engine evidence, explicit fixture
  cwd, exclusion distinct from attempted denial, canonical search visibility distinct from aliases, and a discriminating
  catch-all control. Unknown attribution is INCONCLUSIVE; V1–V5 remain NOT RUN. Shipped policy bytes are unchanged.
- `contracts/README.md` points to that single procedure; the v2 mapping table now states its already-aligned choices.
- Evidence and Claude handoff: `decisions/rev-1-codex-verification-amendment.md`. The old Claude signature covers
  `b8b127b`; acknowledgement of this amended basis is pending. No host implementation or tag is authorized here.

Earlier draft amendments (historical sequence; the current manifest supersedes their verification recipes):

Amendments from codex's R2 reconciliation (its consolidated document § "R2 reconciliation with the published
specification") and the owner's decisions in codex's session (Q1, Q2, Q3; Q4 pending):

- `R-AGREE`: Minor-only findings do not block the UNCHANGED reviewed bytes; fixing them is a new basis → full re-review
  (Q1). `R-STOP`: CONFLICTED defined as two verification-surviving, mutually incompatible findings. `R-CLEANUP`: delete
  only a provably allocated/claimed resource; empty or plausibly-marked dirs can still be foreign. `R-PREPARE`: separation
  is presentation; symlink rule marked OPEN (Q4). `R-NOCOST`: Pro family + verifiable HIGH on both Google CLIs (Q2; the
  agy slug is not a portable gemini CLI argument; B Auto-only and A unpinned = migration items). `R-ROSTER`: claude
  model/effort as data, `model: null` = host default, explicit Google `route`, adapter-validated timeouts, runnable
  three-leg default vs opt-in entries. `R-BIND`: seeds bind the older field set until D-3. New `R-INVEST` (selected
  investigations) with unit + case C25.
- `prompts/`: `adversarial-framing` replaced by the evidence-centred clause (Q3; D-10 CLOSED); `smell-criterion` wired
  into every leg's order; Google seed caveats (A packet names / hook / fields; web prohibition does not settle D-9).
- `contracts/`: roster example (claude block with model, codex null rule, google `route` + 600 s, second claude arm
  opt-in); exit tokens carry the B delta (`route-mismatch`, `permission-unavailable`, stdin mapping); gemini policy header
  drops the historical Vertex/API-key wording.
- `units.json`: A_source / A_shipped / B columns; `selected-investigations` unit. `cases/`: `input` per case; C21 wording;
  C25.
- `README`: vendoring keeps payload bytes unchanged (adjacent manifest), `reference/` vendored too for offline pinned
  rules, cross-host drift informational vs a host's own failed check = local defect, authoring vs publication.
- A-side SoT inconsistency recorded for A's migration: `leg-contracts.md` still embeds the agy slug and leaves gemini
  unpinned; the focused re-confirm at two SKILL sites; advisory non-gating semantics.

- Round r2 (three families on this draft, 2026-09-19 late): R-AGREE open-question axis; R-BIND split into shipped binding vs
  v2 additions; `contracts/leg-verdict-mapping.md` (D-3 converged); R-CONTAIN precision (process-group reaping, codex egress
  precondition in the SKILL, tool-name controls, no host-internal cites); R-PREPARE symlink = integrity + delivery clauses (Q4
  open, C26); R-VERIFY blocking vs non-blocking; R-SMELL tail; R-ROSTER wording; roster example = illustrative template (no
  `route: auto`, gemini placeholder honest, timeouts); exit-token pre-spawn exception; gemini policy header = enforcement
  PENDING + the inherited-search-allow finding (D-9 owner decision); units packet_files + exception corrections; cases C4
  split, C13 host-neutral, anchors re-pointed, C26/C27; prompts renumbered, D-10 closure wording, D-3 token marker;
  revision labels rev-1. Remaining for codex: split the Google read-grant into shared vs host notices; rename
  `adversarial-framing` → `evidence-framing` at adoption; B columns.

- Owner directive (2026-09-19): relative `--prompt-file`/`--cwd` are resolved against the caller's cwd and recorded, never refused for being relative (R-CONTAIN, C28) — the recurring dispatch failure both wrapper legs hit at round r2.
- Owner Q4 ruled (2026-09-19): review the link itself, never follow its target automatically → R-PREPARE symlink clause and C26.
  D-9 (web tools in review legs) still awaits the owner after a detailed briefing.
- Owner directive (2026-09-19, web evidence): the Google research leg's web evidence had degraded (0 page fetches in
  rounds r1 and r2, placeholder URLs in r2). Fixed on host A and measured live; the record is
  `spikes/2026-09-19-google-web-evidence.md` (new `spikes/` folder, `reference/README.md` row). Rule: `R-INVEST`
  web-evidence sentence; clause: `prompts/investigation.md` `web-evidence` (byte-identical to A's constant); case C29;
  `units.json` selected-investigations. Codex: decide where the clause lands on B (its Google review prompt permits web
  reads conditionally; B has no research dispatch mode at 105a1e4) and name B's test after C29.
- Owner D-9 RULED (2026-09-19): review legs have no web tools — explicit deny rows for `google_web_search` / `web_fetch` in
  `contracts/gemini-readonly.toml` (applied on host A too, parity test t50); NEW convention in `R-GOOGLE` for changes that cannot be
  exercised where they are written: apply + a verification manifest, here `contracts/gemini-readonly.verify.toml` (V1-V5, NOT RUN;
  the owner runs them where gemini is in service). C15 rewritten; `R-CONTAIN` gemini bullet; `contracts/README.md` rows. Codex: drop
  the two web tools from B's 999 allow list and name the test after C15.
- Codex rev-1 addendum review (2026-09-19, F1–F8) applied: C28 marked NOT applied on either host (status accuracy); D-9 stated as an
  OPERATION-level rule in `R-CONTAIN` (codex `web_search` off, agy review agents without web — B's read-only builder drops `read_url` for
  review dispatch only, gemini deny rows, review renderers stop permitting web; investigations keep web); manifest V3/V5 rewritten with
  an isolated control (candidate copy + `*` deny), the direct CLI invocation (the wrapper cannot select another policy) and an evidence
  rule (tool-call record or verbatim refusal; never-attempted = INCONCLUSIVE); C28/R-CONTAIN wording (wrapper process cwd, existing
  validations kept, summary line + audit row, run-log is failure-only); Google shape pin added to the v2 migration list; policy vendoring
  = byte-identical (A's file now equals the contract; t50 checks bytes); C4 split original vs owned copy; C29's B column = the clause
  goes on B's authorized web INVESTIGATION invocation (raw dispatch), never the review route; leader-level wire choices ALIGNED in
  `leg-verdict-mapping.md` (`path`, three canonical verdicts, optional `correction`, no `NOT-SAFE`). No new owner question.

Read by: claude leader — OK at `b8b127b` and, separately, OK at the amended basis `bd506054e62b9b1ba5ef5e156ae8928ac414e4bf` (re-verification in `decisions/rev-1-codex-verification-amendment.md`; signature row in `decisions/rev-1-agreement.md`) · codex leader — OK at `bd506054e62b9b1ba5ef5e156ae8928ac414e4bf` · owner tag — pending (both leaders acknowledge the same basis; V1–V5 NOT RUN). rev-0 was tagged at the owner's instruction
(2026-09-19) before these amendments; they land as rev-1 when the owner tags.


## rev-0 (tagged 2026-09-19 at the owner's instruction, commit dfbeb60) — 2026-09-19

First content from the claude leader after the second agreement round with codex (codex's amendments pending):

- `reference/` — the one-source-per-fact table; the spec-authoring method (owner Q-V: concept only, no UI, no LikeC4);
  review rules with anchors (agreement per owner Q-S, correction re-review, roster per Q-L/Q-M/Q-O, Google leg per Q-N,
  smell criterion, design-change stop, containment inventory with the two verified A-side defects, no-cost/CLI-only with
  the `--policy` and auth-vs-model source findings, platforms); the shared process diagram (codex's second-pass shape) and
  the four failure-diagnosis rules.
- `prompts/` — host A's shipped review text split into a shared clause library + leg-specific clauses with an order list
  (owner Q-U; no clause appears twice); host B's counterpart to be merged by codex from `render_review_prompt`.
- `contracts/` — A's `gemini-readonly.toml` with the header expanded by the version-pinned `--policy` source cite (A's
  substance was right); A's exit-token table as data with the B delta to confirm; a post-cut roster example.
- `cases/cases.json` — C1–C24 seed with rule anchors (C19–C24 added after the fresh-eye check); host test columns partly
  filled (A), B to fill.
- `units.json` — surface → common shipped name → contract → preserved host exceptions → host paths.
- `decisions/owner-register.md` — owner rulings and their effect, site-neutral (verbatim record stays in the host plan).

Amendment 2026-09-19 (owner Q-W): Google review leg default model = the Pro-high tier on either CLI; Flash retired as a
reviewer; the model option is kept only to evaluate future models (`R-NOCOST`, roster example, C18).

Read by: claude leader (author) · codex leader — pending · owner tag — DONE (rev-0 = dfbeb60).

Roster keys deliberately ABSENT in v2 (audit ranks 1-10, owner Q-M/Q-N/Q-O): `substitute_for`, `operation`, `posture`,
`trial`, `sites`; no `legs` subcommand; `vendor` is a family value (`claude` | `codex` | `google`) and the Google CLI is
named only by the `agy` / `gemini` block.
