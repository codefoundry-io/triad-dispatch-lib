"""Record integrity of the case corpus and the shared development log (one id, one row)."""

import json
import re
from collections import Counter
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def cases():
    return {case["id"]: case for case in json.loads((ROOT / "cases/cases.json").read_text())["cases"]}


def test_library_coverage_maps_each_case_once():
    coverage = (ROOT / "reference/library-case-coverage.md").read_text()
    mapped = Counter(re.findall(r"^\| (C\d+)\b", coverage, re.M))
    assert mapped == Counter(cases().keys())


def test_dev_log_ids_are_unique_and_increasing():
    # Ids held by other unpublished spec branches leave gaps (authoring/shared-dev-log.md).
    ids = [int(n) for n in re.findall(r"^\| DL-(\d+) \|", (ROOT / "authoring/shared-dev-log.md").read_text(), re.M)]
    assert ids == sorted(set(ids))


def test_dev_log_rows_name_existing_cases():
    known = cases()
    for row in re.findall(r"^\| DL-\d+ \| ([^|]+)\|", (ROOT / "authoring/shared-dev-log.md").read_text(), re.M):
        for case_id in re.findall(r"C\d+", row):
            assert case_id in known, (case_id, row)


def test_c66_sealed_attempt_case_is_owned_by_review_lifecycle():
    case = cases()["C66"]
    assert case["surface"] == "review-lifecycle"
    assert "R-BIND" in case["rule"]
    assert case["tests"].get("A", "").strip() and case["tests"].get("B", "").strip()


def test_c68_threat_model_case_cites_its_rule():
    case = cases()["C68"]
    assert "R-THREAT" in case["rule"]


def _footer_ids(label):
    text = (ROOT / "authoring/shared-dev-log.md").read_text()
    line = next(l for l in text.splitlines() if l.startswith(label))
    return set(re.findall(r"DL-\d+", line))


def _status_ids(pattern):
    ids = set()
    for line in (ROOT / "authoring/shared-dev-log.md").read_text().splitlines():
        m = re.match(r"^\| (DL-\d+) \|", line)
        if m and re.search(pattern, line.rstrip().rstrip("|").rsplit(" | ", 1)[1]):
            ids.add(m[1])
    return ids


def test_dev_log_footer_matches_the_status_cells():
    assert _footer_ids("Rows with B work open:") == _status_ids(r"OPEN \(B")
    assert _footer_ids("Rows with A work open:") == _status_ids(r"OPEN \(A")
    assert _footer_ids("Checks suggested for A:") == _status_ids(r"CHECK-A")
    assert _footer_ids("Checks suggested for B:") == _status_ids(r"CHECK-B")
    assert _footer_ids("Rows awaiting the owner:") == _status_ids(r"(?:^|; )OWNER")


def _vendor_lines():
    return json.loads((ROOT / "contracts/vendor-failure-lines.json").read_text())["lines"]


def _check_model_refusal_measurement_claims(rules, rows):
    # Only the two measurement forms at issue in PR #12; not a prose audit/classifier.
    claims = re.findall(
        r"`contracts/vendor-failure-lines.json` holds "
        r"(no measured [^.;]+? model-refusal sentence yet|"
        r"the measured [^.;]+? refused-model sentences)", " ".join(rules.split()))
    assert claims, "missing model-refusal measurement statement"
    measured = {row["cli"] for row in rows
                if row["token"] == "config-conflict" and "model" in row["match"]}
    for claim in claims:
        for cli in re.findall(r"\b(?:agy|codex|gemini)\b", claim):
            assert (cli in measured) == (not claim.startswith("no ")), (cli, claim)


@pytest.mark.parametrize("cli", ["agy", "codex", "gemini"])
@pytest.mark.parametrize("claims_measured", [False, True])
def test_model_refusal_measurement_claim_controls(cli, claims_measured):
    # Catch PR #12's unsupported measurement claim and the inverse stale "none" claim.
    claim = (f"the measured {cli} refused-model sentences" if claims_measured
             else f"no measured {cli} model-refusal sentence yet")
    rules = f"`contracts/vendor-failure-lines.json` holds {claim}"
    rows = [{"cli": cli, "token": "config-conflict", "match": "model is not supported",
             "line": "Model is not supported", "carrier": "test-only stderr", "observed": "test-only"}]
    _check_model_refusal_measurement_claims(rules, rows if claims_measured else [])
    with pytest.raises(AssertionError, match=cli):
        _check_model_refusal_measurement_claims(rules, [] if claims_measured else rows)


