# Current status

Updated: 2027-01-01

## Issue #39 and current host evidence

[Issue #39](https://github.com/codefoundry-io/triad-dispatch-lib/issues/39) is resolved for the fact check,
canonical specification and Codex implementation. R-PROMPT/C87 define one
explicit bound instruction input and route-specific memory controls and limits.
The [fact check and host handoff](../spec/decisions/2027-01-01-review-context.md)
separates documentation, author-reported observations and verified source checks.

- [Codex PR #53](https://github.com/codefoundry-io/triad-codex-dispatch/pull/53) at `b5d2a9f` passed 2,997 tests with five skips,
  101 focused tests and four validators. The owner-approved two-person review
  with Claude Fable at `xhigh` and Astra at `high` agreed on the joint #40/#41
  and Codex #53 scope. [0.2.568](https://github.com/codefoundry-io/triad-codex-dispatch/releases/tag/v0.2.568) was published from `ba3a79df0f2cd7e147349a33cbc3cc08927f3780`.
  [post-merge CI 53142782711](https://github.com/codefoundry-io/triad-codex-dispatch/actions/runs/53142782711) passed. All 402 distributed files and 27 adopted hashes were verified.
  Installation, live memory-disabled native role activation, effective provider
  context and token savings remain unverified for this release.
- Host A's C87 results in [PR #42](https://github.com/codefoundry-io/triad-dispatch-lib/pull/42) are author-reported and partial. [PR #43](https://github.com/codefoundry-io/triad-dispatch-lib/pull/43)
  adds a source-only Gemini finding and one Claude observation.
  A documents version floors and update guidance, and since triad `9d6dec5c` its `prepare` refuses an
  outdated Codex or running Claude Code before the round exists (DL-188; released in 0.2.2032). Host A's latest
  public release is [0.2.2032](https://github.com/codefoundry-io/triad-dispatch/releases/tag/v0.2.2032). Its [distribution main `eaa925f`](https://github.com/codefoundry-io/triad-dispatch/commit/eaa925f36e2053e803c84a5a36b54a55403a962a) identifies 0.2.2032 and pins dev7.
  The dated dev7 adoption evidence is in [PR #29](https://github.com/codefoundry-io/triad-dispatch-lib/pull/29).
- [Codex PR #50](https://github.com/codefoundry-io/triad-codex-dispatch/pull/50) supplies Codex C84 source support for AGY 1.5.3, shipped
  in 0.2.567 and 0.2.568. Live custom-profile packet-read coverage remains
  unverified. [AGY source `aa4b8db`](https://github.com/codefoundry-io/agy-triad-dispatch/commit/aa4b8db07881cf299ec174e2f23c310196975600) pins dev4. AGY's C87 context controls remain unverified.

The historical release and adoption evidence below records its original dates.

## Current release and follow-ups

[v0.1.0.dev7](https://github.com/codefoundry-io/triad-dispatch-lib/releases/tag/v0.1.0.dev7)
is published as a GitHub prerelease with wheel, sdist and manifest assets.
[PR #23](https://github.com/codefoundry-io/triad-dispatch-lib/pull/23) merged at
`62c3a741b729c6359cc5079a0306fad1fdd1fac8` with the reviewed source tree preserved.
The wheel SHA-256 is
`cc24c8d285927c9a874a54c0b72a01668eaf77abbf183e6cf3abb8771ea9b480`.
The [release run](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/40014779906)
completed package verification and publication; its separate automatic notice
job failed on missing App configuration. Earlier
[dev6](https://github.com/codefoundry-io/triad-dispatch-lib/releases/tag/v0.1.0.dev6)
was published after [PR #28](https://github.com/codefoundry-io/triad-dispatch-lib/pull/28)
merged at `1872227abd42553635c733e0aa228548a577a732`.
See [publication and notice boundaries](releasing.md#current-activation-boundary).

[Issue #25](https://github.com/codefoundry-io/triad-dispatch-lib/issues/25)
is [closed/completed by owner instruction](https://github.com/codefoundry-io/triad-dispatch-lib/issues/25#issuecomment-6373643371).
Its dev4-only snapshot and pending dev5 publication/measurement are historical.
The Claude source/export and detailed host-attributed C80 A evidence are in
[PR #26](https://github.com/codefoundry-io/triad-dispatch-lib/pull/26).
PRs #26 and #27 carry this documentation reconciliation; their live PR records
retain the review and merge outcomes.

Codex [PR #47](https://github.com/codefoundry-io/triad-codex-dispatch/pull/47)
merged at `89acf3a7c3deda49d0e48942020e5061e638aa61` and released
[0.2.563](https://github.com/codefoundry-io/triad-codex-dispatch/releases/tag/v0.2.563)
with dev5, superseding its earlier `ADMITTED_NOT_SAFE` candidate state.
[PR #48](https://github.com/codefoundry-io/triad-codex-dispatch/pull/48) merged at
`2eec0bb62e0de027332b45c12e59fab94cf2bbc8` and released
[0.2.564](https://github.com/codefoundry-io/triad-codex-dispatch/releases/tag/v0.2.564)
with dev6. [PR #49](https://github.com/codefoundry-io/triad-codex-dispatch/pull/49)
merged at `660abcb518d2246aeac33b6d3ec619ce2a564051` and released
[0.2.565](https://github.com/codefoundry-io/triad-codex-dispatch/releases/tag/v0.2.565)
with dev7. Its bounded review, CI, local installation and fresh-session evidence
is recorded in [the dated host follow-up](host-adoption.md#latest-host-follow-up-2026-10-24).
Host A adopted dev7 and typed roster locations in [0.2.1987](https://github.com/codefoundry-io/triad-dispatch/releases/tag/v0.2.1987).
Its common-runtime inventory is DL-177; C81-C83 stay NOT RUN on A. The host
releases and current pins are recorded above.

[Issue #9](https://github.com/codefoundry-io/triad-dispatch-lib/issues/9) is
[closed/completed by owner instruction](https://github.com/codefoundry-io/triad-dispatch-lib/issues/9#issuecomment-6373642690):
dev7 supplies the requested roster instance locations. Unknown-key names, input
values, raw messages and verdict-side diagnostic extensions are outside this
scope. Keep the existing schema identity (#17) and `acceptance` contract (#21).
The dev7 release notes retain the earlier partial/open wording for issue #9;
the owner closure linked above supersedes that issue-status wording.
[Issue #5](https://github.com/codefoundry-io/triad-dispatch-lib/issues/5) is
closed as not planned. The L1/L4/L6/L8/L9 extraction proposals are deferred
and ownership stays with the hosts.

## Shared runtime compatibility dev6 — published

The owner requests common launcher reuse with backward compatibility.
[R-SHARED-RUNTIME-COMPAT](../spec/reference/review-rules.md#R-SHARED-RUNTIME-COMPAT)
and C81-C83 define the supported-consumer, host-binding and lifecycle outcomes.
The [handoff](../spec/decisions/2026-10-23-shared-runtime-compatibility.md) records
the measured gap and each host's responsibilities. The owner authorized
implementation, merge and publication, then selected library plus Codex scope.
The [implementation plan](superpowers/plans/2026-10-23-shared-runtime-compatibility.md)
adds strict runtime/consumer validation, exact binding selection and conservative
retention APIs; [the API reference](../spec/reference/runtime-compatibility-api.md)
defines their trust boundary. Exact-candidate library verification, formal review
and publication outcomes are recorded in
[PR #28](https://github.com/codefoundry-io/triad-dispatch-lib/pull/28).
The frozen C81-C83 NOT RUN rows in their original handoff remain historical.
The later bounded Codex evidence is recorded separately in the dated host
follow-up; it does not establish universal C81-C83 conformance. This library step
does not change global launchers or configuration.

Separately, Codex [PR #47](https://github.com/codefoundry-io/triad-codex-dispatch/pull/47)
merged at `89acf3a7c3deda49d0e48942020e5061e638aa61` and
[v0.2.563](https://github.com/codefoundry-io/triad-codex-dispatch/releases/tag/v0.2.563)
is published with library dev5. Its four-leg review and native source/archive CI
passed; its evidence is superseded for current adoption by PRs #48/#49 above.

## AGY metadata compatibility candidate — historical 2026-10-22/23 checkpoint

The record below predates the final release round and publication described above.

The owner approved accepting AGY `toolAction`/`toolSummary` as provider metadata
instead of rejecting an otherwise valid verdict. [PR #24](https://github.com/codefoundry-io/triad-dispatch-lib/pull/24)
records the shared decision, C80 and the dev5 implementation candidate.
`separate_agy_metadata` preserves raw input and separates only undeclared
top-level names; `admit_output` applies it only to AGY. Canonical schema bytes,
other carriers and generic `validate_verdict` stay unchanged. Codex adapter
integration and all host releases remain separately owned.

The earlier metadata-only review block is superseded by this approved behavior.
Historical rounds are not reclassified; a fresh review follows verified adapter
integration. Package/API/distribution checks, live verification and formal review
outcomes are recorded in the [candidate verification record](verification/2026-10-22-agy-metadata.md).
The implementation passed 1397 local tests and the four native package CI jobs.
The first two metadata implementation rounds completed `AGREED` with matching
integrity, including actual AGY responses admitted by the new path. Their bounded
documentation findings are corrected in this candidate. PR #24 also incorporates
the documentation changes from open PRs #20 and #22. The combined review at
`3fbc14187bbe76f3f3807e570afdf3db2fbe8cee` completed on 2026-10-23: all three
required reviewers returned `SAFE TO MERGE`, collection was `AGREED`, and final
integrity was `ROUND_INTEGRITY_OK`. The separate Astra comparison found no
actionable defect. The [dated release notes](../spec/CHANGELOG.md#dev5-candidate-corrections-and-review--2026-10-23-not-tagged)
record exact-basis CI, remaining limits and independent host follow-ups.
At that checkpoint these results did not approve later documentation edits or
the separately blocked Codex adapter, and no pull request merge, public release
or workstation installation had occurred. Current releases are recorded above.

## Earlier dev4 release and follow-ups — 2026-10-22 checkpoint

At this checkpoint the published library was
[v0.1.0.dev4](https://github.com/codefoundry-io/triad-dispatch-lib/releases/tag/v0.1.0.dev4),
a GitHub prerelease from `087af94a7078de0ae9701fb057840b5492f51f66` with wheel,
sdist and manifest assets. The API compatibility gate merged in
[PR #15](https://github.com/codefoundry-io/triad-dispatch-lib/pull/15).
Then-current main `f043c257ccd748371c34e9d1f23e32064e139354` had the same `src/`
tree as the release. Existing roster diagnostics and receipt-shape APIs are
already included in dev4.

At the 2026-10-22 checkpoint, Codex, Claude and AGY host repositories recorded
dev4 adoption; see the
[dated manifest evidence](host-adoption.md#current-recorded-adoption-2026-10-22).
For published dev7 and current host adoption, see
[the dated host follow-up](host-adoption.md#latest-host-follow-up-2026-10-24).
Their implementation, installation and release evidence remain host-owned.
The library's automated release notices still target only Codex and Claude.
The original dev4 delivery attempt failed on missing App settings; current
settings were not re-audited in this triage. That failed notice delivery does
not negate independent consumer adoption.

The owner-requested dev4 change list was delivered manually to all three host
proposal PRs on 2026-10-22; see the [delivery record](releasing.md#current-activation-boundary).
The old failed delivery job is not automatic pending work: retrying it requires
a separate owner decision because its branch-based deduplication does not detect
those manual proposals.

The [2026-10-22 triage and release plan](requests/2026-10-22-triage-and-release-plan.md)
records PR #20 and issues #9, #17, #21 and #5. PR #20 is a wording correction
with successful package/API CI. At that checkpoint instance-location diagnostics
were an optional follow-up; published dev7 now supplies them and issue #9 is
closed/completed, as recorded above. The schema identity, acceptance contract
and extraction boundaries are unchanged. Documentation corrections alone do not require a new runtime
release. The separate dev5 runtime candidate is described above; this triage
section does not itself authorize publication or installation.

## Roster instance location — published dev7

The owner confirmed issue #9 implementation on October 23 after the latest
unresolved-work briefing. The existing PR23 branch is reconciled with published
dev6 main `1872227`. The
[reviewed design](superpowers/specs/2026-10-22-roster-instance-location-design.md)
and [single-unit plan](superpowers/plans/2026-10-22-roster-instance-location.md)
specify issue #9's additive `RosterError.instance_path` property. Published dev7
implements the property with same-selected-error tuple copying and preserves
existing validation and diagnostics. Formal design review completed `AGREED` with
matching integrity; the separate Astra comparison found no material defect.
The [source verification record](verification/2026-10-23-roster-instance-location.md)
records local evidence. [PR #23](https://github.com/codefoundry-io/triad-dispatch-lib/pull/23)
carries exact-commit package, CI, implementation review, admission and
publication evidence; it merged at `62c3a741b729c6359cc5079a0306fad1fdd1fac8`.
The preceding metadata-only
obstacle is historical following the approved dev5/dev6 library behavior and
Codex 0.2.564 deployment; its old round still supplies no admission credit.
Codex 0.2.565 and Claude 0.2.1987 adopted the typed locations. AGY remains a separate follow-up.
Issue #9 is complete; issues #17, #21 and #5 retain their separate dispositions.

## Historical checkpoints through 2026-10-16

The sections below retain their original slice-time evidence and pending-work
language. They are historical records, not the current adoption/release state;
use the section above and its dated plan for continuation.

## Public API compatibility: implementation candidate

PR #14 merged as `087af94a7078de0ae9701fb057840b5492f51f66` and
[v0.1.0.dev4](https://github.com/codefoundry-io/triad-dispatch-lib/releases/tag/v0.1.0.dev4)
is published with wheel, sdist and release manifest after all four native release
verification jobs passed. Delivery notices failed because the App settings remain
unconfigured; no host adoption is claimed. The dated audit below is historical.

The [compatibility gate](api-compatibility.md) establishes dev4 as the first floor,
uses locked Griffe for root-export structural comparison, and runs representative
public consumer checks against source, unpacked sdist and installed wheel.
Runtime, schema and prompt bytes remain the released dev4 bytes. Local verification
and controls are candidate evidence; exact-head native CI and the project formal
review remain separate gates before integration.

## Release delivery: implementation candidate

The resumed [release-delivery plan](superpowers/plans/2026-10-16-release-update-prs.md)
provides immutable artifact manifests, idempotent update proposals for the two
host repositories, a reusable exact-commit native CI workflow and source release
publication with a separate scoped GitHub App delivery token. The
[operator guide](releasing.md) covers configuration, publication, retry and
preview; the [consumer guide](installing.md) covers GitHub Release discovery,
exact wheel/sdist/manifest acquisition, verified library installation and
platform dependencies. The owner's subsequent scope correction supersedes the
earlier host installation/update requirement: this repository distributes the
library and release notices; consuming projects own integration and deployment.
The candidate normalizes sdist build metadata before extraction/rebuild and
refuses differing published bytes. Source tests and workflow checks are local
candidate evidence; exact-head native CI and formal review remain separate.

The 2026-10-16 read-only audit found no library releases or the required
`TRIAD_RELEASE_APP_ID`/`TRIAD_RELEASE_APP_PRIVATE_KEY` settings in accessible
repository/organization Actions scopes; App existence itself was not inspected.
Activation remains pending. No credentials were registered, no test releases or
host PRs were sent, and no new host adoption or installed behavior is claimed.

## Minimal adoption follow-ups: implementation candidate

The owner requested a minimal design and formal three-family review after
triaging PRs #8/#11/#12 and issues #9/#10 against main `dac1af6`. The
[candidate design](superpowers/specs/2026-10-16-minimal-adoption-followups-design.md)
defines safe roster diagnostics, a transport-shape API and bounded corrections
to attributed evidence. The owner subsequently approved minimal implementation,
both Minor regressions/documentation, the same review composition and GitHub updates.
Host installation, classifiers and model selection stayed guidance at this checkpoint. The later issue #5 disposition appears above.
The separate release-update-PR work was subsequently resumed, as recorded above.
Review uses the project profile, authorized official web research and 2400-second
budgets; a plan result does not replace implementation verification.

The corrected candidate completed R2 `20261016-lib-minimal-plan-r2-e3b5e7` with
`AGREED`: Opus, Sol and Argon approved, and the separate Astra comparison found
no actionable defect. The [review record](verification/2026-10-16-minimal-adoption-design-review.md)
captures R1 corrections and two accepted R2 implementation checklist details:
the concrete `anyOf`/`.missing=None` residual and PR #12 rule-text consistency.
The reviewed design is unchanged after collection. The implementation adds
`RosterError.path/.missing/.document`, `validate_transport_receipt` and
`ReceiptError`, with a verified runtime receipt bundle. Both checklist cases have
dedicated regressions and documentation. Issue #9 remains partial; arbitrary-key
names and input pointers are not added. No host adoption or release is claimed.
See the [implementation plan](superpowers/plans/2026-10-16-minimal-adoption-followups.md),
[contribution dispositions](requests/2026-10-16-adoption-followups-disposition.md)
and [verification record](verification/2026-10-16-minimal-adoption-followups.md).
Exact publication-head CI and formal review outcomes are recorded with the scoped
PR after the candidate freeze; design approval does not certify changed code.
Initial CI exposed a pre-existing fixed-80-ms test observation. The
[bounded correction and negative control](verification/2026-10-16-minimal-adoption-followups.md#ci-discovered-test-observation-correction)
preserve runtime behavior and require fresh complete native CI on the corrected
publication head before the formal review.

## Owner decisions

- Develop the common library in public `codefoundry-io/triad-dispatch-lib`.
- Write the design and implementation plan, then proceed.
- Preserve host-owned native execution and the shared specification authority.
- Consolidate the shared specification with this library; keep Claude and Codex
  distribution independent and record their adoption separately.
- Support configurable Codex, Claude, Gemini CLI and AGY entries, including all
  four together. The Codex-first tests do not limit the product's supported scope.
- Keep implementation and integration tests in this library repository; existing
  consumer repositories remain read-only references until their separate ports.
- Preserve the existing Gemini workaround. The owner reports that 0.63.0
  non-interactive plan execution did not work adequately and has no available
  verification path; do not replace or retest that path as part of this work.
- Exclude MCP-based implementation candidates. Keep `openai-codex` as a deferred
  TODO after authentication/file-access research; spike the other CLI candidates
  here without adopting new runtime defaults.
- Trial this project's reviews with Argon/high, Sol 6.1/xhigh and Opus 5.5/xhigh
  as three required entries, plus a separate Astra/high comparison without a
  vote. This is a project override, not a host-distribution or workspace default.
  See [review profile](review-profile.md) and its separate setup evidence.

## Current adoption-observability slice (2026-10-15)

Library [PR #2](https://github.com/codefoundry-io/triad-dispatch-lib/pull/2)
merged at `ee8b4b4ab3c1440788733931874047a1821ee08e`. R5 ended `AGREED` on
exact reviewed head `830942e05d3681e7ded04a91d60850d18ea00d10`; the subsequent
[main CI run 38690043657](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/38690043657)
succeeded. This records library integration, with release and new host adoption
remaining separate. Earlier round records below retain their historical meaning.

Library PR #1 merged at `9489543ee24f338e9c6d0e3b032a1aa389986429`, with the
reviewed `2d1e62e7` tree unchanged. Codex PR #44 merged and independently
released v0.2.561 using vendored library dev3. Claude adoption remains planned;
its PR #2 scratch scripts, captured outputs and input hashes are now published,
while matching host inputs remain unpublished and independent reproduction is
incomplete. Older candidate/no-adoption statements below describe their dated slices.

The owner approved PR #2 corrections and additive L2/L7 development. The
[design](design/2026-10-15-adoption-observability.md) and
[plan](superpowers/plans/2026-10-15-adoption-observability.md) bound this dev4
slice to safe admission locations, optional clause manifests and adoption docs.
L10 keeps existing dependency floors; L11/L12 clarify selective use. Other
requests remain design work. No consumer or provider defaults change.
The [local verification record](verification/2026-10-15-adoption-observability.md)
records 952 source and 952 archive tests on each of Python 3.12/3.14, all four
installed-wheel drivers and new API probes. Concurrent Claude documentation
amendments and their provenance remain in the
[request sync record](verification/2026-10-15-provenance-request-sync.md). The
owner subsequently approved the [remaining adoption APIs](design/2026-10-15-adoption-apis.md):
`merge_roster`/`validate_resolved` are implemented, and safe `.missing` diagnostics
now accompany selected canonical required violations. Arbitrary duplicate
`.member` disclosure is declined; the host retains its strict-parser deviation.
The [boundary proposals](design/2026-10-15-adoption-boundary-proposals.md) retain
the other request boundaries. Task 2 scoped checks passed 127 diagnostics/verdict/
parser tests and then 160 replay/diagnostics/verdict/parser tests, including the
wrong-diagnostic driver control. The combined
[verification record](verification/2026-10-15-adoption-apis.md) records 1020 source
and 1020 archive passes on each local Python 3.12/3.14, all four installed-wheel
drivers per version and the new API assertions. Exact-head native CI and formal
review follow the documentation-only recording commit and are retained with
draft PR #7. Keep dev4 unpublished and source-pinned.
Host adoption, release and merge remain separate. The merged review/CI evidence
does not transfer to changed bytes.

R1 (`20261015-lib-observability-r1-fcb113`) completed `BLOCKED` on `2eff9d0`
after all four native CI jobs passed 952 source/archive tests and four wheel
drivers. Five verified documentation findings now receive bounded corrections:
README/migration adoption status, exact schema diagnostic-path semantics,
exception-internal privacy limits, and historical/released B wording. No runtime,
schema, prompt or dependency changes result. See the
[R1 record](verification/2026-10-15-adoption-observability.md#r1-documentation-corrections).
The exported round's votes do not transfer; new exact-head CI and complete
Opus/Sol/Argon review with separate Astra comparison follow the corrected bytes.

R2 (`20261015-lib-observability-r2-b1a9fc`) ended `INCOMPLETE` on `bc817ca`:
Opus and Sol approved, but Argon returned no verdict after reaching its individual
quota. All producers terminated before export and cleanup. Four nonblocking
documentation findings receive bounded corrections; see the
[R2 record](verification/2026-10-15-adoption-observability.md#r2-documentation-corrections-and-incomplete-review).
Native CI on `bc817ca` passed all four source/archive/wheel jobs. That evidence
does not complete the missing review. Corrected bytes require new exact-head CI
and a fresh complete project review after provider recovery.

R3 (`20261015-lib-observability-r3-b3136c`) completed `AGREED` on `5f90238`
with all three required approvals and no actionable Astra comparison finding.
Argon completed successfully after quota recovery. The
[R3 record](verification/2026-10-15-adoption-observability.md#r3-documentation-corrections)
records bounded documentation corrections and the optional typing disposition.
Corrected-byte CI and complete review outcomes will be retained with PR #2.

## Project review setup

Shared specification and implementation authoring already lives in this
repository. At the 2026-10-14 setup, the Codex host had a separate source-adoption
candidate; it has since released v0.2.561 with library dev3, as recorded above.
The earlier no-adoption statements below retain their dated release/installation
boundaries. Claude's port remains separately owned.
This project profile uses existing Codex host v2 configuration and does not move
provider execution or model defaults into the shared library implementation.
The project roster is installed locally. Source/installed host resolution and
provider-free adapter preparation pass; 64 focused tests and fresh Sol/Astra
instruction probes pass. See [setup evidence](verification/2026-10-14-review-profile.md)
for identities and limits. Those setup probes are not formal review evidence.

## Review corrections (2026-10-14)

The first complete project review, `20261014-lib-spec-r1-5754af`, admitted all
three required results and ended BLOCKED: Sol requested fixes; Opus and Argon
approved. Separate Astra comparison independently found the cancellation defect.
The owner approved both reproduced corrections and the adoption/documentation work.

The native test driver now waits for terminal acknowledgement even if publishing
cancellation fails. The shared coordinator reaps a created callback when wait setup
raises, including an overflowing timeout. Regression cases cover these
paths; canonical schemas, dependencies and provider defaults are unchanged.
The [conformance map](../spec/reference/library-conformance.md) and
[adoption contracts](host-adoption.md#required-adapter-contracts) identify AGY
recovery, host-fault and unextracted classifier responsibilities.

All project review entries now allow 2400 seconds, with the same parent-observed
Astra budget. Current verification and re-review evidence belongs to this
correction snapshot; the 633-test consolidation results below remain historical.
See [correction verification](verification/2026-10-14-review-corrections.md)
for the measured results, review dispositions and platform limits.

The complete R2 review, `20261014-lib-spec-r2-917b20`, remained BLOCKED: Sol
found a neighboring malformed-receipt custody path; the separate Astra review
found timestamp overflow escaping cleanup. Both original corrections were
confirmed. The follow-up preserves a published request until valid terminal
acknowledgement, retains first-refusal evidence, and separates terminal custody
from response admission. These changes remain in repository test support.
The pre-R3 correction source and unpacked-sdist suites each passed 654 tests on
macOS/Python 3.12.13; authoring/generation and four installed-wheel verification
paths pass. Corrected-byte Ubuntu execution remains unrun. The linked correction
record identifies the measured artifacts and the documentation-only recording
boundary.

R3 also completed all three entries and remained BLOCKED for receipt readiness
stat/lstat errors escaping custody. That complete observation boundary is now
corrected with ten RED/GREEN regressions. The subsequent four-way
[specification/interface audit](verification/2026-10-14-spec-contract-audit.md)
found a separate pre-publication cyclic-path refusal gap, corrected with eight
RED/GREEN cases. Eight controlled callback races also verify documented
cancellation/ContractError precedence without production changes.
The [current API contract](../spec/reference/library-api.md) inventories all 27
exports; the conformance map assigns all 33 active normative groups and the case
map gives all 58 actual cases an explicit disposition. Final source and unpacked
sdist suites each passed **680 tests**, with all four installed-wheel checks,
authoring/generation, links and interface-map checks passing. See the correction
record for measured hashes and the documentation-only recording boundary.
R4 (`20261014-lib-spec-r4-bf8144`) completed with all three required reviewers
returning `SAFE TO MERGE`; collection was `AGREED`. The separate Astra comparison
found no concrete blocker. Two remaining Minor CLI-input issues were retained:
oversized native-driver timeout integers and cyclic paths at CLI argument
resolution. The owner authorized both corrections, regressions, native Ubuntu
source/package verification and another complete review. These results do not
certify host-only case axes. See the [Minor correction record](verification/2026-10-14-cli-input-corrections.md)
for the new verification boundary and current evidence.

The original two Minor corrections passed 686 source/sdist tests locally and
on native Ubuntu/macOS CI at `174bf13`. R6 then completed `AGREED`, with three
nonblocking neighboring CLI findings. Their bounded corrections now pass 700
source/sdist tests locally and all four installed-wheel checks; focused Python
3.13 checks also pass without changing the 3.12 project baseline. The linked
Minor correction record identifies exact measurements. R6 approval does not
transfer to these changed bytes; current native CI and fresh review outcomes
are recorded with the owner-managed round evidence and PR.

R8 (`20261014-lib-spec-r8-a49108`) completed `AGREED` on `00ed792`, with native
Ubuntu/macOS Python 3.12 CI passing 700 source and 700 archive tests per runner.
The owner then authorized its three nonblocking follow-ups: automated public-help
coverage, exception-preserving receipt readiness on Python 3.14, and per-call
import-verifier loading. The [Python 3.14 follow-up record](verification/2026-10-14-python314-followups.md)
tracks these changes, regression evidence and the expanded native CI matrix.
Local Python 3.12.13 and 3.14.6 each pass 704 source and 704 sdist tests, all four
installed-wheel paths, authoring/assets and interface-map checks. A pre-existing
decoder test's interpreter-dependent depth assumption was corrected without
changing the library contract. Exact-head CI and review outcomes are retained
with the owner-managed evidence and draft PR after this source record.
The default development interpreter remains Python 3.12; a new complete review
must assess the corrected bytes.

R9 completed AGREED on `6f790f6`; native Ubuntu/macOS Python 3.12/3.14 CI passed
704 source and 704 archive tests in all four jobs. The same follow-up record
documents two neighboring Minor corrections from that round: test-local color
isolation and per-run native preflight helper reuse with unchanged freshness
checks. R9 was exported/cleaned before edits; changed bytes require fresh evidence.
The follow-up source and sdist each pass 706 tests on local Python 3.12.13 and
3.14.6, with all four installed-wheel checks. Exact-head CI and the next complete
review are recorded externally after this documentation-only result update.

R10 (`20261014-lib-spec-r10-9218dc`) completed AGREED on `3ad33e8`, with all
three required reviewers approving and no Astra comparison finding. Native CI
run 38591880134 passed 706 source and 706 archive tests plus four installed-wheel
checks in all four Python/platform jobs. Opus retained a stale case-map evidence
link/line-anchor Minor and an isolated-interpreter color hardening suggestion.
The case map now uses the current-status entry point and named workflow steps;
actual `-I` forced-color reproduction drives the bounded test correction in the
same [follow-up record](verification/2026-10-14-python314-followups.md).
The completed round was exported and cleaned before edits. Changed bytes need
new exact-head CI and a fresh complete review, recorded with the draft PR.

R11 (`20261014-lib-spec-r11-63f374`) completed AGREED on `c7bf2bc` after
[native CI run 38595740079](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/38595740079)
passed 706 source and 706 archive tests plus four installed-wheel checks in all
four Python/platform jobs. Opus retained one C68 test-path Minor; Sol, Argon
and the separate Astra comparison found no actionable defect. The completed
round was exported and cleaned. The C68 reference now includes `spec/tests/`;
an independent static audit found no additional invalid file-qualified test
references in either coverage map. This documentation-only correction changes
no runtime, test or normative case. New exact-head verification and full review
follow, with outcomes retained beside the draft PR.

R12 (`20261015-lib-spec-r12-9cedd4`) completed AGREED on `8ceaa7d`; Astra
again reported no actionable defect. Three Minor findings led to bounded
follow-ups: error-preserving receipt checks before request publication, explicit
C12/C14 schema-test references and CI checkout identity. The expanded static
table audit resolves all 184 explicit/shorthand references. Earlier R9–R12 CI
used merge commits with tracked trees verified identical to the reviewed heads;
the workflow now selects and asserts the actual head SHA. The
[R12 verification record](verification/2026-10-15-review-closure.md) preserves
the correction, historical identity qualification and verification boundaries.
The same-class audit also reproduced and corrected suppressed status errors in
native artifact reuse and generator symlink checks, with preservation regressions
on both Python versions. Shared-library interfaces and payload bytes are unchanged.

R13 (`20261015-lib-spec-r13-dcf36d`) completed BLOCKED on `d9d0055`, despite
all four native CI jobs passing 723 source/archive tests on the asserted head.
Sol, Opus and the separate Astra comparison identified suppressed directory
enumeration in the generator. External tests reproduced outside-sentinel writes
with scan errors and an actual non-listable directory on both Python versions.
Opus's separate `regular()` suggestion also reproduced under Python 3.14
non-following syscall-error injection. Bounded corrections and regressions
continue under the owner's quality-convergence authorization; the
[quality verification record](verification/2026-10-15-review-closure.md#r13-directory-inventory-and-regular-file-diagnosis)
separates these observations from real-provider guarantees. Changed bytes
require new source/package verification, native CI and a complete fresh review.
The bounded corrections add 37 regressions. Local Python 3.12.13 and 3.14.6
each now pass 760 source and 760 archive tests plus all four installed-wheel
checks; all 184 scoped table references resolve. Native CI and fresh review
outcomes for the committed snapshot are recorded externally after source freeze.
Before review, the same check at symlinked ancestors also exposed non-strict
resolution hiding injected errors on both interpreters. Strict resolution and
three added cases close that canonical-path boundary. Final local suites pass
763 source/archive tests each, all four wheel paths and 184 reference checks.
The preceding `f9f0367` CI passed 760 tests per source/archive job without skips;
it is retained only as intermediate evidence. Final CI/review follow the new SHA.

R14 (`20261015-lib-spec-r14-aa4570`) completed BLOCKED on `0e7375c`; Sol
required a remaining generator output-root observation correction. Opus and
separate Astra independently found the same gap and non-strict resolution at
context/run-parent boundaries. Opus also identified missing links to the newest
regressions in the conformance map. All four native CI jobs at this exact head
passed 763 source/archive tests without skips and all four wheel paths
([run 38613737116](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/38613737116)).
The round is exported and cleaned. Focused reproduction, bounded corrections
and traceability updates continue under the owner's existing authorization;
the [R14 closure record](verification/2026-10-15-review-closure.md#r14-output-root-and-canonical-input-boundaries)
distinguishes injected faults, side effects and verification limits. A fresh
complete review is required after the changes.
The corrections add 28 regression cases. Local Python 3.12.13 and 3.14.6 now
each pass 791 source and 791 unpacked-sdist tests plus all four installed-wheel
paths; all 193 scoped references resolve, including the newly linked tests.
Committed-head CI and fresh review outcomes remain external post-freeze evidence.

R15 (`20261015-lib-spec-r15-d50127`) completed AGREED on `10f1795`, with all
three required reviewers SAFE. Its [native CI](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/38617685314)
passed 791 source/archive tests without skips in each of four jobs and all four
wheel paths. Remaining nonblocking findings concern authoring reference link
observation and native run-parent errno diagnostics; separate Astra also found
the authoring gap. Both receive bounded reproduction and regression coverage
under the owner's quality-continuation instruction. See the
[R15 correction record](verification/2026-10-15-review-closure.md#r15-authoring-reference-and-run-parent-diagnostics).
The corrections also preserve the same status errors at canonical file/context
and authoring type checks. They add 22 regression cases; local Python 3.12.13
and 3.14.6 each pass 813 source/archive tests plus all four installed-wheel paths.
All 198 scoped test references resolve. Committed-head native CI and fresh review
outcomes remain recorded externally after source freeze.

R16 (`20261015-lib-spec-r16-b81fbc`) completed AGREED on `89504be`; all
three required entries were SAFE. Sol, Argon and the separate Astra comparison
reported no new findings. Its [native CI](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/38621985362)
asserted the actual head/tree and passed 813 source/archive tests without skips
in all four jobs, plus all installed-wheel paths. Opus retained a CLI interrupt
custody Minor and generator-diagnostic/case-insensitive-name suggestions.
The round was exported and cleaned. Bounded reproduction and corrections
continue under the existing quality-convergence instruction; see the
[R16 closure record](verification/2026-10-15-review-closure.md#r16-cli-interruption-and-portable-preflight).
The corrections add 34 regressions. Local Python 3.12.13 and 3.14.6 each pass
847 source/archive tests and all four installed-wheel paths; 203 scoped
test references resolve. Native CLI interruption now retains the inner process
until acknowledgement, and portable name preflight precedes artifact creation.
Generator following-status errors retain their errno at every original query.
Actual committed-head native CI and fresh review outcomes are recorded externally.

R17 (`20261015-lib-spec-r17-855a0c`) completed AGREED on `ef748ee`; all
three required entries were SAFE. Sol, Argon and separate Astra found no new
issues. [Native CI](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/38627294936)
asserted the actual head/tree and passed 847 source/archive tests without skips
in all four jobs. Opus identified a synthetic self-test interruption Minor.
The round was exported and cleaned. The bounded correction keeps the synthetic
receipt supervisor alive until the current scenario finishes, then propagates
cancellation and cleans its temporary directory. Shared runtime and supervised
native contracts are unchanged. See the
[R17 closure record](verification/2026-10-15-review-closure.md#r17-synthetic-self-test-interruption).
Five new regression cases pass; local Python 3.12.13 and 3.14.6 each pass 852
source/archive tests plus all four installed-wheel paths. The conformance audit
resolves 204 scoped references. Actual committed-head CI and the next complete
review remain separately recorded post-freeze evidence.

R18 (`20261015-lib-spec-r18-aa827a`) completed AGREED on `809b056`; all
required entries returned SAFE. Opus, Argon and separate Astra had no new
findings. [Native CI](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/38631461513)
asserted that exact head/tree and passed 852 source/archive tests without skips
in all four jobs. Sol identified a distinct synthetic publication-failure
Minor, subsequently reproduced with source unchanged. The round was exported
and cleaned. The follow-up gives the self-test explicit task ownership and
fake-only abort/drain on producer error, preserving the original error and
the configured native acknowledgement requirement. See the
[R18 closure record](verification/2026-10-15-review-closure.md#r18-synthetic-publication-failure).
Twelve additional cases pass. Local Python 3.12.13 and 3.14.6 each pass 864
source/archive tests and all four installed-wheel paths; 206 scoped references
resolve. Exact committed-head CI and the next complete review remain external
post-freeze evidence.


## Consolidation slice (historical verification)

The unpublished development package is `0.1.0.dev3`. The shared specification
is consolidated under canonical `spec/`; runtime schemas/prompts generate the
same eight payload bytes with three content-addressed, six-field manifests.
Import commit/hashes remain ancestry in `spec/import-origin.json`, separate from
current content IDs. Python 3.12, current dependencies, all four routes and native
callback interfaces are preserved. Root pytest discovers both test suites.

Local macOS 26.6.2 ARM64 / Python 3.12.13 verification passes 633 combined tests,
the authoring checker and generator check. The dev3 sdist includes canonical
sources, tests/checkers and TOML inputs; unpacked-sdist verification and its
rebuilt wheel pass the same tests and four isolated synthetic drivers. See
[consolidation evidence](verification/2026-10-13-spec-library-consolidation.md)
for artifact identities, RED/GREEN and limits. Both task reviews and the final
whole-branch review approved `3bcb0da` with no open findings.
[Committed-head CI](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/38287530518)
passed on Ubuntu 24.04 x86-64 and macOS 15 ARM64: each runner passed 633 source
and 633 unpacked-sdist tests, authoring/generator checks and all four isolated
installed-wheel drivers. The [draft PR](https://github.com/codefoundry-io/triad-dispatch-lib/pull/1)
is updated. No new real-provider observation is claimed for this migration.

Repository cutover awaits PR merge and the [old-spec notice](../spec/MIGRATION.md).
Neither host has adopted this package; [host adoption and independent releases](host-adoption.md)
are separate scoped work. No merge, publication, global install, host port or
remote retirement is claimed.

## Previous dev2 slice (historical evidence)

The unpublished development package `0.1.0.dev2` implements strict original-JSON
admission, canonical named roster resolution, all four route prompt profiles on
hosts A/B, supported carrier extraction, unanimous agreement and bounded async
host callbacks with separate investigations. Canonical assets retain spec pin
`fcd96a15d18f3131c1f0111bdb10c3faceae34f8`; Python 3.12 remains the baseline.

Work remains on `codex/strict-v2-admission` in
[draft PR #1](https://github.com/codefoundry-io/triad-dispatch-lib/pull/1).
The current repository-only supervised callback driver is implemented at
`9d6f8a0`. Local source/sdist suites each pass 399 tests. Six fresh native Codex
responses passed through installed dev2 callbacks: three unanimous safe reviews,
one admitted negative review that blocks agreement, and two ordinary perspective
investigations without ballots. Formal and investigation callbacks both observed
peak concurrency two; native tool snapshots separately observed overlapping
children. Details and capture limits are in
[native callback verification](verification/2026-10-12-native-codex-callbacks.md).
Task and final whole-branch reviews have no open findings. Reviewed head `99e8e7f`
passed [native CI](https://github.com/codefoundry-io/triad-dispatch-lib/actions/runs/38222619438)
on Ubuntu 24.04 x86-64 and macOS 15 ARM64: source/sdist each 399 tests per runner
plus all four isolated installed-wheel drivers. CI uses synthetic responses;
actual native Codex observations above were performed on local macOS.
The [actual native lifecycle follow-up](verification/2026-10-12-native-codex-lifecycle.md)
adds three Codex child runs through the same installed wheel: timeout interruption,
repeated parent cancellation with awaited cleanup and no queued dispatch, and a
valid late affirmative response that remains timed out and cannot approve.
Two children reached observed `interrupted` state and one completed. This closes
the earlier actual-Codex lifecycle test gap on macOS; backend process termination,
Ubuntu native-agent behavior and existing consumer adoption remain unmeasured.
The [previous four-route verification](verification/2026-10-12-four-route-core.md)
records the earlier 364-test native CI baseline.
Earlier 157-test CI and fresh Codex observations describe the historical
[previous slice](verification/2026-10-12-lib-only-codex-integration.md), not this build.
Installed synthetic replay does not establish real provider success or host adoption.

- [Four-route design](design/2026-10-12-configurable-four-leg-library.md)
- [Four-route execution plan](superpowers/plans/2026-10-12-four-route-core.md)
- [Native callback verification plan](superpowers/plans/2026-10-12-native-codex-callbacks.md)
- [Original admission design and API](design/2026-10-12-v2-admission.md)
- [Original admission execution plan](superpowers/plans/2026-10-12-v2-admission.md)
- [Original research](research/2026-10-12-shared-library-assessment.md)
- [Prompt smoke design](design/2026-10-12-codex-prompt-smoke.md)
- [Prompt smoke execution plan](superpowers/plans/2026-10-12-codex-prompt-smoke.md)
- [Library-only integration plan](superpowers/plans/2026-10-12-lib-only-codex-integration.md)

## Next slices

The common four-route core and repository-only native callback harness are
implemented. Consumer adoption and optional
transport experiments require separate scoped work. See the
[design direction](design/2026-10-12-configurable-four-leg-library.md).

The [CLI feature assessment](research/2026-10-12-cli-feature-assessment.md)
compares official current documentation/releases with installed versions and
the existing B wrappers. It identifies optional transport experiments and
already-adopted capabilities. This research changes no runtime code, package
dependencies, spec pin or installed CLI. Current implemented common capabilities
are listed above.
The follow-up authentication check found the installed CLI reports ChatGPT
login. Official documentation supports ChatGPT OAuth and API-key authentication
for the app-server used by the Python SDK; SDK reuse on this machine has not
been executed. The Gemini replacement candidate is withdrawn by owner direction.

The [follow-up CLI spikes](research/2026-10-12-cli-feature-spikes.md) record
Codex offline configuration behavior, one quota-blocked Claude request, three
AGY startup validations and 13 passing synthetic Gemini envelope cases.
Claude's failure combined a success subtype with explicit error fields and exit
1; terminal checks must precede admission. AGY rejected the bare primitive name
`string` as invalid JSON and an array-root schema as requiring an object.
Neither result supports changing permission defaults or deleting process
cleanup. `openai-codex` remains a TODO, not the next experiment or a prerequisite
for four-route core work. No Ubuntu provider run or successful live schema-output
run is claimed by these spikes.

Consumer adoption is separate: thin host adapters consume the common core and
retain native execution. Existing host tests/bootstrap are not part of this
library test plan. Classification follows measured typed carriers and the latest
shared contract, without automatic full-CLI retries.

## Boundaries

Historical boundary for the 2026-10-15 slice: Codex v0.2.561 independently adopted
dev3 after library PR #1 merged; Claude adoption and adoption of that dev4 slice
remained separate work at that checkpoint. See
[Current release and follow-ups](#current-release-and-follow-ups) for later
release and recorded adoption evidence.
The earlier Codex integration experiment used parent-dispatched native children;
the library and driver do not spawn native agents or provider processes. This
slice performs no consumer update, global installation, package-index publication
or final merge.
Platform proof covers only the combinations measured in the linked verification
records and exact-head CI evidence; a configured matrix alone is not proof.
The historical library slices above used ordinary independent Codex review;
they do not become formal TRIAD admission under the newly selected project
profile. Consumer adoption requires separate scoped work.