def test_live_model_refusal_measurement_claims_match_vendor_rows():
    _check_model_refusal_measurement_claims(
        (ROOT / "reference/review-rules.md").read_text(), _vendor_lines())


def test_pr12_measured_claim_needs_both_cli_rows_not_capacity_or_other_config():
    rules = ("`contracts/vendor-failure-lines.json` holds the measured agy and codex "
             "refused-model sentences (rows observed on test-only versions)")
    agy = {"cli": "agy", "token": "config-conflict", "match": "invalid model selection",
           "line": "Invalid model selection", "carrier": "test-only stderr", "observed": "test-only"}
    codex = {"cli": "codex", "token": "config-conflict", "match": "model is not supported",
             "line": "Model is not supported", "carrier": "test-only stdout JSONL", "observed": "test-only"}
    _check_model_refusal_measurement_claims(rules, [agy, codex])
    with pytest.raises(AssertionError, match=r"^\('codex',"):
        _check_model_refusal_measurement_claims(rules, [agy])
    with pytest.raises(AssertionError, match=r"^\('agy',"):
        _check_model_refusal_measurement_claims(rules, [codex])
    with pytest.raises(AssertionError, match=r"^\('agy',"):
        _check_model_refusal_measurement_claims(rules, [
            {**agy, "token": "capacity"}, {**agy, "match": "invalid configuration"}, codex])


def test_vendor_failure_rows_match_their_own_sentence_with_a_known_token():
    # R-CLASSIFY: each row's lowercase match part is part of its sentence, and its token is a contract token.
    tokens = {t["token"] for t in json.loads((ROOT / "contracts/exit-tokens.json").read_text())["tokens"]}
    for row in _vendor_lines():
        assert set(row) >= {"cli", "line", "match", "carrier", "token", "observed"}, row
        assert row["match"] == row["match"].lower() and row["match"] in row["line"].lower(), row
        assert row["token"] in tokens, row


def test_agy_print_timeout_row_is_a_timeout_on_agy():
    # Observed 2026-10-03 on host A: agy returned a partial answer at vendor exit 0 (authoring/shared-dev-log.md DL-62).
    rows = [r for r in _vendor_lines() if "print timeout" in r["line"]]
    assert [(r["cli"], r["token"]) for r in rows] == [("agy", "timeout")]
    assert "[agy] " in rows[0]["carrier"] and "any vendor exit" in rows[0]["carrier"]


def test_codex_incorrect_api_key_row_is_oauth_env():
    # R-AUTH / C37: the measured codex 401 line (host A gate-1 r18, 2026-09-25); no credential text in the row.
    rows = [r for r in _vendor_lines() if "incorrect api key" in r["match"]]
    assert [(r["cli"], r["token"]) for r in rows] == [("codex", "oauth-env")]
    assert "sk-" not in rows[0]["line"]
    # R-CLASSIFY: the measured vendor wording, never the bare phrase the spec and instructions quote.
    assert rows[0]["match"] == "unexpected status 401 unauthorized: incorrect api key"


def test_agy_ai_credits_row_is_a_subscription_cap_from_the_vendor_source():
    # R-CLASSIFY: agy changelog 1.2.15 quotes the sentence for an exhausted plan quota with no AI credits.
    rows = [r for r in _vendor_lines() if r["match"] == "your ai credits balance is too low to continue"]
    assert [(r["cli"], r["token"], r["line"]) for r in rows] == [
        ("agy", "cli-subscription-cap", "Your AI credits balance is too low to continue.")]
    assert "changelog 1.2.15" in rows[0]["observed"] and "not captured" in rows[0]["carrier"]


def test_c31_names_no_claude_cli_route_on_host_a():
    # owner 2026-10-08 (D-OWNER-ANSWERS-20261008 item 2): the claude family runs natively on host A
    assert cases()["C31"]["tests"]["A"].startswith(
        "n/a — host A runs the claude family natively and has no claude CLI route (D-OWNER-ANSWERS-20261008)")


def _rule(anchor):
    text = (ROOT / "reference/review-rules.md").read_text()
    start = text.index(f'<a id="{anchor}"></a>')
    end = text.find('<a id="R-', start + 1)
    return text[start:end]


def test_r_threat_splits_per_folder_from_machine_level_concurrency():
    # owner fact 2026-10-08 (D-CONCURRENCY-FACT-20261008): one folder runs one operation at a time; folders and hosts do not
    rule = _rule("R-THREAT")
    assert "D-CONCURRENCY-FACT-20261008" in rule
    assert "There is no concurrent operation" not in rule
    assert "machine-level" in rule
    assert "D-CONCURRENCY-FACT-20261008" in cases()["C68"]["expected"]


def test_agy_finish_resubmission_is_a_shared_admission_rule():
    # owner 2026-10-08 (D-OWNER-ANSWERS-20261008B item 7): kept on both hosts, written beside the agy admission
    rule = _rule("R-CONTAIN")
    assert "D-OWNER-ANSWERS-20261008B" in rule and "a LATER `finish`" in rule


def _row(dl_id):
    for line in (ROOT / "authoring/shared-dev-log.md").read_text().splitlines():
        if line.startswith(f"| {dl_id} |"):
            return [c.strip() for c in line.strip().strip("|").split(" | ")]
    raise AssertionError(dl_id)


def test_c18_passes_the_google_pin_as_written_with_no_catalog_gate():
    # R-MODEL (owner 2026-09-27, D-RULINGS-20260927B Q10-1): no model-list probe; a refused model is one terminal record
    case = cases()["C18"]
    assert "R-MODEL" in case["rule"]
    assert "catalog" not in case["expected"]
    assert "as written" in case["expected"] and "one terminal" in case["expected"]


def test_no_spec_text_gates_a_model_on_a_catalog():
    # R-MODEL wins over every sentence written before the merge (PR #6)
    rules = (ROOT / "reference/review-rules.md").read_text()
    for stale in ("is validated against the route's catalog", "The catalog call is an authenticated CLI call",
                  "like the catalog call", "A cut-short agy catalog call"):
        assert stale not in rules, stale
    example = (ROOT / "contracts/review-legs.example.json").read_text()
    assert "route catalog" not in example and "recorded catalog" not in example
    assert "adapter catalog resolution" not in (ROOT / "contracts/README.md").read_text()
    models_row = next(r for r in _vendor_lines() if r["match"] == "please sign in to view available models")
    assert "a host reads before a review dispatch" not in models_row["carrier"]
    assert "R-MODEL" in _rule("R-NOCOST")


def test_catalog_gates_on_both_hosts_have_a_row():
    row = _row("DL-116")
    assert "R-MODEL" in row[4] and "_model_catalog_refusal" in row[4] and "_probe_agy_models" in row[4]
    assert "FIXED-A" in row[6] and "FIXED-B" in row[6]
    assert "DL-116" in _row("DL-21")[6]


def test_unmatched_vendor_failure_rows_have_a_row():
    row = _row("DL-117")
    assert row[1] == "C43" and row[2] == "REQ-CUSTODY"
    evidence_and_action = " ".join(row[4:6]).lower()
    assert "you've hit your usage limit" in evidence_and_action
    assert "your ai credits balance is too low to continue" in evidence_and_action
    assert "FIXED-A" in row[6] and "FIXED-B" in row[6] and "CHECK-B" in row[6]
    assert "unmeasured" in row[6].lower()


def test_merged_rows_use_the_current_status_grammar():
    assert "CONFORMS-A" in _row("DL-20")[6] and "pending" not in _row("DL-20")[6]
    assert "D-DELETION-BY-CODE-20261004" in _row("DL-22")[6] and "CHECK-B" in _row("DL-22")[6]
    assert "pending" not in _row("DL-21")[6] and "to decide" not in _row("DL-21")[6]


def test_c12_and_c34_select_claude_by_alias():
    # owner 2026-10-08 (D-OWNER-ANSWERS-20261008 item 17): alias over exact model ID wherever a CLI accepts one
    c12, c34 = cases()["C12"], cases()["C34"]
    assert "claude-opus-5-5" not in c12["expected"] and "`opus` alias" in c12["expected"]
    assert "only where a route takes a full model name" in c12["expected"]
    assert "claude-opus-5-5" not in c34["summary"] + c34["expected"]
    assert "alias" in c34["expected"] and "R-MODEL" in c34["rule"]
    assert "test_C34_opus_55_pin_rejects_provider_selection_of_opus_5" in c34["tests"]["B"]
    assert _row("DL-100")[6].startswith("FIXED-SPEC") and not re.search(r"(?:^|; )OWNER", _row("DL-100")[6])
    assert "C34 test" in _row("DL-114")[5]


def test_host_a_keeps_a_read_only_agy_web_prerequisite_check():
    # owner 2026-10-08 ("읽기 확인만 남김 (권장)"): host A reads the agy settings file only to check the read_url(*) allow
    register = (ROOT / "decisions/owner-register.md").read_text()
    entry = register[register.index('<a id="D-AGY-SETTINGS-UNTOUCHED-20261008">'):]
    entry = entry[:entry.index("<a id=", 10)]
    assert "읽기 확인만 남김 (권장)" in entry and "reads and writes none of" not in entry
    rule = _rule("R-REVIEW-WEB")
    assert "_v2_agy_web_refusal" in rule and "Host A does not check it before a round" not in rule
    assert "reads and writes none of" not in rule and "A recorded limit on A: on a machine without that allow" not in rule
    assert "WITHDRAWN (A" not in _row("DL-58")[6]
    assert "per-round preflight" not in _row("DL-112")[5].split("B:")[0].split("keep")[0]
    assert "no `_agy_settings` import" in _row("DL-112")[5]
    assert "FIXED-B" in _row("DL-107")[6]


def test_shipped_api_key_advice_removal_has_a_host_scoped_record():
    row = _row("DL-118")
    assert "C37" in row[1] and "CLAUDE.recommended.md" in row[4]
    assert "FIXED-A" in row[6] and "CHECK-B" in row[6]


def test_no_host_learns_an_authentication_classification():
    assert "refuses every proposal whose class is `oauth-env`" in " ".join(_rule("R-CLASSIFY").split())
    row = _row("DL-119")
    assert "VENDOR_EXIT_PROPOSAL_CLASSES" in row[4] and "bin/_common.py" in row[4]
    assert "FIXED-A" in row[6] and "IMPLEMENTED-B-CANDIDATE" in row[6]
    assert "full C76 remains partial" in row[6]


def test_a_classifier_proposal_is_verified_on_the_stored_record():
    rule = " ".join(_rule("R-CLASSIFY").split())
    assert "without calling the vendor again" in rule
    assert "classifies the failed run's stored record a second time" in rule
    row = _row("DL-104")
    assert "FIXED-A" in row[6] and "IMPLEMENTED-B-CANDIDATE" in row[6]
    assert "full C76 runtime remains partial" in row[6]


def test_task_blocked_has_one_producer_the_codex_host_claude_wrapper():
    notes = json.loads((ROOT / "contracts/exit-tokens.json").read_text())["notes"]
    note = next(n for n in notes if "`task-blocked` (65) stays" in n)
    assert "promote_claude_extraction" not in note and "DL-110" in note
    assert "the three extractors" not in " ".join(_rule("R-CLASSIFY").split())
    assert "FIXED-A" in _row("DL-110")[6]


def test_agy_153_read_file_is_a_shared_containment_rule():
    # agy 1.5.3 (measured on host A 2026-11-08): a custom agent is offered read_file (Path), never view_file
    rule = " ".join(_rule("R-CONTAIN").split())
    assert "agy 1.5.3" in rule and "`read_file`" in rule and "`Path`" in rule
    assert "C84" in rule and "decisions/2026-11-08-agy-153-toolset.md" in rule
    case = cases()["C84"]
    assert "R-CONTAIN" in case["rule"] and "manage_task" in case["expected"]
    assert case["tests"]["A"].startswith("PASS (host A") and case["tests"]["B"].startswith("PARTIAL")
    assert "tests/test_agy_153_adoption.py" in case["tests"]["B"]
    row = _row("DL-178")
    assert row[1] == "C84" and "FIXED-A" in row[6] and "FIXED-B" in row[6]


def test_agy_min_version_ruling_lets_a_host_require_153_and_tell_older_builds_to_update():
    # owner 2026-11-08 (D-AGY-MIN-VERSION-20261108): no backward compatibility; tell the user to update
    register = (ROOT / "decisions/owner-register.md").read_text()
    entry = register[register.index('<a id="D-AGY-MIN-VERSION-20261108"></a>'):]
    entry = entry[:entry.index("<a id=", 10)]
    assert "하위호환성 유지할거야 업데이트를 요청하고 에러낼거야? 난 그냥 업데이트하라고고지하는게 나을 것 같아" in entry
    assert "leader's reading" in entry.lower() or "Leader's reading" in entry
    rule = " ".join(_rule("R-CONTAIN").split())
    assert "D-AGY-MIN-VERSION-20261108" in rule and ">= 1.5.3" in rule and "update notice" in rule
    assert "tool name conflict" in rule
    assert "오류만 너그럽게 (추천)" in entry and "retired read" in rule and "DL-180" in rule
    row = _row("DL-181")
    assert row[1] == "C84" and row[3] == "A" and row[6].startswith("RULED (D-AGY-MIN-VERSION-20261108)")
    assert "FIXED-A" in row[6] and "DL-181" not in _footer_ids("Rows with A work open:")


def test_agy_web_evidence_ruling_keeps_web_on_and_treats_agy_search_as_a_pointer():
    # owner 2026-11-08 (D-AGY-WEB-EVIDENCE-20261108): the measured agy 1.5.3 search output is a pointer
    register = (ROOT / "decisions/owner-register.md").read_text()
    entry = register[register.index('<a id="D-AGY-WEB-EVIDENCE-20261108"></a>'):]
    entry = entry[:entry.index("<a id=", 10)]
    assert "AI쪽은 웹검색해서 검토해 최신으로 봐야하잖아  매주 바뀨ㅣ는데" in entry
    assert "leader's reading" in entry
    rule = " ".join(_rule("R-REVIEW-WEB").split())
    assert "D-AGY-WEB-EVIDENCE-20261108" in rule and "#1353" in rule
    assert "`search_web`" in rule and "POINTER" in rule and "C29" in rule and "C84" in rule
    assert "D-AGY-WEB-EVIDENCE-20261108" in " ".join(_rule("R-INVEST").split())
    status = _row("DL-179")[6]
    assert status.startswith("RULED (D-AGY-WEB-EVIDENCE-20261108") and not re.search(r"(?:^|; )OWNER", status)
    assert "DL-179" not in _footer_ids("Rows awaiting the owner:")
    row = _row("DL-180")
    assert row[3] == "spec" and row[6] == "OPEN (spec: next library release)"
    for name in ("prompts/leg-google.md", "prompts/investigation.md", "tests/test_prompts.py"):
        assert name in row[5], name


def test_native_dispatch_case_tracks_both_hosts_without_claiming_conformance():
    rule = _rule("R-BIND")
    assert "[C85]" in rule and "[R-RETRY](#R-RETRY)" in rule
    case = cases()["C85"]
    assert case["surface"] == "review-lifecycle"
    assert "R-BIND" in case["rule"]
    assert set(case["tests"]) == {"A", "B"}
    assert case["tests"]["A"].startswith("PARTIAL") and "Not run:" in case["tests"]["A"]
    assert case["tests"]["B"].startswith("NOT RUN")

    row = _row("DL-182")
    assert row[1] == "C85"
    assert "FIXED-A" in row[6] and "CHECK-A" not in row[6] and "CHECK-B" in row[6]
    assert "DL-182" not in _footer_ids("Checks suggested for A:")


def test_native_file_delivery_case_tracks_host_checks_without_claiming_adoption():
    assert "[C86]" in _rule("R-BIND")
    case = cases()["C86"]
    assert case["surface"] == "review-lifecycle"
    assert case["rule"] == "R-BIND"
    assert set(case["tests"]) == {"A", "B"}
    assert case["tests"]["A"].startswith("n/a") and "Not run:" in case["tests"]["A"]
    assert case["tests"]["B"].startswith("PARTIAL")
    assert "test_v2_round_custody.py" in case["tests"]["B"]
    assert "test_v2_round_cli.py" in case["tests"]["B"]

    row = _row("DL-183")
    assert row[1] == "C86"
    assert "CONFORMS-A" in row[6] and "CHECK-A" not in row[6] and "CHECK-B" in row[6]


@pytest.mark.parametrize(
    ("dl_id", "case_ids", "requirement", "record_anchor"),
    [
        ("DL-186", "C87", "REQ-REVIEW, REQ-CUSTODY", "2027-01-01-review-context.md"),
        ("DL-187", "C35, C12", "REQ-ROSTER", "D-REVIEW-TIERS-20261225"),
        ("DL-188", "C87", "REQ-REVIEW", "handleAtCommand"),
        ("DL-189", "C35", "REQ-ROSTER", "D-REVIEW-LEGS-20261225"),
    ],
)
def test_closeout_development_log_ids_resolve_to_the_intended_records(
    dl_id, case_ids, requirement, record_anchor
):
    row = _row(dl_id)
    assert row[1:3] == [case_ids, requirement]
    assert record_anchor in " ".join(row[4:6])


def test_c87_case_and_development_log_preserve_both_hosts_evidence():
    tests = cases()["C87"]["tests"]
    row = " ".join(_row("DL-186")[4:7])
    for evidence, anchors in (
        (tests["A"], ("PARTIAL", "t14-prepare-v2.sh", "t15-collect-v2.sh", "Not run:")),
        (tests["B"], ("b5d2a9f", "0.2.568", "53142782711")),
        (row, ("t14-prepare-v2.sh", "b5d2a9f", "0.2.568")),
    ):
        assert all(anchor in evidence for anchor in anchors), anchors


def test_c35_example_uses_the_recorded_model_recommendation():
    example = json.loads((ROOT / "contracts/review-legs.example.json").read_text())
    codex = next(leg["codex"] for leg in example["legs"] if leg["name"] == "codex")
    assert (codex["model"], codex["reasoning"]) == ("gpt-6.3-astra", "high")
    assert codex["model"] in " ".join(_row("DL-189")[4:6])


def test_c87_records_host_a_outdated_installation_refusal():
    row = _row("DL-188")
    assert row[1] == "C87"
    assert "FIXED-A (the outdated installation" in row[6] and "not released yet" not in row[6]
    assert "OPEN (A: role exposure at preparation)" in row[6]
    assert "DL-188" in _footer_ids("Rows with A work open:")
    evidence = cases()["C87"]["tests"]["A"]
    assert "t14-prepare-v2.sh axis 46" in evidence
    assert re.search(r"prepare refuses, before the round exists", evidence)
    assert re.search(r"A documents [^.]*version floors[^.]*update", evidence)
    assert "not at prepare (open on A, DL-188)" in evidence


def test_dl188_tracks_b_gemini_prompt_expansion_check():
    row = _row("DL-188")
    assert "handleAtCommand" in row[4] and "CHECK-B" in row[6]
    assert "DL-188" in _footer_ids("Checks suggested for B:")


@pytest.mark.parametrize(
    ("start", "end", "google_model", "effort"),
    [
        ("A plan with major changes", "An ordinary code merge gate", "Carbon", "xhigh"),
        ("An ordinary code merge gate", "The leader names", "Neon", "high"),
    ],
)
def test_review_tier_names_models_to_override_the_host_roster(
    start, end, google_model, effort
):
    rule = " ".join((_rule("R-ROSTER") + _rule("R-AGENT-ROLES")).split())
    tier = rule[rule.index(start):rule.index(end, rule.index(start))]
    assert f"`gpt-6.3-astra` at `{effort}`" in tier
    assert f"Claude on Opus at `{effort}`" in tier
    assert f"{google_model} at `high`" in tier


def test_roster_unit_cites_host_a_public_distribution_model():
    roster = json.loads((ROOT / "units.json").read_text())["units"]["roster"]
    shipped = roster["A_shipped"]
    assert "1e95ed3ed73b42e2c45375c8a13025d2733b303d" in shipped
    assert "gpt-6-astra / high" in shipped and "gpt-6.3-astra" not in shipped


def test_c72_keeps_discovery_proof_separate_from_c84_tool_availability():
    case = cases()["C72"]
    for contract in (case["expected"], " ".join(_rule("R-CONTAIN").split())):
        assert re.search(r"read-only calls require AGY >=1\.2\.1\b", contract, re.I)
    assert re.search(r"floor[^.]*does not prove [^.]*discovery", case["expected"])
    assert "C84" in case["expected"] and "DL-180" in case["expected"]
    assert "successful native search plus read control" in case["expected"]
    assert "never auto-installs or silently falls back" in case["expected"]


def test_c18_allows_production_tier_pins_without_crossing_google_routes():
    case = cases()["C18"]
    rule = " ".join(_rule("R-NOCOST").split())
    assert "R-ROSTER" in case["rule"]
    assert "production round" in case["expected"] and "production round" in rule
    for model in ("Neon", "Carbon"):
        assert model in case["input"] and model in rule
    assert "never pass an AGY slug to Gemini CLI" in case["expected"]
    assert "never pass an AGY slug to Gemini CLI" in rule
    assert "one opaque model-option value" in case["expected"]
    assert "authentication boundaries" in rule
    assert "only so a future model can be evaluated" not in rule


def test_closed_issue_5_does_not_reopen_owner_work_in_dl160():
    status = _row("DL-160")[6]
    assert "OPEN (A" in status
    assert "RULED" in status and "issue #5" in status
    assert "DL-160" not in _footer_ids("Rows awaiting the owner:")


def test_dl189_tracks_both_host_roster_divergences():
    row = _row("DL-189")
    for host in ("A", "B"):
        assert f"OPEN ({host}" in row[6]
        assert "DL-189" in _footer_ids(f"Rows with {host} work open:")


def test_c87_records_the_agy_context_measurement():
    # host A, 2027-01-02: what an agy review dispatch receives, and the one control found
    row = _row("DL-190")
    assert row[1] == "C87" and "agy 1.6.7" in row[4]
    assert "inheritCustomizations: false" in row[4] and "PreToolUse hook" in row[4]
    assert "excludeDefaultComponents: true" in row[4] and "one hook row" in row[4]
    assert row[6].startswith("RECORDED-SPEC") and "OPEN (A: its agy review agents" in row[6]
    assert "OWNER" not in row[6]
    assert "DL-190" in cases()["C87"]["tests"]["A"]
    assert "run through its wrapper" in row[5] and "three rows" in row[5]


def test_c87_records_the_empty_object_line():
    # host A, 2027-01-02: an effect of excludeDefaultComponents on the answer of a no-schema agy call
    row = _row("DL-191")
    assert row[1] == "C87" and "excludeDefaultComponents: true" in row[4]
    assert "3 of 9 runs" in row[4] and "structured_output: {}" in row[4]
    assert row[6].startswith("RECORDED-SPEC") and "CHECK-B" in row[6] and "OPEN" not in row[6]
    assert "DL-191" in _footer_ids("Checks suggested for B:")


def test_r_prompt_names_the_claude_print_mode_and_agy_controls():
    # host A, 2027-01-02: the control of each route a host uses, from DL-190 and DL-192
    rule = " ".join(_rule("R-PROMPT").split())
    assert "a main session started with `--agent` ignores it" in rule
    assert "`CLAUDE_CODE_DISABLE_CLAUDE_MDS=1` and `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`" in rule and "(DL-192)" in rule
    assert "`excludeDefaultComponents: true` keeps" in rule and "a workspace hook still runs (DL-190)" in rule
    assert "`inheritCustomizations: false` removes the same inputs and also turns that hook off" in rule
    assert "Neither agy line is a memory control" in rule
    assert "2027-01-01-review-context.md#routes-by-host-2027-01-02" in rule
    record = (ROOT / "decisions/2027-01-01-review-context.md").read_text()
    section = record.split("## Routes by host, 2027-01-02")[1]
    rows = [line for line in section.splitlines() if line.startswith("| ")]
    assert len(rows) == 8  # the header, the separator and six routes
    assert all(len(line.strip().strip("|").split(" | ")) == 6 for line in rows)
    routes = " ".join(rows)
    for evidence in ("DL-188", "DL-190", "DL-191", "DL-192"):
        assert evidence in routes
    assert "not measured" in rows[-1] and "AGY" in rows[-1]


def test_c87_records_the_claude_print_mode_measurement():
    # host A, 2027-01-02: what a Claude print-mode main session receives, with and without the two switches
    row = _row("DL-192")
    assert row[1] == "C87" and "Claude Code 2.1.358" in row[4]
    assert "`CLAUDE_CODE_DISABLE_CLAUDE_MDS=1` and `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` together" in row[4]
    assert "`omitClaudeMd` is ignored by a main session" in row[4] and "SessionStart hooks" in row[4]
    assert "`--safe-mode`" in row[4] and "not counted" in row[4]
    assert "REVIEW_CONTEXT_ENV" in row[5] and "C31" in row[5]
    assert row[6].startswith("RECORDED-SPEC") and "CHECK-B" in row[6] and "OPEN" not in row[6]
    assert "DL-192" in _footer_ids("Checks suggested for B:")
