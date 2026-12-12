"""Guard scripts/routine_backup.py -- the ops/routine_backup.json backup/restore/check tool built
after the 2026-08-01 accidental-trigger-deletion incident.

All tests run against tmp_path fixtures and monkeypatched module-level path constants (rb.CADENCE_PATH
/ rb.TRIGGERS_PATH / rb.TRIGGER_IDS_PATH / rb.BACKUP_PATH) -- never the real ops/*.json or
ops/cadence.yaml (a known trap in this repo: a prior session's tests clobbered real fixtures by
reading/writing the live files directly). rb reads these as bare globals (not default-parameter
values), so monkeypatch.setattr(rb, "BACKUP_PATH", ...) takes effect the same way it does for
scripts/check_cadence_consistency.py's CADENCE/OWNER_ACTIONS/etc. constants.
"""
import copy
import json
import os
import re
import uuid

import pytest

from conftest import load_module_from_path

rb = load_module_from_path("routine_backup", "scripts", "routine_backup.py")


ADDENDUM = rb.ADDENDUM
SCOPE_ADDENDUM = rb.SCOPE_ADDENDUM


# ---- fixtures --------------------------------------------------------------------------------------
def _raw_trigger(*, tid="trig_D1AAAA", name="D1. Test Routine — deep research",
                  cron="0 16 * * *", run_once_at=None, enabled=True, content=None,
                  environment_id="env_FLEET", model="claude-opus-5", allowed_tools=None, autofix=True,
                  sources=None, connections=None, extra_top=None, extra_sc=None, notifications=None):
    """A raw RemoteTrigger object as `list`/`get` would return it, with every VOLATILE field
    populated with an obviously-poisoned value so a test can assert normalize_trigger() drops it."""
    if content is None:
        content = f"Read Claude_Task_Plan.md. Perform {name}.{ADDENDUM}"
    if allowed_tools is None:
        allowed_tools = list(rb._FLEET_TOOLS)
    if sources is None:
        sources = [{"git_repository": {"url": rb.FLEET_REPO_URL}}]
    if connections is None:
        connections = [
            {"connector_uuid": "u-fmp", "name": "FMP", "url": "https://fmp/mcp",
             "permitted_tools": [], "tool_policy_overrides": [], "clear_tool_policy_overrides": False},
            {"connector_uuid": "u-gh", "name": "Gmail", "url": "https://gmail/mcp",
             "permitted_tools": [], "tool_policy_overrides": [], "clear_tool_policy_overrides": False},
        ]
    sc = {
        "model": model, "allowed_tools": allowed_tools, "autofix_on_pr_create": autofix,
        "sources": sources,
        "outcomes": [{"git_repository": {"git_info": {"branches": ["claude/poison-branch"],
                                                        "repo": "should-never-appear/anywhere"}}}],
    }
    if extra_sc:
        sc.update(extra_sc)
    raw = {
        "id": tid, "name": name, "cron_expression": cron, "run_once_at": run_once_at, "enabled": enabled,
        "job_config": {"ccr": {
            "environment_id": environment_id, "session_context": sc,
            "events": [{"data": {
                "message": {"content": content, "role": "user"}, "parent_tool_use_id": None,
                "session_id": "", "type": "user", "uuid": "11111111-1111-1111-1111-111111111111"}}],
        }},
        "mcp_connections": connections,
        "notifications": notifications if notifications is not None else {"channel": {"email": False, "push": False, "slack": False}},
        # volatile top-level fields -- normalize_trigger() must never surface any of these.
        "next_run_at": "POISON-next_run_at", "last_fired_at": "POISON-last_fired_at",
        "updated_at": "POISON-updated_at", "created_at": "POISON-created_at",
        "ended_reason": "POISON-ended_reason", "suspension_reason": "POISON-suspension_reason",
        "api_token_hint": "POISON-api_token_hint",
        "creator": {"account_uuid": "POISON-creator-uuid"},
    }
    if extra_top:
        raw.update(extra_top)
    return raw


# A local, deliberately-distinct-from-production profile pair, matching _raw_trigger()'s own defaults
# exactly -- ingest/restore tests seed the backup file with THIS, not the real DEFAULT_PROFILES, so
# they stay correct even if the real production profile values (scripts/routine_backup.py's
# DEFAULT_PROFILES) ever change. check()-focused tests use the real DEFAULT_PROFILES instead (via
# _good_backup_doc()), since check() never derives a profile -- it only checks one is referenced.
TEST_PROFILES = {
    "fleet": {
        "environment_id": "env_FLEET", "autofix_on_pr_create": True, "model": "claude-opus-5",
        "notifications": {"channel": {"email": False, "push": False, "slack": False}},
        "allowed_tools": list(rb._FLEET_TOOLS),
        "sources": [{"git_repository": {"url": rb.FLEET_REPO_URL}}],
        "mcp_connections": [{"connector_uuid": "u-fmp", "name": "FMP", "url": "https://fmp/mcp"},
                             {"connector_uuid": "u-gh", "name": "Gmail", "url": "https://gmail/mcp"}],
    },
    "personal": {
        "environment_id": "env_PERSONAL_ENV", "autofix_on_pr_create": True, "model": "claude-opus-5",
        "notifications": {"channel": {"email": False, "push": False, "slack": False}},
        "allowed_tools": list(rb._PERSONAL_TOOLS),
        "sources": [{"git_repository": {"url": "https://github.com/JackOfSpade/Other-Repo"}}],
        "mcp_connections": [{"connector_uuid": "u-cal", "name": "Google-Calendar", "url": "https://cal"}],
    },
}

_UNSET = object()


def _wire(tmp_path, monkeypatch, *, backup_doc=_UNSET, routine_model=_UNSET, model_overrides_yaml=""):
    """Point every rb path constant at tmp_path fixtures. cadence.yaml/triggers.json/trigger_ids.json
    describe two routines (D1 -- normal, carries ADDENDUM; OPS2 -- the documented no-addendum
    exception). backup_doc controls the starting ops/routine_backup.json: omitted (_UNSET) writes a
    minimal doc seeded with TEST_PROFILES; explicit None writes nothing (the missing-file case,
    load_backup() then falls back to the real DEFAULT_PROFILES skeleton); an explicit dict is written
    verbatim. routine_model is the fixture cadence.yaml's top-level model-of-record: omitted, it is the
    REAL rb.DEFAULT_PROFILES["fleet"]["model"] (so _good_backup_doc(), which derives from the real
    profiles, is consistent by construction); an explicit str overrides it; explicit None omits the key."""
    if routine_model is _UNSET:
        routine_model = rb.DEFAULT_PROFILES["fleet"]["model"]
    cadence = tmp_path / "cadence.yaml"
    cadence.write_text(
        (f"routine_model: {routine_model}\n" if routine_model is not None else "") +
        model_overrides_yaml +
        "routines:\n"
        "  - id: D1\n"
        "    monitor_class: daily_trading\n"
        "  - id: OPS2\n"
        "    monitor_class: daily_all\n"
    )
    triggers = tmp_path / "triggers.json"
    triggers.write_text(json.dumps({
        "D1": {"instruction": "Read Claude_Task_Plan.md. Perform D1. Test Routine — deep research.",
               "monitor_class": "daily_trading"},
        "OPS2": {"instruction": "Read Claude_Task_Plan.md. Perform OPS2. Catch-up Executor — regular routine.",
                 "monitor_class": "daily_all"},
    }))
    trigger_ids = tmp_path / "trigger_ids.json"
    trigger_ids.write_text(json.dumps({
        "_meta": {"purpose": "test fixture"},
        "D1": {"trigger_id": "trig_D1AAAA", "verified_via": "api"},
        "OPS2": {"trigger_id": "trig_OPS2AAAA", "verified_via": "api"},
    }))
    backup = tmp_path / "routine_backup.json"
    if backup_doc is _UNSET:
        backup_doc = {"_meta": {}, "profiles": copy.deepcopy(TEST_PROFILES), "routines": {},
                      "_unmatched": {}}
    if backup_doc is not None:
        backup.write_text(json.dumps(backup_doc))

    monkeypatch.setattr(rb, "CADENCE_PATH", str(cadence))
    monkeypatch.setattr(rb, "TRIGGERS_PATH", str(triggers))
    monkeypatch.setattr(rb, "TRIGGER_IDS_PATH", str(trigger_ids))
    monkeypatch.setattr(rb, "BACKUP_PATH", str(backup))
    return cadence, triggers, trigger_ids, backup


# ---- normalize_trigger: volatile-field / outcomes stripping ----------------------------------------
def test_normalize_trigger_strips_all_volatile_top_level_fields():
    raw = _raw_trigger()
    got = rb.normalize_trigger(raw)
    dumped = json.dumps(got)
    for poison in ("POISON-next_run_at", "POISON-last_fired_at", "POISON-updated_at",
                   "POISON-created_at", "POISON-ended_reason", "POISON-suspension_reason",
                   "POISON-api_token_hint", "POISON-creator-uuid"):
        assert poison not in dumped, f"{poison} leaked into normalize_trigger() output"


def test_normalize_trigger_strips_session_context_outcomes():
    raw = _raw_trigger()
    got = rb.normalize_trigger(raw)
    assert "outcomes" not in got
    assert "claude/poison-branch" not in json.dumps(got)
    assert "should-never-appear/anywhere" not in json.dumps(got)


def test_normalize_trigger_shape_and_cron_stripped():
    raw = _raw_trigger(cron="  0 16 * * *  ")
    got = rb.normalize_trigger(raw)
    assert got == {
        "trigger_id": "trig_D1AAAA",
        "name": "D1. Test Routine — deep research",
        "cron_expression": "0 16 * * *",
        "run_once_at": None,
        "enabled": True,
        "instruction": f"Read Claude_Task_Plan.md. Perform D1. Test Routine — deep research.{ADDENDUM}",
        "environment_id": "env_FLEET",
        "model": "claude-opus-5",
        # sorted, not list(rb._FLEET_TOOLS) verbatim -- normalize_trigger() now canonicalises
        # allowed_tools at storage time (2026-08-08), the same way mcp_connections already is a few
        # lines below (sorted by name). _FLEET_TOOLS itself is NOT alphabetical, so this pins that the
        # sort actually happened rather than merely passing the input through unchanged.
        "allowed_tools": sorted(rb._FLEET_TOOLS),
        "disallowed_tools": [],
        "autofix_on_pr_create": True,
        "notifications": {"channel": {"email": False, "push": False, "slack": False}},
        "sources": [{"git_repository": {"url": rb.FLEET_REPO_URL}}],
        # Each connection now also carries the per-tool policy fields (2026-08-08) -- _raw_trigger()'s
        # default `connections` fixture already includes them (all empty/False), so this pins that
        # normalize_trigger() actually copies them through rather than dropping them like the old code.
        "mcp_connections": [
            {"connector_uuid": "u-fmp", "name": "FMP", "url": "https://fmp/mcp",
             "permitted_tools": [], "tool_policy_overrides": [], "clear_tool_policy_overrides": False},
            {"connector_uuid": "u-gh", "name": "Gmail", "url": "https://gmail/mcp",
             "permitted_tools": [], "tool_policy_overrides": [], "clear_tool_policy_overrides": False},
        ],
    }


def test_normalize_trigger_empty_cron_becomes_sentinel():
    raw = _raw_trigger(cron="")
    assert rb.normalize_trigger(raw)["cron_expression"] == rb.CRON_UNCONFIRMED
    raw2 = _raw_trigger(cron="   ")
    assert rb.normalize_trigger(raw2)["cron_expression"] == rb.CRON_UNCONFIRMED


def test_normalize_trigger_mcp_connections_sorted_by_name_regardless_of_input_order():
    raw = _raw_trigger(connections=[
        {"connector_uuid": "u-z", "name": "Zeta", "url": "https://z"},
        {"connector_uuid": "u-a", "name": "Alpha", "url": "https://a"},
    ])
    got = rb.normalize_trigger(raw)["mcp_connections"]
    assert [c["name"] for c in got] == ["Alpha", "Zeta"]


# ---- normalize_trigger: per-tool connector policy fields (2026-08-08 data-loss fix) -------------------
def test_normalize_trigger_copies_per_tool_policy_fields():
    """The real bug: a LIVE mcp_connections element carries SIX keys (connector_uuid/name/url plus
    permitted_tools/tool_policy_overrides/clear_tool_policy_overrides), and normalize_trigger() used to
    silently drop the last three -- the actual per-tool permission surface. permitted_tools is sorted
    at storage time (matches the allowed_tools/mcp_connections-order precedent); tool_policy_overrides
    is preserved in API order (its element shape isn't guaranteed sortable)."""
    raw = _raw_trigger(connections=[
        {"connector_uuid": "u-ibkr", "name": "IBKR", "url": "https://ibkr",
         "permitted_tools": ["get_account_positions", "create_order_instruction"],
         "tool_policy_overrides": [{"tool": "create_order_instruction", "policy": "always_ask"}],
         "clear_tool_policy_overrides": True},
    ])
    got = rb.normalize_trigger(raw)["mcp_connections"][0]
    assert got["permitted_tools"] == ["create_order_instruction", "get_account_positions"]
    assert got["tool_policy_overrides"] == [{"tool": "create_order_instruction", "policy": "always_ask"}]
    assert got["clear_tool_policy_overrides"] is True


def test_normalize_trigger_defaults_missing_per_tool_policy_fields():
    """A connection shaped like the OLD (pre-2026-08-08) 3-key normalize_trigger() output, or a raw API
    payload that simply omits the fields -- must default to the stable ([], [], False) shape, never
    raise, and never fabricate a non-empty value."""
    raw = _raw_trigger(connections=[{"connector_uuid": "u-fmp", "name": "FMP", "url": "https://fmp/mcp"}])
    got = rb.normalize_trigger(raw)["mcp_connections"][0]
    assert got["permitted_tools"] == []
    assert got["tool_policy_overrides"] == []
    assert got["clear_tool_policy_overrides"] is False


def test_normalize_trigger_allowed_tools_sorted_regardless_of_input_order():
    """allowed_tools must be canonicalised (sorted) AT STORAGE TIME the same way mcp_connections is
    just above -- comparison alone being order-insensitive (_tools_eq, used by derive_profile) is not
    enough, because the STORED value (verbatim `list(sc.get("allowed_tools") or [])` before this fix)
    was still whatever order a live `list`/`get` response happened to serialize, so an
    `overrides["allowed_tools"]` could read differently byte-for-byte between two ingests of the
    identical live routine -- exactly the diff noise the mcp_connections precedent already avoids
    (2026-08-08)."""
    raw = _raw_trigger(allowed_tools=["RemoteTrigger", "Bash", "Read"])
    got = rb.normalize_trigger(raw)["allowed_tools"]
    assert got == ["Bash", "Read", "RemoteTrigger"]


def test_ingest_stores_allowed_tools_override_sorted_not_in_api_response_order(tmp_path, monkeypatch):
    """End-to-end through ingest(): a live routine whose allowed_tools is a genuine override (differs
    from its profile as a SET, not just an order difference) must land in
    ops/routine_backup.json['routines'][rid]['overrides']['allowed_tools'] sorted -- the canonical
    form -- regardless of what order the live API happened to return it in. Before this fix the stored
    override was verbatim API order, so re-ingesting the same live routine on two different days could
    write two different byte-for-byte values for an unchanged config (2026-08-08)."""
    _wire(tmp_path, monkeypatch)
    infile = _write(tmp_path, "in.json", {"data": [
        _raw_trigger(allowed_tools=["RemoteTrigger", "Grep", "Bash"])]})  # a genuine subset -- differs
                                                                            # from TEST_PROFILES' fleet
                                                                            # allowed_tools as a SET
    rb.ingest(str(infile))
    entry = rb.load_backup()["routines"]["D1"]
    assert entry["overrides"]["allowed_tools"] == ["Bash", "Grep", "RemoteTrigger"]


# ---- normalize_trigger: notifications key-filtering (B6) --------------------------------------------
def test_normalize_trigger_notifications_filtered_to_named_subkeys_only():
    """normalize_trigger() must filter notifications to EXACTLY {"channel": {email,push,slack}} --
    it used to copy `raw.get("notifications")` whole-cloth, the only field not key-filtered,
    contradicting the function's own docstring guarantee that only named fields are copied. An extra/
    volatile sub-key must never leak into the snapshot or a restore body."""
    raw = _raw_trigger(notifications={
        "channel": {"email": True, "push": False, "slack": True, "webhook": "POISON-webhook"},
        "extra_top_level_key": "POISON-extra-top-level",
    })
    got = rb.normalize_trigger(raw)["notifications"]
    assert got == {"channel": {"email": True, "push": False, "slack": True}}
    assert "POISON" not in json.dumps(got)


def test_normalize_trigger_notifications_defaults_missing_channel_values_to_false():
    raw = _raw_trigger(notifications={"channel": {"email": True}})
    got = rb.normalize_trigger(raw)["notifications"]
    assert got == {"channel": {"email": True, "push": False, "slack": False}}


# ---- normalize_trigger: run_once_at one-shot schedule (B1) -------------------------------------------
def test_normalize_trigger_captures_run_once_at_and_does_not_sentinel_cron():
    """A live one-shot trigger (the 2 real personal_* routines) carries an empty cron_expression and a
    populated run_once_at. Ingesting it must NOT degrade the empty cron into CRON_UNCONFIRMED -- that
    would silently lose the one-shot schedule."""
    raw = _raw_trigger(cron="", run_once_at="2026-08-01T12:52:00Z")
    got = rb.normalize_trigger(raw)
    assert got["run_once_at"] == "2026-08-01T12:52:00Z"
    assert got["cron_expression"] is None
    assert got["cron_expression"] != rb.CRON_UNCONFIRMED


def test_normalize_trigger_recurring_trigger_has_no_run_once_at():
    raw = _raw_trigger(cron="0 16 * * *", run_once_at=None)
    got = rb.normalize_trigger(raw)
    assert got["cron_expression"] == "0 16 * * *"
    assert got["run_once_at"] is None


def test_normalize_trigger_missing_cron_and_missing_run_once_at_still_sentinels():
    raw = _raw_trigger(cron="", run_once_at=None)
    got = rb.normalize_trigger(raw)
    assert got["cron_expression"] == rb.CRON_UNCONFIRMED
    assert got["run_once_at"] is None


# ---- ingest payload shapes ---------------------------------------------------------------------------
def test_iter_raw_triggers_accepts_list_response_get_response_and_bare_array():
    t = _raw_trigger()
    assert rb._iter_raw_triggers({"data": [t]}) == [t]
    assert rb._iter_raw_triggers({"trigger": t}) == [t]
    assert rb._iter_raw_triggers([t]) == [t]


def test_iter_raw_triggers_rejects_unrecognized_shape():
    with pytest.raises(ValueError):
        rb._iter_raw_triggers({"nonsense": True})


# ---- match_routine_id: trigger_id first, then core-instruction ---------------------------------------
def test_match_routine_id_by_trigger_id():
    trigger_ids_doc = {"D1": {"trigger_id": "trig_D1AAAA"}}
    normalized = rb.normalize_trigger(_raw_trigger(tid="trig_D1AAAA"))
    assert rb.match_routine_id(normalized, trigger_ids_doc, {}) == "D1"


def test_match_routine_id_falls_back_to_instruction_when_trigger_id_unknown():
    triggers_doc = {"D1": {"instruction": "Read Claude_Task_Plan.md. Perform D1. Test Routine — deep research."}}
    normalized = rb.normalize_trigger(_raw_trigger(tid="trig_BRAND_NEW"))
    assert rb.match_routine_id(normalized, {}, triggers_doc) == "D1"


def test_match_routine_id_none_when_neither_matches():
    normalized = rb.normalize_trigger(_raw_trigger(tid="trig_UNKNOWN", content="totally unrelated text"))
    assert rb.match_routine_id(normalized, {}, {}) is None


def test_match_routine_id_falls_back_to_instruction_for_a_multi_paragraph_canonical():
    """REGRESSION (quality pass 2026-08-22) -- the OPS2 shape, which is REAL and lives in
    ops/triggers.json today: the canonical instruction is itself TWO paragraphs (the 2026-08-17
    inline "NOTE -- OPS2 deliberately does NOT carry the standing Sonnet-delegation paragraph").

    _instruction_match() used to reduce only the LIVE side to its first-paragraph core and compare
    that against the RAW stored string, so a multi-paragraph canonical could never match. The
    fallback exists for exactly one scenario -- a deleted-and-recreated trigger whose new
    trigger_id is not yet in ops/trigger_ids.json -- so for OPS2 that recreated trigger was filed
    under `_unmatched`, excluded from a restore-all, and check() stayed green off the stale entry.

    Note the fixture instruction here is deliberately multi-paragraph. Every other fixture in this
    file uses a single-paragraph OPS2 instruction, which is what let the bug live: the asymmetry is
    invisible unless the STORED side has a second paragraph."""
    canonical = ("Read Claude_Task_Plan.md. Perform OPS2. Catch-up Executor — regular routine.\n\n"
                 "NOTE — OPS2 deliberately does NOT carry the standing Sonnet-delegation paragraph "
                 "that every other routine has. That omission is intentional and owner-confirmed.")
    triggers_doc = {"OPS2": {"instruction": canonical}}
    # The live trigger: canonical + SCOPE_ADDENDUM (OPS2 carries no ADDENDUM), recreated so its
    # trigger_id is unknown -- the only path on which the instruction fallback is ever consulted.
    normalized = rb.normalize_trigger(
        _raw_trigger(tid="trig_BRAND_NEW_AFTER_DELETION", content=canonical + rb.SCOPE_ADDENDUM))
    assert rb._instruction_match(normalized["instruction"], triggers_doc) == "OPS2"
    assert rb.match_routine_id(normalized, {}, triggers_doc) == "OPS2"


def test_instruction_match_ignores_a_meta_block_and_an_empty_instruction():
    """_trigger_id_match() skips `_meta`; _instruction_match() must too, now that it reduces the
    STORED side to a core as well. ops/triggers.json has no `_meta` today but ops/trigger_ids.json
    does, so the shape is one key away. Without the guards, a `_meta` block (no "instruction" key ->
    core "") would match any trigger whose own instruction is empty, filing it under "_meta"."""
    triggers_doc = {"_meta": {"purpose": "test fixture"},
                    "D1": {"instruction": "Read Claude_Task_Plan.md. Perform D1. Test Routine — deep research."}}
    assert rb._instruction_match("", triggers_doc) is None
    assert rb._instruction_match(None, triggers_doc) is None
    assert rb._instruction_match("Read Claude_Task_Plan.md. Perform D1. Test Routine — deep research.",
                                 triggers_doc) == "D1"


def test_trigger_id_match_returns_none_for_a_none_tid_even_against_an_id_less_entry():
    """BUG FIX (routine-backup#1, 2026-08-31 code-quality pass) regression test: before the `if tid is
    None: return None` guard, `_trigger_id_match(None, ...)` false-matched any trigger_ids.json entry
    that ITSELF lacks a `trigger_id` key, via `(entry or {}).get("trigger_id") == tid` collapsing to
    `None == None`. This is the sibling test to test_instruction_match_ignores_a_meta_block_and_an_
    empty_instruction above, which already pins the equivalent guard on _instruction_match()."""
    trigger_ids_doc = {"W5": {"verified_via": "chrome"}}  # a plausible placeholder: no trigger_id yet
    assert rb._trigger_id_match(None, trigger_ids_doc) is None
    # Sanity: a real trigger_id still matches normally once tid is non-None.
    trigger_ids_doc["W5"]["trigger_id"] = "trig_W5REAL"
    assert rb._trigger_id_match("trig_W5REAL", trigger_ids_doc) == "W5"


# ---- match_routine_id priority + match_conflict (B5, mutation gap 3) ---------------------------------
def test_match_routine_id_trigger_id_wins_over_conflicting_instruction_match():
    """Priority is deliberate and must never flip: trigger_id is the ground truth once recorded.
    ops/trigger_ids.json says this trigger_id is D1; ops/triggers.json says this INSTRUCTION belongs
    to OPS2 (a contrived collision, standing in for a stale/duplicated trigger_ids.json in the live
    account). match_routine_id() must still return the trigger_id-based answer ('D1'), never silently
    swap to the instruction-based one -- and match_conflict() must surface the disagreement so the
    caller (ingest()) doesn't just silently pick a side."""
    trigger_ids_doc = {"D1": {"trigger_id": "trig_D1AAAA"}}
    triggers_doc = {"OPS2": {"instruction":
                             "Read Claude_Task_Plan.md. Perform D1. Test Routine — deep research."}}
    normalized = rb.normalize_trigger(_raw_trigger(tid="trig_D1AAAA"))
    assert rb.match_routine_id(normalized, trigger_ids_doc, triggers_doc) == "D1"
    assert rb.match_conflict(normalized, trigger_ids_doc, triggers_doc) == ("D1", "OPS2")


def test_match_conflict_none_when_sources_agree():
    trigger_ids_doc = {"D1": {"trigger_id": "trig_D1AAAA"}}
    triggers_doc = {"D1": {"instruction":
                           "Read Claude_Task_Plan.md. Perform D1. Test Routine — deep research."}}
    normalized = rb.normalize_trigger(_raw_trigger(tid="trig_D1AAAA"))
    assert rb.match_conflict(normalized, trigger_ids_doc, triggers_doc) is None


def test_match_conflict_none_when_only_one_source_resolves():
    trigger_ids_doc = {"D1": {"trigger_id": "trig_D1AAAA"}}
    normalized = rb.normalize_trigger(_raw_trigger(tid="trig_D1AAAA"))
    assert rb.match_conflict(normalized, trigger_ids_doc, {}) is None


# ---- is_personal / _personal_id ---------------------------------------------------------------------
def test_is_personal_true_for_different_repo():
    normalized = rb.normalize_trigger(_raw_trigger(
        sources=[{"git_repository": {"url": "https://github.com/JackOfSpade/Image-and-Video-Generation-Pipeline"}}]))
    assert rb.is_personal(normalized) is True


def test_is_personal_false_for_fleet_repo():
    normalized = rb.normalize_trigger(_raw_trigger())
    assert rb.is_personal(normalized) is False


def test_is_personal_false_when_sources_empty():
    """A sourceless trigger (empty `sources`) must stay `_unmatched`, not be reclassified 'personal' --
    is_personal()'s `bool(urls)` guard exists specifically so an empty source list short-circuits to
    False instead of vacuously satisfying 'FLEET_REPO_URL not in urls' (true for an empty set too)."""
    normalized = rb.normalize_trigger(_raw_trigger(sources=[]))
    assert rb.is_personal(normalized) is False


def test_personal_id_slugifies_name():
    assert rb._personal_id("Research Leading Omnireference Video Platforms") == (
        "personal_research_leading_omnireference_video_platforms")
    assert rb._personal_id("Update Image Generation in the Pipeline") == (
        "personal_update_image_generation_in_the_pipeline")


# ---- derive_profile: best match + overrides -----------------------------------------------------------
PROFILES = {
    "fleet": {
        "environment_id": "env_FLEET", "autofix_on_pr_create": True, "model": "claude-opus-5",
        "notifications": {"channel": {"email": False, "push": False, "slack": False}},
        "allowed_tools": ["Bash", "RemoteTrigger"],
        "sources": [{"git_repository": {"url": "https://github.com/Owner/Repo"}}],
        "mcp_connections": [{"connector_uuid": "u-a", "name": "A", "url": "https://a"},
                             {"connector_uuid": "u-b", "name": "B", "url": "https://b"}],
    },
    "sl": {
        "environment_id": "env_SL", "autofix_on_pr_create": False, "model": "claude-opus-5",
        "notifications": {"channel": {"email": False, "push": True, "slack": False}},
        "allowed_tools": ["Bash", "RemoteTrigger"],
        "sources": [{"git_repository": {"url": "https://github.com/Owner/Repo"}}],
        "mcp_connections": [{"connector_uuid": "u-a", "name": "A", "url": "https://a"},
                             {"connector_uuid": "u-b", "name": "B", "url": "https://b"}],
    },
}


def _norm(**over):
    base = {
        "trigger_id": "t", "name": "n", "cron_expression": "c", "enabled": True, "instruction": "i",
        "environment_id": "env_FLEET", "model": "claude-opus-5", "allowed_tools": ["Bash", "RemoteTrigger"],
        "autofix_on_pr_create": True, "notifications": {"channel": {"email": False, "push": False, "slack": False}},
        "sources": [{"git_repository": {"url": "https://github.com/Owner/Repo"}}],
        "mcp_connections": [{"connector_uuid": "u-a", "name": "A", "url": "https://a"},
                          {"connector_uuid": "u-b", "name": "B", "url": "https://b"}],
    }
    base.update(over)
    return base


def test_derive_profile_exact_match_has_no_overrides():
    profile, overrides = rb.derive_profile(_norm(), PROFILES)
    assert profile == "fleet"
    assert overrides == {}


def test_derive_profile_picks_best_scoring_profile_on_a_near_match():
    # env_SL + autofix False + push notifications match "sl" on those 3 fields and "fleet" on none of
    # them; the model override then means NEITHER profile is a PERFECT match (measured on this exact
    # fixture: sl 6/7, fleet 3/7), so this pins genuine best-of-IMPERFECT selection -- what the test's
    # name claims. Until 2026-09-04 the fixture carried no model override, so "sl" scored a perfect
    # 7/7 and the `overrides == {}` assertion below was satisfiable only by an exact match: the test
    # was a second exact-match test while its own comment said "nothing is a PERFECT match". The
    # perfect-match-against-a-NON-DEFAULT-profile case it used to cover is kept directly below.
    normalized = _norm(environment_id="env_SL", autofix_on_pr_create=False, model="claude-opus-6",
                       notifications={"channel": {"email": False, "push": True, "slack": False}})
    profile, overrides = rb.derive_profile(normalized, PROFILES)
    assert profile == "sl"
    assert overrides == {"model": "claude-opus-6"}


def test_derive_profile_exact_match_against_a_non_default_profile_has_no_overrides():
    # The other half of the case above, kept as its own test rather than dropped: with no model
    # override "sl" is a PERFECT 7/7 match (fleet 4/7), so the winner is decided on SCORE alone --
    # note the lexicographic tie-break would have picked "fleet" ("fleet" < "sl"), so this is not
    # redundant with test_derive_profile_exact_match_has_no_overrides above, which exercises the
    # profile a tie-break would coincidentally agree with.
    normalized = _norm(environment_id="env_SL", autofix_on_pr_create=False,
                       notifications={"channel": {"email": False, "push": True, "slack": False}})
    profile, overrides = rb.derive_profile(normalized, PROFILES)
    assert profile == "sl"
    assert overrides == {}


def test_derive_profile_records_every_differing_field_in_overrides():
    normalized = _norm(model="claude-opus-6", allowed_tools=["Bash"])
    profile, overrides = rb.derive_profile(normalized, PROFILES)
    assert profile == "fleet"
    assert overrides == {"model": "claude-opus-6", "allowed_tools": ["Bash"]}


def test_derive_profile_connector_order_never_produces_a_spurious_override():
    normalized = _norm(mcp_connections=[
        {"connector_uuid": "u-b", "name": "B", "url": "https://b"},
        {"connector_uuid": "u-a", "name": "A", "url": "https://a"},
    ])
    profile, overrides = rb.derive_profile(normalized, PROFILES)
    assert profile == "fleet"
    assert "mcp_connections" not in overrides


def test_derive_profile_connector_set_difference_is_an_override():
    normalized = _norm(mcp_connections=[{"connector_uuid": "u-c", "name": "C", "url": "https://c"}])
    _profile, overrides = rb.derive_profile(normalized, PROFILES)
    assert overrides["mcp_connections"] == [{"connector_uuid": "u-c", "name": "C", "url": "https://c"}]


# ---- derive_profile: per-tool connector policy is part of a connection's identity (2026-08-08) --------
def test_derive_profile_same_connector_uuid_different_policy_is_not_the_same_config():
    """THE BUG this session fixes: two connections with the identical connector_uuid but DIFFERENT
    per-tool policy are NOT the same effective config. Before the fix, comparison was an unordered set
    of connector_uuid ONLY, so a routine whose IBKR connector had a hand-tuned permitted_tools would
    have silently matched the vanilla 'fleet' profile with ZERO override recorded -- exactly the
    silent-data-loss scenario this whole change exists to close."""
    normalized = _norm(mcp_connections=[
        {"connector_uuid": "u-a", "name": "A", "url": "https://a",
         "permitted_tools": ["some_tool"], "tool_policy_overrides": [], "clear_tool_policy_overrides": False},
        {"connector_uuid": "u-b", "name": "B", "url": "https://b",
         "permitted_tools": [], "tool_policy_overrides": [], "clear_tool_policy_overrides": False},
    ])
    profile, overrides = rb.derive_profile(normalized, PROFILES)
    assert profile == "fleet"
    assert "mcp_connections" in overrides, (
        "policy drift on connector 'A' must be recorded as an override, not silently absorbed into "
        "the profile match")
    assert overrides["mcp_connections"] == normalized["mcp_connections"]


def test_derive_profile_empty_policy_still_matches_a_profile_connector_missing_the_keys_entirely():
    """Backward compatibility: PROFILES' connectors above (like every real 'profiles' entry in
    ops/routine_backup.json before 2026-08-08) carry only connector_uuid/name/url, no policy keys at
    all. A live connection with genuinely empty policy (the real, current state of every fleet
    connector) must still compare EQUAL to that profile connector -- i.e. absence-defaults-to-empty on
    the profile side and explicit-empty on the normalized side must resolve to the same identity."""
    normalized = _norm()  # PROFILES-shaped mcp_connections, no policy keys at all -- exact profile match
    profile, overrides = rb.derive_profile(normalized, PROFILES)
    assert profile == "fleet"
    assert "mcp_connections" not in overrides


def test_derive_profile_same_connector_uuid_different_url_is_an_override():
    """REGRESSION (quality pass 2026-09-04). `url` used to be excluded from _conn_key, so a live
    connector ENDPOINT migration (versioned shapes like `.../mcp/v1` are exactly the kind that move)
    matched the profile with ZERO override recorded -- and every restored trigger would then point at
    the stale profile URL. Nothing else in the repo can catch it: the URLs live only in CONNECTORS and
    ops/routine_backup.json's profiles, ops/connector_tools.yaml has no url field, and check() never
    calls derive_profile(). Asserted end to end (override recorded AND carried into the create body),
    since the override is only worth anything if a restore actually emits the new endpoint."""
    normalized = _norm(mcp_connections=[
        {"connector_uuid": "u-a", "name": "A", "url": "https://NEW-endpoint.example/mcp"},
        {"connector_uuid": "u-b", "name": "B", "url": "https://b"},
    ])
    profile, overrides = rb.derive_profile(normalized, PROFILES)
    assert profile == "fleet"
    assert overrides["mcp_connections"] == normalized["mcp_connections"], (
        "an endpoint change must be recorded as an override, not absorbed into the profile match")
    entry = {"profile": profile, "overrides": overrides, "name": "n", "enabled": True,
             "instruction": "i", "cron_expression": "0 1 * * *"}
    body = rb.build_create_body(entry, PROFILES)
    assert [c["url"] for c in body["mcp_connections"]] == [
        "https://NEW-endpoint.example/mcp", "https://b"]


def test_conn_key_set_treats_permitted_tools_order_insensitively():
    a = [{"connector_uuid": "u-a", "permitted_tools": ["x", "y"], "tool_policy_overrides": [],
          "clear_tool_policy_overrides": False}]
    b = [{"connector_uuid": "u-a", "permitted_tools": ["y", "x"], "tool_policy_overrides": [],
          "clear_tool_policy_overrides": False}]
    assert rb._conn_key_set(a) == rb._conn_key_set(b)


def test_conn_key_set_treats_tool_policy_overrides_order_as_significant():
    """Unlike permitted_tools (a flat set of names), tool_policy_overrides' element shape/semantics
    aren't documented anywhere this module can verify, so order is treated as potentially meaningful --
    a reordering of the SAME two override objects must not be silently treated as identical."""
    a = [{"connector_uuid": "u-a", "permitted_tools": [],
          "tool_policy_overrides": [{"tool": "x", "policy": "ask"}, {"tool": "y", "policy": "allow"}],
          "clear_tool_policy_overrides": False}]
    b = [{"connector_uuid": "u-a", "permitted_tools": [],
          "tool_policy_overrides": [{"tool": "y", "policy": "allow"}, {"tool": "x", "policy": "ask"}],
          "clear_tool_policy_overrides": False}]
    assert rb._conn_key_set(a) != rb._conn_key_set(b)


def test_derive_profile_raises_on_empty_profiles():
    with pytest.raises(ValueError):
        rb.derive_profile(_norm(), {})


# ---- derive_profile: allowed_tools compared order-insensitively, matching mcp_connections -------------
def test_derive_profile_tool_order_never_produces_a_spurious_override():
    """allowed_tools must be compared the same order-INSENSITIVE way mcp_connections already is (see
    test_derive_profile_connector_order_never_produces_a_spurious_override above) -- a live routine
    whose allowed_tools happens to come back from the API in a different order than its profile is not
    real drift and must not pick up a spurious override (2026-08-08)."""
    normalized = _norm(allowed_tools=["RemoteTrigger", "Bash"])
    profile, overrides = rb.derive_profile(normalized, PROFILES)
    assert profile == "fleet"
    assert "allowed_tools" not in overrides


def test_derive_profile_tool_set_difference_is_an_override():
    normalized = _norm(allowed_tools=["Bash"])
    _profile, overrides = rb.derive_profile(normalized, PROFILES)
    assert overrides["allowed_tools"] == ["Bash"]


# ---- derive_profile tie-break: deterministic, lowest name wins (B7, mutation gap 1) -------------------
def _tied_profile(env, src_url):
    return {
        "environment_id": env, "autofix_on_pr_create": True, "model": "claude-opus-5",
        "notifications": {"channel": {"email": False, "push": False, "slack": False}},
        "allowed_tools": ["Bash"],
        "sources": [{"git_repository": {"url": src_url}}],
        "mcp_connections": [],
    }


def test_derive_profile_tie_break_is_deterministic_lowest_name_wins():
    """Three profiles that all score IDENTICALLY against `normalized` (model/autofix/notifications and
    the empty mcp_connections set all match every one of the three equally; environment_id/
    allowed_tools/sources all mismatch every one of the three equally) -- dict-insertion order is
    "mmm", "aaa", "zzz" (deliberately NOT alphabetical, and deliberately NOT ending on the
    lexicographically-smallest one), so neither "first-seen wins" nor "last-seen wins" coincides with
    the correct answer. The documented tie-break (B7) is the lowest profile NAME wins,
    which must be "aaa" regardless of that order -- a plain `score > best_score` comparison (no tie-
    break) would non-deterministically return whichever profile the dict happens to visit first
    ("mmm" here), and a `score >= best_score` mutant (dropping the tie-break, always overwriting on a
    tie) would return whichever is visited LAST ("zzz" here). Both are distinguishable from the correct
    "aaa" by this ordering."""
    tied_profiles = {
        "mmm": _tied_profile("env_M", "https://m"),
        "aaa": _tied_profile("env_A", "https://a"),
        "zzz": _tied_profile("env_Z", "https://z"),
    }
    normalized = _norm(environment_id="env_NEITHER", allowed_tools=["Bash", "RemoteTrigger"],
                       sources=[{"git_repository": {"url": "https://neither"}}], mcp_connections=[])
    profile, _ = rb.derive_profile(normalized, tied_profiles)
    assert profile == "aaa"


# ---- _resolve_fields(): a profile missing a field resolves to None, never raises (2026-08-08) --------
def test_resolve_fields_handles_profile_missing_a_field_instead_of_raising_keyerror():
    """_resolve_fields() used to hard-index 6 of the 7 profile fields (p["environment_id"], p["model"],
    p["allowed_tools"], p["autofix_on_pr_create"], p["sources"], p["mcp_connections"]) while only
    `notifications` used p.get(...) -- that inconsistency was the tell. A snapshot profile missing one
    of the six (hand-edited or a corrupted ingest) raised an uncaught KeyError here, which crashed
    check()/restore() before _resolved_fields_errors()'s own 'missing/empty' reporting ever ran. Every
    field must resolve to None like notifications always did, not raise."""
    bare_profile = {"model": "claude-opus-5"}  # every other field simply absent, not just falsy
    entry = {"profile": "bare", "overrides": {}}
    fields = rb._resolve_fields(entry, {"bare": bare_profile})
    assert fields["model"] == "claude-opus-5"
    assert fields["environment_id"] is None
    assert fields["allowed_tools"] is None
    assert fields["autofix_on_pr_create"] is None
    assert fields["sources"] is None
    assert fields["mcp_connections"] is None


def test_check_reports_missing_profile_field_instead_of_crashing(tmp_path, monkeypatch, capsys):
    """End-to-end through check(): a profile missing a field entirely must surface as a normal FAIL
    with the existing 'resolved ... is missing/empty' message, not an uncaught exception."""
    doc = _good_backup_doc()
    del doc["profiles"]["fleet"]["sources"]
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "ROUTINE BACKUP CHECK: FAIL" in out
    assert "resolved sources is missing/empty" in out


def test_restore_rejects_entry_whose_resolved_fields_are_missing_instead_of_emitting_none(
        tmp_path, monkeypatch):
    """DEFECT (2026-08-08): restore() used to validate ONLY that a profile NAME existed and that the
    schedule wasn't CRON_UNCONFIRMED -- it never ran an entry through _resolved_fields_errors() the way
    check() does (see test_check_reports_missing_profile_field_instead_of_crashing above, same
    corrupted-profile scenario). Once _resolve_fields() switched to p.get(...) for every profile field
    (test_resolve_fields_handles_profile_missing_a_field_instead_of_raising_keyerror above), a profile
    missing a required key stopped raising KeyError and started silently resolving to None instead --
    so WITHOUT this check, restore(['D1']) below would return ZERO errors and a create body containing
    'sources': None, ready to hand straight to a live RemoteTrigger create call. That is a silent wrong-
    restore of a live scheduled routine -- strictly worse than the crash it replaced. restore() must
    refuse the same broken entry check() already flags, the same way it already refuses a
    CRON_UNCONFIRMED schedule or an unknown profile name."""
    doc = _good_backup_doc()
    del doc["profiles"]["fleet"]["sources"]
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    bodies, errors, _ = rb.restore(["D1"])
    assert bodies == []
    assert len(errors) == 1
    assert "D1" in errors[0] and "resolved sources is missing/empty" in errors[0]


def test_notifications_roundtrip_as_override_and_reaches_restore_body(tmp_path, monkeypatch):
    """A routine whose push-notification toggle differs from its profile must be recorded as an
    explicit override AND must come back out in the restore body -- a non-default notifications
    override is still a valid thing an entry can carry even though every routine is currently silent
    (SL1-SL5 used to push-notify while the rest of the fleet ran silent, before the 2026-08-01
    fleet-wide normalisation retired that split). A restore that silently dropped an override would
    have left the strategy-lifecycle routines quiet back when the split existed -- exactly what the
    2026-08-01 recreation did before this was wired up."""
    _wire(tmp_path, monkeypatch)
    pushy = {"channel": {"email": False, "push": True, "slack": False}}
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger(notifications=pushy)]})))
    assert rb.load_backup()["routines"]["D1"]["overrides"]["notifications"] == pushy
    bodies, errors, _ = rb.restore(["D1"])
    assert errors == [] and bodies[0][1]["notifications"] == pushy


# ---- load_backup(): fresh-checkout fallback ----------------------------------------------------------
def test_load_backup_returns_default_profiles_skeleton_when_file_absent(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch, backup_doc=None)
    doc = rb.load_backup()
    assert doc["profiles"] == rb.DEFAULT_PROFILES
    assert doc["routines"] == {} and doc["_unmatched"] == {}


# ---- ingest(): end-to-end merge into ops/routine_backup.json ----------------------------------------
def test_ingest_matches_by_trigger_id_and_writes_backup(tmp_path, monkeypatch):
    _, _, _, backup = _wire(tmp_path, monkeypatch)
    infile = tmp_path / "in.json"
    infile.write_text(json.dumps({"data": [_raw_trigger()]}))

    result = rb.ingest(str(infile))
    assert result == {"added": ["D1"], "updated": [], "unchanged": [], "unmatched": [],
                       "conflicts": [], "unconfirmed_cron": []}

    doc = json.loads(backup.read_text())
    assert doc["routines"]["D1"]["trigger_id"] == "trig_D1AAAA"
    assert doc["routines"]["D1"]["profile"] == "fleet"
    assert "overrides" not in doc["routines"]["D1"]
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}", doc["_meta"]["last_ingested"])


def test_ingest_is_idempotent_second_run_reports_unchanged(tmp_path, monkeypatch):
    _, _, _, _ = _wire(tmp_path, monkeypatch)
    infile = tmp_path / "in.json"
    infile.write_text(json.dumps({"data": [_raw_trigger()]}))
    rb.ingest(str(infile))
    result = rb.ingest(str(infile))
    assert result["added"] == [] and result["unchanged"] == ["D1"]


def test_ingest_cleanly_overwrites_cron_on_a_later_run(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    infile = tmp_path / "in.json"
    infile.write_text(json.dumps({"data": [_raw_trigger(cron="0 16 * * *")]}))
    rb.ingest(str(infile))
    infile.write_text(json.dumps({"data": [_raw_trigger(cron="0 17 * * *")]}))
    result = rb.ingest(str(infile))
    assert result["updated"] == ["D1"]
    doc = rb.load_backup()
    assert doc["routines"]["D1"]["cron_expression"] == "0 17 * * *"


def test_ingest_flags_unconfirmed_cron(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    infile = tmp_path / "in.json"
    infile.write_text(json.dumps({"data": [_raw_trigger(cron="")]}))
    result = rb.ingest(str(infile))
    assert result["unconfirmed_cron"] == ["D1"]


def test_ingest_routes_personal_out_of_scope_trigger_to_its_own_entry(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    infile = tmp_path / "in.json"
    infile.write_text(json.dumps({"data": [_raw_trigger(
        tid="trig_PERSONAL", name="Some Personal Research Routine",
        content="Deep research something unrelated.",
        environment_id="env_PERSONAL_ENV",
        allowed_tools=list(rb._PERSONAL_TOOLS),
        sources=[{"git_repository": {"url": "https://github.com/JackOfSpade/Other-Repo"}}],
        connections=[{"connector_uuid": "u-cal", "name": "Google-Calendar", "url": "https://cal"}])]}))
    result = rb.ingest(str(infile))
    assert result["added"] == ["personal_some_personal_research_routine"]
    doc = rb.load_backup()
    entry = doc["routines"]["personal_some_personal_research_routine"]
    assert entry["profile"] == "personal"
    assert "overrides" not in entry   # matches the personal TEST_PROFILES exactly -- ingest() only
                                       # sets the key `if overrides:`, so `{}` is a dead branch
    assert doc["_unmatched"] == {}


def test_ingest_records_genuinely_unmatched_trigger_without_dropping_it(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    infile = tmp_path / "in.json"
    infile.write_text(json.dumps({"data": [_raw_trigger(
        tid="trig_MYSTERY", name="Mystery Routine", content="unrelated instruction text entirely")]}))
    result = rb.ingest(str(infile))
    assert result["added"] == [] and result["unmatched"] == ["trig_MYSTERY"]
    doc = rb.load_backup()
    assert "trig_MYSTERY" in doc["_unmatched"]
    assert doc["_unmatched"]["trig_MYSTERY"]["name"] == "Mystery Routine"
    assert "D1" not in doc["routines"] and "Mystery Routine" not in doc["routines"]


def test_ingest_accepts_a_directory_of_files(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    indir = tmp_path / "indir"
    indir.mkdir()
    (indir / "a.json").write_text(json.dumps({"data": [_raw_trigger(tid="trig_D1AAAA")]}))
    (indir / "b.json").write_text(json.dumps({"trigger": _raw_trigger(
        tid="trig_OPS2AAAA", name="OPS2. Catch-up Executor — regular routine",
        content="Read Claude_Task_Plan.md. Perform OPS2. Catch-up Executor — regular routine.")}))
    result = rb.ingest(str(indir))
    assert sorted(result["added"]) == ["D1", "OPS2"]


# ---- ingest(): dedup raw triggers by trigger id before classification (2026-08-08) --------------------
def test_ingest_directory_with_same_trigger_in_two_files_does_not_double_count(tmp_path, monkeypatch):
    """The same trigger id can legitimately appear in more than one file of a directory ingest (e.g.
    overlapping RemoteTrigger `list` pages saved separately). Before the dedup fix, ingest()'s loop
    classified each occurrence separately, so this routine landed in BOTH 'added' (relative to the
    empty starting backup) and 'unchanged'/'updated' (relative to the entry the first occurrence had
    just written) -- double-counted even though doc["routines"]["D1"] only ever ends up holding the
    LAST occurrence's data (plain dict assignment is itself last-one-wins)."""
    _wire(tmp_path, monkeypatch)
    indir = tmp_path / "indir"
    indir.mkdir()
    (indir / "a.json").write_text(json.dumps({"data": [_raw_trigger(cron="0 16 * * *")]}))
    (indir / "b.json").write_text(json.dumps({"data": [_raw_trigger(cron="0 17 * * *")]}))
    result = rb.ingest(str(indir))
    assert result["added"] == ["D1"]
    assert result["updated"] == [] and result["unchanged"] == []
    # the LAST occurrence (b.json, 17:00) wins, matching this codebase's last-one-wins convention.
    assert rb.load_backup()["routines"]["D1"]["cron_expression"] == "0 17 * * *"


def test_dedup_raw_triggers_keeps_last_occurrence_by_trigger_id():
    raws = [{"id": "t1", "v": "first"}, {"id": "t2", "v": "other"}, {"id": "t1", "v": "second"}]
    got = rb._dedup_raw_triggers(raws)
    assert got == [{"id": "t1", "v": "second"}, {"id": "t2", "v": "other"}]


def test_dedup_raw_triggers_leaves_id_less_raws_alone():
    raws = [{"name": "no id here"}, {"name": "also no id"}]
    assert rb._dedup_raw_triggers(raws) == raws


# ---- ingest(): run_once_at one-shot storage (B1) -------------------------------------------------------
def test_ingest_stores_run_once_at_and_omits_cron_key_entirely(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    infile = _write(tmp_path, "in.json",
                     {"data": [_raw_trigger(cron="", run_once_at="2099-06-01T12:00:00Z")]})
    rb.ingest(str(infile))
    entry = rb.load_backup()["routines"]["D1"]
    assert entry["run_once_at"] == "2099-06-01T12:00:00Z"
    assert "cron_expression" not in entry


def test_ingest_recurring_entry_has_no_run_once_at_key(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))
    entry = rb.load_backup()["routines"]["D1"]
    assert entry["cron_expression"] == "0 16 * * *"
    assert "run_once_at" not in entry


# ---- ingest(): _unmatched is cleared once a stale trigger becomes matchable (B4) ------------------------
def test_ingest_clears_stale_unmatched_entry_once_it_becomes_matchable(tmp_path, monkeypatch):
    _, _, trigger_ids_path, _ = _wire(tmp_path, monkeypatch)
    infile = _write(tmp_path, "in.json", {"data": [_raw_trigger(
        tid="trig_NEWD1", name="A New Trigger", content="unrelated text entirely")]})

    result = rb.ingest(str(infile))
    assert result["unmatched"] == ["trig_NEWD1"]
    assert "trig_NEWD1" in rb.load_backup()["_unmatched"]

    # ops/trigger_ids.json is fixed out-of-band to know this trigger_id maps to D1.
    tid_doc = json.loads(trigger_ids_path.read_text())
    tid_doc["D1"] = {"trigger_id": "trig_NEWD1", "verified_via": "api"}
    trigger_ids_path.write_text(json.dumps(tid_doc))

    result2 = rb.ingest(str(infile))
    assert result2["added"] == ["D1"]
    backup = rb.load_backup()
    assert "D1" in backup["routines"]
    assert "trig_NEWD1" not in backup["_unmatched"], (
        "stale _unmatched copy must be cleared once matchable -- otherwise `restore` with no args "
        "would rebuild it as a DUPLICATE live trigger")


# ---- ingest(): trigger_id vs instruction conflict is recorded, not silently resolved (B5) ----------------
def test_ingest_records_conflict_and_leaves_existing_entries_untouched(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "first.json", {"data": [_raw_trigger()]})))
    before = rb.load_backup()["routines"]["D1"]

    # trigger_id resolves to D1 (per _wire's trigger_ids.json), but the instruction core matches
    # OPS2's canonical instruction in _wire's triggers.json -- a genuine disagreement.
    conflicting = _raw_trigger(
        tid="trig_D1AAAA",
        content="Read Claude_Task_Plan.md. Perform OPS2. Catch-up Executor — regular routine."
                + ADDENDUM)
    result = rb.ingest(str(_write(tmp_path, "second.json", {"data": [conflicting]})))

    assert result["conflicts"] == [
        {"trigger_id": "trig_D1AAAA", "trigger_id_routine": "D1", "instruction_routine": "OPS2"}]
    doc = rb.load_backup()
    assert doc["routines"]["D1"] == before   # untouched, not corrupted with OPS2's instruction
    assert "OPS2" not in doc["routines"]


# ---- ingest(): two DISTINCT live triggers resolving to one routine id -----------------------------------
@pytest.mark.parametrize("order", [("trig_D1AAAA", "trig_RECREATED"), ("trig_RECREATED", "trig_D1AAAA")])
def test_ingest_records_a_duplicate_live_trigger_instead_of_silently_dropping_one(
        tmp_path, monkeypatch, order):
    """REGRESSION (quality pass 2026-08-22). Two DISTINCT trigger_ids can resolve to the SAME
    routine id: trig_D1AAAA matches D1 by trigger_id (_wire's trigger_ids.json), while a recreated
    trigger carrying D1's canonical instruction matches D1 by the instruction fallback. That is the
    real duplicate-live-trigger state -- a routine recreated without deleting the old trigger --
    which B4's own comment in ingest() warns a `restore` can produce.

    Neither existing guard caught it: _dedup_raw_triggers() only collapses repeats of the SAME
    trigger_id, and match_conflict() compares the two match SOURCES for a single trigger, not two
    triggers claiming one routine. So the second raw simply overwrote the first's stored entry and
    exactly one of the two LIVE triggers was recorded nowhere at all -- not in `routines`, not in
    `_unmatched`, not in `conflicts` -- breaking ingest()'s own "record it rather than dropping it
    silently" contract and leaving the live duplicate invisible to the backup. Which one survived
    depended on API serialization order, and the summary double-counted the routine in BOTH `added`
    and `updated`.

    Parameterized over both orders because the pre-fix outcome was order-dependent: whichever raw
    came last won, so a test pinning only one order would have missed half the defect."""
    _wire(tmp_path, monkeypatch)
    first, second = order
    raws = [_raw_trigger(tid=first), _raw_trigger(tid=second)]   # same name => same instruction
    result = rb.ingest(str(_write(tmp_path, "in.json", {"data": raws})))

    assert result["conflicts"] == [
        {"trigger_id": second, "duplicate_of_routine": "D1", "kept_trigger_id": first}]
    # The routine is claimed exactly once -- never counted in both added and updated.
    assert result["added"] == ["D1"]
    assert result["updated"] == []
    doc = rb.load_backup()
    assert doc["routines"]["D1"]["trigger_id"] == first, "the first-filed entry must be kept intact"
    # And the loser is not silently swallowed: it is named in the conflict record above.
    assert second not in doc["_unmatched"]


def test_main_ingest_reports_a_duplicate_live_trigger_nonzero(tmp_path, monkeypatch, capsys):
    """The duplicate conflict must reach the operator through the same non-zero CLI path B5 uses --
    cmd_ingest hard-indexed the B5-only keys, so a differently-shaped conflict record would have
    raised KeyError while printing instead of reporting."""
    _wire(tmp_path, monkeypatch)
    raws = [_raw_trigger(tid="trig_D1AAAA"), _raw_trigger(tid="trig_RECREATED")]
    infile = _write(tmp_path, "in.json", {"data": raws})
    monkeypatch.setattr("sys.argv", ["routine_backup.py", "ingest", str(infile)])
    assert rb.main() == 1
    out = capsys.readouterr().out
    assert "CONFLICT" in out and "DUPLICATE live trigger" in out
    assert "trig_RECREATED" in out and "trig_D1AAAA" in out


def test_ingest_same_trigger_id_twice_is_still_deduped_not_a_conflict(tmp_path, monkeypatch):
    """Guard against the new check over-firing: the SAME trigger_id appearing twice in one payload
    (e.g. a merged directory of overlapping list responses) is _dedup_raw_triggers()'s job and is
    last-one-wins by design -- it must NOT be reported as a duplicate-live-trigger conflict."""
    _wire(tmp_path, monkeypatch)
    raws = [_raw_trigger(tid="trig_D1AAAA"), _raw_trigger(tid="trig_D1AAAA")]
    result = rb.ingest(str(_write(tmp_path, "in.json", {"data": raws})))
    assert result["conflicts"] == []
    assert result["added"] == ["D1"]


def test_ingest_records_a_duplicate_when_both_colliding_triggers_are_id_less(tmp_path, monkeypatch):
    """REGRESSION (routine-backup#3, 2026-09-02). The duplicate-live-trigger guard above
    (test_ingest_records_a_duplicate_live_trigger_instead_of_silently_dropping_one) only ever
    exercised two DISTINCT non-None trigger_ids -- but `claimed_by[rid]` is set to
    `normalized["trigger_id"]`, which is legitimately None for a raw with no id/trigger_id field
    (normalize_trigger()'s `raw.get("id") or raw.get("trigger_id")`), and _dedup_raw_triggers()
    deliberately keeps every id-less raw as its own entry rather than collapsing them together (its
    own docstring). The OLD guard was `claimant is not None and claimant != normalized["trigger_id"]`
    -- the exact `None == None` null-coalescing accident _trigger_id_match() was fixed for one call
    earlier in this file (routine-backup#1) -- so once the FIRST id-less raw claimed D1 (setting
    claimed_by["D1"] = None), a SECOND, genuinely distinct id-less raw also resolving to D1 via the
    instruction fallback sailed straight past the guard (`None is not None` is False) and silently
    overwrote doc["routines"]["D1"], with nothing recorded in conflicts, _unmatched, or anywhere else.

    Both raws share the same name/instruction (so both resolve to D1 via _instruction_match, exactly
    as the id-less/recreated-trigger scenario the guard exists for), but differ in `enabled` so an
    overwrite is observable rather than silently landing an identical entry -- the old code fails this
    by leaving doc['routines']['D1']['enabled'] flipped to the SECOND raw's value with zero conflict
    recorded; the new membership-only guard (`rid in claimed_by`) catches it regardless of either
    trigger_id being None."""
    _wire(tmp_path, monkeypatch)
    raws = [_raw_trigger(tid=None, enabled=True), _raw_trigger(tid=None, enabled=False)]
    result = rb.ingest(str(_write(tmp_path, "in.json", {"data": raws})))

    assert result["conflicts"] == [
        {"trigger_id": None, "duplicate_of_routine": "D1", "kept_trigger_id": None}]
    assert result["added"] == ["D1"]
    assert result["updated"] == []
    doc = rb.load_backup()
    assert doc["routines"]["D1"]["enabled"] is True, "the first-filed raw's data must survive intact"


# ---- ingest(): the synthetic `__no_id__:` _unmatched key must never collapse two live triggers -------
def test_ingest_keeps_two_id_less_unmatched_raws_sharing_a_60_char_core(tmp_path, monkeypatch):
    """REGRESSION (quality pass 2026-09-04). The `_unmatched` key for an id-less raw is
    `__no_id__:<first 60 chars of the core instruction>`, assigned into doc["_unmatched"] with a plain
    dict assignment -- so two DISTINCT id-less triggers whose cores agree for 60 characters collapsed
    onto ONE key: the first was recorded NOWHERE (not `routines`, not `_unmatched`, not `conflicts`),
    a restore rebuilt only one of the two, and the summary printed the same key twice, over-reporting
    the count. That is the same "record it rather than dropping it silently" contract violation the
    duplicate-live-trigger guard three lines below was hardened for twice (2026-08-22, 2026-09-02).
    Reachable via an operator-saved RemoteTrigger payload missing `id`/`trigger_id`, exactly the input
    _dedup_raw_triggers() deliberately preserves rather than collapsing."""
    _wire(tmp_path, monkeypatch)
    core = "x" * 60
    raws = [_raw_trigger(tid=None, name="Zed A", content=f"{core} AAAA"),
            _raw_trigger(tid=None, name="Zed B", content=f"{core} BBBB")]
    result = rb.ingest(str(_write(tmp_path, "in.json", {"data": raws})))

    doc = rb.load_backup()
    assert len(doc["_unmatched"]) == 2, "both live triggers must be recorded, not one overwritten"
    assert sorted(e["instruction"] for e in doc["_unmatched"].values()) == [
        f"{core} AAAA", f"{core} BBBB"]
    assert len(set(result["unmatched"])) == 2, "the summary must name two distinct keys, not one twice"
    assert result["unmatched"] == sorted(doc["_unmatched"])


def test_ingest_keeps_two_id_less_unmatched_raws_with_empty_instructions(tmp_path, monkeypatch):
    """The cheaper real-world trigger for the same collapse: normalize_trigger() yields
    instruction="" whenever `ccr.events` is empty (a truncated/partial saved payload), so EVERY such
    raw keys to the literal "__no_id__:" regardless of what it actually is."""
    _wire(tmp_path, monkeypatch)
    raws = []
    for name in ("Empty One", "Empty Two"):
        raw = _raw_trigger(tid=None, name=name)
        raw["job_config"]["ccr"]["events"] = []
        raws.append(raw)
    result = rb.ingest(str(_write(tmp_path, "in.json", {"data": raws})))

    doc = rb.load_backup()
    assert sorted(e["name"] for e in doc["_unmatched"].values()) == ["Empty One", "Empty Two"]
    assert result["unmatched"] == ["__no_id__:", "__no_id__:#2"]


def test_ingest_id_less_raw_ingested_twice_reuses_its_key(tmp_path, monkeypatch):
    """The suffix must fire on a genuine COLLISION only, never on a re-ingest of the same raw --
    otherwise repeated ingests of one unchanged payload would pile up `#2`, `#3`, ... copies of the
    same trigger, and a restore-all would rebuild it several times over."""
    _wire(tmp_path, monkeypatch)
    infile = _write(tmp_path, "in.json", {"data": [
        _raw_trigger(tid=None, name="Zed", content="unrelated instruction text entirely")]})
    rb.ingest(str(infile))
    result = rb.ingest(str(infile))
    assert list(rb.load_backup()["_unmatched"]) == ["__no_id__:unrelated instruction text entirely"]
    assert result["unmatched"] == ["__no_id__:unrelated instruction text entirely"]


def test_ingest_id_less_raw_with_a_CHANGED_config_updates_its_key_in_place(tmp_path, monkeypatch):
    """REGRESSION (review of the 2026-09-04 collision fix). The collision test must be scoped to keys
    claimed by THIS ingest run, not to the persisted doc["_unmatched"]. Testing against the persisted
    doc with exact value equality meant an id-less trigger whose config CHANGED between ingests was
    filed under a fresh `#N` while its stale copy survived at the base key forever -- nothing prunes
    it, since B4's cleanup pops by trigger_id and an id-less entry never has one. That is precisely
    the stale-`_unmatched`-copy hazard the branch's own comment rules out for the trigger_id branch
    (see test_ingest_unmatched_entry_with_a_trigger_id_is_still_updated_in_place below), reintroduced
    on the id-less side; each further config change appended another `#N`."""
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "a.json", {"data": [
        _raw_trigger(tid=None, name="Zed", content="an unidentifiable thing", cron="0 1 * * *")]})))
    result = rb.ingest(str(_write(tmp_path, "b.json", {"data": [
        _raw_trigger(tid=None, name="Zed", content="an unidentifiable thing", cron="0 2 * * *")]})))

    unmatched = rb.load_backup()["_unmatched"]
    assert list(unmatched) == ["__no_id__:an unidentifiable thing"], (
        "a changed id-less config must UPDATE its single entry, not mint a `#N` beside a stale copy")
    assert unmatched["__no_id__:an unidentifiable thing"]["cron_expression"] == "0 2 * * *"
    assert result["unmatched"] == ["__no_id__:an unidentifiable thing"]


def test_ingest_same_id_less_raw_twice_in_ONE_payload_stores_one_entry(tmp_path, monkeypatch):
    """The value-equality half of the collision test is load-bearing too: run-scoping ALONE would
    store `__no_id__:X` and `__no_id__:X#2` with identical values when the SAME raw appears twice in
    one payload -- the very "pile up #2, #3 copies of the same trigger" hazard
    test_ingest_id_less_raw_ingested_twice_reuses_its_key guards across runs. That input is reachable:
    _dedup_raw_triggers() collapses only NON-None trigger_ids (two overlapping saved `list` pages in a
    directory ingest are its own docstring's example), so two identical id-less raws survive dedup as
    separate entries. The two collision tests above use DISTINCT content and would not catch it."""
    _wire(tmp_path, monkeypatch)
    raw = _raw_trigger(tid=None, name="Zed", content="an unidentifiable thing")
    result = rb.ingest(str(_write(tmp_path, "in.json", {"data": [raw, dict(raw)]})))

    assert list(rb.load_backup()["_unmatched"]) == ["__no_id__:an unidentifiable thing"], (
        "the same raw twice in one payload must reuse its key, not store an identical `#2` duplicate")
    assert result["unmatched"] == ["__no_id__:an unidentifiable thing"]


def test_ingest_unmatched_entry_with_a_trigger_id_is_still_updated_in_place(tmp_path, monkeypatch):
    """The suffix is scoped to the id-less branch on purpose. An unmatched trigger that HAS a
    trigger_id must keep updating its single `_unmatched` entry in place across ingests: suffixing it
    would leave the stale copy under the un-suffixed key forever, and a `restore` with no args would
    rebuild that stale copy as a DUPLICATE live trigger -- exactly the hazard B4's comment in ingest()
    warns about."""
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "a.json", {"data": [
        _raw_trigger(tid="trig_UNKNOWN", name="Mystery", content="totally unrelated")]})))
    rb.ingest(str(_write(tmp_path, "b.json", {"data": [
        _raw_trigger(tid="trig_UNKNOWN", name="Mystery renamed", content="totally unrelated, v2")]})))
    unmatched = rb.load_backup()["_unmatched"]
    assert list(unmatched) == ["trig_UNKNOWN"]
    assert unmatched["trig_UNKNOWN"]["name"] == "Mystery renamed"


# ---- ingest/restore: enabled=False must survive end to end (mutation gap 2) -----------------------------
def test_build_create_body_preserves_a_disabled_routine(tmp_path, monkeypatch):
    """Two REAL routines are deliberately paused (enabled=False) -- a restore must never re-enable
    them. No other test in this suite exercises enabled=False through ingest+restore."""
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger(enabled=False)]})))
    assert rb.load_backup()["routines"]["D1"]["enabled"] is False
    bodies, errors, _ = rb.restore(["D1"])
    assert errors == []
    assert bodies[0][1]["enabled"] is False


# ---- restore(): body shape, fresh uuid, no volatile fields --------------------------------------------
def test_restore_body_shape_matches_remotetrigger_create_contract(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))

    bodies, errors, note = rb.restore(["D1"])
    assert errors == [] and note is False
    assert [rid for rid, _ in bodies] == ["D1"]
    body = bodies[0][1]
    assert set(body) == {"name", "cron_expression", "enabled", "job_config", "mcp_connections",
                         "notifications"}
    # Pin the actual VALUE of every profile-derived field, not just its presence (F1, 2026-08-02
    # audit). Mutation testing proved forcing autofix_on_pr_create=False, environment_id, or model to
    # a wrong constant inside build_create_body() shipped green when this test only asserted
    # set(sc) == {...}. Expected literals below are the _raw_trigger() fixture's OWN defaults (see
    # its signature above) -- deliberately hardcoded here rather than recomputed via
    # rb._resolve_fields()/rb.derive_profile(), since re-deriving through the very functions under
    # test would be self-confirming and would not catch these mutants.
    assert body["name"] == "D1. Test Routine — deep research"
    assert body["enabled"] is True   # not just present -- pin the actual VALUE the fixture carries
    assert body["cron_expression"] == "0 16 * * *"
    # TEST_PROFILES' 'fleet' mcp_connections (module-level, above) deliberately has only 3 keys per
    # connection -- the pre-2026-08-08 shape -- to prove _restore_conn() (_assemble_create_body)
    # explicitly defaults the per-tool policy fields onto a restore body even when the SOURCE data
    # (here, the profile itself) never carried them, rather than leaving them silently absent.
    assert body["mcp_connections"] == [
        {"connector_uuid": "u-fmp", "name": "FMP", "url": "https://fmp/mcp",
         "permitted_tools": [], "tool_policy_overrides": [], "clear_tool_policy_overrides": False},
        {"connector_uuid": "u-gh", "name": "Gmail", "url": "https://gmail/mcp",
         "permitted_tools": [], "tool_policy_overrides": [], "clear_tool_policy_overrides": False},
    ]
    assert body["notifications"] == {"channel": {"email": False, "push": False, "slack": False}}
    ccr = body["job_config"]["ccr"]
    assert set(ccr) == {"environment_id", "session_context", "events"}
    assert ccr["environment_id"] == "env_FLEET"
    sc = ccr["session_context"]
    assert set(sc) == {"model", "allowed_tools", "autofix_on_pr_create", "sources"}
    assert sc["model"] == "claude-opus-5"
    assert sc["allowed_tools"] == list(rb._FLEET_TOOLS)
    assert sc["autofix_on_pr_create"] is True
    assert sc["sources"] == [{"git_repository": {"url": rb.FLEET_REPO_URL}}]
    assert "outcomes" not in sc
    ev = ccr["events"]
    assert len(ev) == 1
    data = ev[0]["data"]
    assert set(data) == {"uuid", "session_id", "type", "parent_tool_use_id", "message"}
    assert data["session_id"] == "" and data["type"] == "user" and data["parent_tool_use_id"] is None
    assert data["message"] == {
        "content": f"Read Claude_Task_Plan.md. Perform D1. Test Routine — deep research.{ADDENDUM}",
        "role": "user",
    }
    # The instruction in the create body must come from the SNAPSHOT's stored entry, not be
    # re-derived from ops/triggers.json at restore time -- the whole point of the backup is that it
    # can rebuild a routine when the live trigger (and anything derived from it) is gone.
    #
    # This line previously read `assert data["message"] == {"content": body_instruction(body),
    # "role": "user"}`, which was TAUTOLOGICAL: body_instruction() just re-reads
    # body[...]["message"]["content"] out of the very object being asserted, so it compared
    # data["message"] against a dict rebuilt from its own content and could not fail independently
    # of the literal assert immediately above it (quality pass 2026-08-22).
    assert body_instruction(body) == rb.load_backup()["routines"]["D1"]["instruction"]
    # no volatile fields anywhere in the body
    dumped = json.dumps(body)
    for f in ("next_run_at", "last_fired_at", "updated_at", "created_at", "ended_reason",
              "suspension_reason", "api_token_hint", "creator"):
        assert f not in dumped


# ---- restore(): per-tool connector policy round-trips through ingest -> restore (2026-08-08) ----------
def test_restore_carries_real_per_tool_policy_through_from_a_live_ingest(tmp_path, monkeypatch):
    """End-to-end: a live connection with genuine permitted_tools/tool_policy_overrides must survive
    ingest() (as an mcp_connections override, since it differs from TEST_PROFILES' 'fleet') and come
    back out UNCHANGED in the restore body -- this is the actual data the 2026-08-01-style incident
    needs to reinstate a hand-tuned per-tool policy, not just the connector list."""
    _wire(tmp_path, monkeypatch)
    policy_conns = [
        {"connector_uuid": "u-fmp", "name": "FMP", "url": "https://fmp/mcp",
         "permitted_tools": ["quote"], "tool_policy_overrides": [], "clear_tool_policy_overrides": False},
        {"connector_uuid": "u-gh", "name": "Gmail", "url": "https://gmail/mcp",
         "permitted_tools": [], "tool_policy_overrides": [{"tool": "create_draft", "policy": "always_ask"}],
         "clear_tool_policy_overrides": False},
    ]
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger(connections=policy_conns)]})))
    entry = rb.load_backup()["routines"]["D1"]
    assert entry["overrides"]["mcp_connections"] == policy_conns

    bodies, errors, _ = rb.restore(["D1"])
    assert errors == []
    assert bodies[0][1]["mcp_connections"] == policy_conns


def test_restore_never_sends_clear_tool_policy_overrides_true_unless_it_was_backed_up_true(
        tmp_path, monkeypatch):
    """SAFETY-CRITICAL (2026-08-08): clear_tool_policy_overrides=true on a RemoteTrigger create WIPES
    the live per-tool policy for that connector. A routine whose backed-up connection never recorded
    this field (e.g. it came from the hand-authored 'fleet' profile, which has no policy keys at all)
    must restore with clear_tool_policy_overrides explicitly False -- never absent-and-ambiguous, and
    absolutely never True by accident."""
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))  # matches 'fleet' exactly
    bodies, errors, _ = rb.restore(["D1"])
    assert errors == []
    for conn in bodies[0][1]["mcp_connections"]:
        assert conn["clear_tool_policy_overrides"] is False


def test_restore_preserves_a_backed_up_clear_tool_policy_overrides_true(tmp_path, monkeypatch):
    """The flip side of the safety rule above: when a live connection genuinely WAS recorded with
    clear_tool_policy_overrides=true, restore must faithfully reproduce that -- the safety rule is
    'never fabricate True', not 'always force False'."""
    _wire(tmp_path, monkeypatch)
    conns = [{"connector_uuid": "u-fmp", "name": "FMP", "url": "https://fmp/mcp",
              "permitted_tools": [], "tool_policy_overrides": [], "clear_tool_policy_overrides": True},
             {"connector_uuid": "u-gh", "name": "Gmail", "url": "https://gmail/mcp",
              "permitted_tools": [], "tool_policy_overrides": [], "clear_tool_policy_overrides": False}]
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger(connections=conns)]})))
    bodies, errors, _ = rb.restore(["D1"])
    assert errors == []
    by_uuid = {c["connector_uuid"]: c for c in bodies[0][1]["mcp_connections"]}
    assert by_uuid["u-fmp"]["clear_tool_policy_overrides"] is True
    assert by_uuid["u-gh"]["clear_tool_policy_overrides"] is False


def test_restore_conn_defaults_missing_policy_fields_without_raising():
    """_restore_conn() (the helper _assemble_create_body uses for every mcp_connections element) must
    default a connection missing the policy keys entirely -- e.g. a hand-authored 'profiles' connector
    -- to ([], [], False), never raise and never fabricate a non-empty/True value."""
    out = rb._restore_conn({"connector_uuid": "u-x", "name": "X", "url": "https://x"})
    assert out == {"connector_uuid": "u-x", "name": "X", "url": "https://x",
                    "permitted_tools": [], "tool_policy_overrides": [],
                    "clear_tool_policy_overrides": False}


def body_instruction(body):
    return body["job_config"]["ccr"]["events"][0]["data"]["message"]["content"]


def _write(tmp_path, name, obj):
    p = tmp_path / name
    p.write_text(json.dumps(obj))
    return p


def test_write_backup_uses_a_same_directory_atomic_replace(tmp_path, monkeypatch):
    _, _, _, backup = _wire(tmp_path, monkeypatch)
    seen = []
    real_replace = rb.os.replace

    def capture_replace(source, destination):
        seen.append((source, destination))
        assert os.path.dirname(source) == str(tmp_path)
        assert destination == str(backup)
        real_replace(source, destination)

    monkeypatch.setattr(rb.os, "replace", capture_replace)
    rb.write_backup({"_meta": {"atomic": True}, "profiles": {}, "routines": {}, "_unmatched": {}})
    assert seen
    assert json.loads(backup.read_text())["_meta"]["atomic"] is True
    assert not list(tmp_path.glob(f".{backup.name}.*.tmp"))


def test_restore_generates_a_fresh_uuid_each_call(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))

    bodies1, _, _ = rb.restore(["D1"])
    bodies2, _, _ = rb.restore(["D1"])
    uuid1 = bodies1[0][1]["job_config"]["ccr"]["events"][0]["data"]["uuid"]
    uuid2 = bodies2[0][1]["job_config"]["ccr"]["events"][0]["data"]["uuid"]
    assert uuid1 != uuid2
    # lowercase uuid4, valid on both
    for u in (uuid1, uuid2):
        assert u == u.lower()
        assert uuid.UUID(u).version == 4


def test_restore_no_args_restores_every_routine_and_notes_unmatched(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    infile = _write(tmp_path, "in.json", {"data": [
        _raw_trigger(),
        _raw_trigger(tid="trig_OPS2AAAA", name="OPS2. Catch-up Executor — regular routine",
                     content="Read Claude_Task_Plan.md. Perform OPS2. Catch-up Executor — regular routine."),
        _raw_trigger(tid="trig_MYSTERY", name="Mystery", content="totally unrelated"),
    ]})
    rb.ingest(str(infile))
    bodies, errors, note_unmatched = rb.restore([])
    assert sorted(rid for rid, _ in bodies) == ["D1", "OPS2"]
    assert errors == []
    assert note_unmatched is True   # _unmatched has the mystery trigger, and no ids were requested


def test_restore_explicit_ids_never_sets_unrestored_unmatched_note(tmp_path, monkeypatch):
    """has_unrestored_unmatched must depend on whether routine_ids was EMPTY (a 'restore all'), not
    merely on whether `_unmatched` happens to be non-empty (mutation gap 5) -- an explicit, targeted
    restore of D1 must never claim there's an unreviewed unmatched trigger sitting around unrestored,
    even though one genuinely exists in the backup."""
    _wire(tmp_path, monkeypatch)
    infile = _write(tmp_path, "in.json", {"data": [
        _raw_trigger(),
        _raw_trigger(tid="trig_MYSTERY", name="Mystery", content="totally unrelated"),
    ]})
    rb.ingest(str(infile))
    assert rb.load_backup()["_unmatched"]   # sanity: _unmatched is genuinely non-empty here
    _bodies, errors, note_unmatched = rb.restore(["D1"])
    assert errors == []
    assert note_unmatched is False


def test_restore_unknown_routine_id_is_an_error_not_a_crash(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))
    bodies, errors, _ = rb.restore(["D1", "NOT_A_ROUTINE"])
    assert [rid for rid, _ in bodies] == ["D1"]
    assert len(errors) == 1 and "NOT_A_ROUTINE" in errors[0] and "not in" in errors[0]


def test_restore_can_restore_an_unmatched_entry_by_its_trigger_id(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    infile = _write(tmp_path, "in.json", {"data": [
        _raw_trigger(tid="trig_MYSTERY", name="Mystery", content="totally unrelated")]})
    rb.ingest(str(infile))
    bodies, errors, _ = rb.restore(["trig_MYSTERY"])
    assert errors == []
    assert bodies[0][0] == "trig_MYSTERY"
    assert bodies[0][1]["name"] == "Mystery"


def _corrupt_schedule_doc(tmp_path, monkeypatch, d1_schedule):
    """A backup doc where D1 carries `d1_schedule` (a dict of schedule keys) and D2 is healthy.
    Used to prove one corrupt entry never takes the healthy sibling down with it."""
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))
    doc = json.loads((tmp_path / "routine_backup.json").read_text())
    d1 = doc["routines"]["D1"]
    d2 = copy.deepcopy(d1)
    d2["name"] = "D2 healthy"
    doc["routines"]["D2"] = d2
    d1.pop("cron_expression", None)
    d1.pop("run_once_at", None)
    d1.update(d1_schedule)
    (tmp_path / "routine_backup.json").write_text(json.dumps(doc))
    return doc


@pytest.mark.parametrize("schedule,expected_phrase", [
    ({"cron_expression": "0 16 * * *", "run_once_at": "2099-01-01T00:00:00Z"}, "BOTH"),
    ({}, "NEITHER"),
])
def test_restore_reports_a_corrupt_schedule_shape_instead_of_crashing_the_whole_run(
        tmp_path, monkeypatch, schedule, expected_phrase):
    """REGRESSION (quality pass 2026-08-22). check() validates the B1 schedule SHAPE on every entry
    via _schedule_errors(); restore() did not. An entry with BOTH cron_expression and run_once_at
    (or NEITHER) therefore passed every guard restore() does run and reached the ValueError inside
    _assemble_create_body -- an UNCAUGHT exception out of restore(), aborting the entire run.

    That is the worst possible failure mode for this function: it is the fast-recovery path used
    during an incident (the 2026-08-01 routine-deletion event this module exists for), so a single
    corrupt entry in the snapshot took down the restore of every HEALTHY routine alongside it and
    handed the operator a raw traceback instead of a create body. Every sibling guard in restore()
    (missing profile, empty resolved fields, CRON_UNCONFIRMED, past one-shot) exists precisely to
    degrade one bad entry into one error message; this one was missing."""
    _corrupt_schedule_doc(tmp_path, monkeypatch, schedule)
    bodies, errors, _ = rb.restore([])          # restore-all: must not raise
    assert [rid for rid, _ in bodies] == ["D2"], "the healthy sibling must still be restorable"
    assert len(errors) == 1
    assert "D1" in errors[0] and expected_phrase in errors[0]


def test_restore_rejects_an_unmatched_entry_with_a_corrupt_schedule_shape(tmp_path, monkeypatch):
    """The `_unmatched` branch got no schedule-shape guard either, and its entries are the least
    trustworthy in the file -- an unidentified live trigger stored verbatim, and the one part of
    the snapshot an operator is invited to hand-edit. check() never inspects `_unmatched` at all,
    so nothing upstream would catch it first."""
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [
        _raw_trigger(tid="trig_MYSTERY", name="Mystery", content="totally unrelated")]})))
    doc = json.loads((tmp_path / "routine_backup.json").read_text())
    doc["_unmatched"]["trig_MYSTERY"]["run_once_at"] = "2099-01-01T00:00:00Z"   # now BOTH
    (tmp_path / "routine_backup.json").write_text(json.dumps(doc))
    bodies, errors, _ = rb.restore(["trig_MYSTERY"])
    assert bodies == []
    assert len(errors) == 1 and "BOTH" in errors[0]


def test_restore_rejects_an_unmatched_entry_whose_recovery_data_was_wiped(tmp_path, monkeypatch):
    """B3 for the `_unmatched` branch (quality pass 2026-08-22). A payload with
    `session_context: {}` -- a shape reproduced against the LIVE account per this module's
    docstring -- normalizes to environment_id=None, model=None, allowed_tools=[]. The `routines`
    branch has refused that since 2026-08-08; the `_unmatched` branch restored it SILENTLY, with
    zero errors, printing a create body carrying `"environment_id": null` ready to hand to a live
    RemoteTrigger create call. That is the exact 'crash traded for silent wrong-restore' the
    routines-branch guard was added to prevent."""
    _wire(tmp_path, monkeypatch)
    raw = _raw_trigger(tid="trig_WIPED", name="Wiped", content="totally unrelated")
    raw["job_config"]["ccr"]["session_context"] = {}
    raw["job_config"]["ccr"].pop("environment_id", None)
    raw["mcp_connections"] = []
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [raw]})))
    bodies, errors, _ = rb.restore(["trig_WIPED"])
    assert bodies == [], "a wiped unmatched entry must never produce a create body"
    assert any("environment_id" in e for e in errors)
    assert any("model" in e for e in errors)


def test_restore_rejects_an_unmatched_entry_whose_instruction_is_empty(tmp_path, monkeypatch):
    """REGRESSION (quality pass 2026-09-04). `instruction` -- the single most load-bearing recovery
    field, the thing that IS the routine -- had no guard anywhere: not in _fields_errors (which
    validated the other seven), not in _schedule_errors, not in _one_shot_restore_error, not in the
    CRON_UNCONFIRMED guard. normalize_trigger() yields instruction="" whenever a payload's
    `ccr.events` is empty (a truncated/partial saved payload -- the same wiped-payload class as the
    B3 `session_context: {}` shape reproduced live), and check() never inspects `_unmatched` at all,
    so a restore silently emitted a ready-to-paste create body recreating a live SCHEDULED trigger
    with an EMPTY prompt, reporting zero errors."""
    _wire(tmp_path, monkeypatch)
    raw = _raw_trigger(tid="trig_BLANK", name="Blank", content="totally unrelated")
    raw["job_config"]["ccr"]["events"] = []          # -> normalize_trigger() -> instruction == ""
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [raw]})))
    assert rb.load_backup()["_unmatched"]["trig_BLANK"]["instruction"] == ""
    bodies, errors, _ = rb.restore(["trig_BLANK"])
    assert bodies == [], "an empty-instruction entry must never produce a create body"
    assert any("instruction is missing/empty" in e for e in errors)


def test_restore_rejects_a_routines_entry_whose_instruction_is_blank(tmp_path, monkeypatch):
    """The same guard on the `routines` branch. Whitespace-only counts as empty -- a create body
    whose prompt is " " is no more runnable than one whose prompt is ""."""
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))
    doc = json.loads((tmp_path / "routine_backup.json").read_text())
    doc["routines"]["D1"]["instruction"] = "   "
    (tmp_path / "routine_backup.json").write_text(json.dumps(doc))
    bodies, errors, _ = rb.restore(["D1"])
    assert bodies == []
    assert any("instruction is missing/empty" in e for e in errors)


def test_restore_still_accepts_a_healthy_unmatched_entry(tmp_path, monkeypatch):
    """The guards above must not become a false positive on the normal path. normalize_trigger()
    always supplies a `notifications` default (NOTIFY_SILENT), so a live trigger that carried no
    notifications block still restores cleanly."""
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [
        _raw_trigger(tid="trig_MYSTERY", name="Mystery", content="totally unrelated")]})))
    bodies, errors, _ = rb.restore(["trig_MYSTERY"])
    assert errors == []
    assert bodies[0][0] == "trig_MYSTERY" and bodies[0][1]["name"] == "Mystery"


# ---- _assemble_create_body: exactly one of cron_expression/run_once_at (B1) ---------------------------
_ASSEMBLE_KWARGS = {"name": "x", "enabled": True, "instruction": "i", "environment_id": "e", "model": "m",
                        "allowed_tools": [], "autofix_on_pr_create": True, "sources": [], "mcp_connections": []}


def test_assemble_create_body_rejects_both_cron_and_run_once_at():
    with pytest.raises(ValueError):
        rb._assemble_create_body(cron_expression="0 1 * * *", run_once_at="2099-01-01T00:00:00Z",
                                  **_ASSEMBLE_KWARGS)


def test_assemble_create_body_rejects_neither_cron_nor_run_once_at():
    with pytest.raises(ValueError):
        rb._assemble_create_body(**_ASSEMBLE_KWARGS)


def test_assemble_create_body_emits_only_cron_expression_key():
    body = rb._assemble_create_body(cron_expression="0 1 * * *", **_ASSEMBLE_KWARGS)
    assert body["cron_expression"] == "0 1 * * *"
    assert "run_once_at" not in body


def test_assemble_create_body_emits_only_run_once_at_key():
    body = rb._assemble_create_body(run_once_at="2099-01-01T00:00:00Z", **_ASSEMBLE_KWARGS)
    assert body["run_once_at"] == "2099-01-01T00:00:00Z"
    assert "cron_expression" not in body


# ---- restore(): one-shot (run_once_at) entries (B1) ----------------------------------------------------
def _one_shot_backup_doc(run_once_at, *, enabled=True):
    profiles = copy.deepcopy(TEST_PROFILES)
    return {
        "_meta": {}, "profiles": profiles,
        "routines": {
            "D1": {
                "trigger_id": "trig_D1AAAA", "name": "D1. Test Routine — deep research",
                "run_once_at": run_once_at, "enabled": enabled, "profile": "fleet",
                "instruction": (f"Read Claude_Task_Plan.md. Perform D1. Test Routine — deep "
                                 f"research.{ADDENDUM}"),
            },
        },
        "_unmatched": {},
    }


def test_build_create_body_emits_run_once_at_not_cron_for_a_one_shot_entry(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch, backup_doc=_one_shot_backup_doc("2099-01-01T12:00:00Z"))
    bodies, errors, _ = rb.restore(["D1"])
    assert errors == []
    body = bodies[0][1]
    assert body.get("run_once_at") == "2099-01-01T12:00:00Z"
    assert "cron_expression" not in body


def test_restore_rejects_past_run_once_at_with_nonzero_exit(tmp_path, monkeypatch, capsys):
    _wire(tmp_path, monkeypatch, backup_doc=_one_shot_backup_doc("2020-01-01T00:00:00Z"))
    monkeypatch.setattr("sys.argv", ["routine_backup.py", "restore", "D1"])
    assert rb.main() == 1
    err = capsys.readouterr().err
    assert "run_once_at" in err and "past" in err.lower()


def test_restore_rejects_malformed_run_once_at(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch, backup_doc=_one_shot_backup_doc("not-a-timestamp"))
    bodies, errors, _ = rb.restore(["D1"])
    assert bodies == []
    assert len(errors) == 1 and "timezone-qualified RFC3339" in errors[0]


def test_restore_no_warning_for_future_run_once_at(tmp_path, monkeypatch, capsys):
    _wire(tmp_path, monkeypatch, backup_doc=_one_shot_backup_doc("2099-01-01T00:00:00Z"))
    monkeypatch.setattr("sys.argv", ["routine_backup.py", "restore", "D1"])
    assert rb.main() == 0
    err = capsys.readouterr().err
    assert "past" not in err.lower()


# ---- restore(): CRON_UNCONFIRMED sentinel is a hard error, never a create body (B2) --------------------
def test_restore_errors_on_cron_unconfirmed_instead_of_emitting_an_invalid_body(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger(cron="")]})))
    assert rb.load_backup()["routines"]["D1"]["cron_expression"] == rb.CRON_UNCONFIRMED

    bodies, errors, _ = rb.restore(["D1"])
    assert bodies == []
    assert len(errors) == 1
    assert "D1" in errors[0] and rb.CRON_UNCONFIRMED in errors[0]


def test_main_restore_returns_nonzero_when_cron_unconfirmed(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger(cron="")]})))
    monkeypatch.setattr("sys.argv", ["routine_backup.py", "restore", "D1"])
    assert rb.main() == 1


# ---- restore(): a stale/missing profile reference is a graceful skip, never a crash (F2, 2026-08-02) --
def test_restore_handles_missing_profile_reference_gracefully(tmp_path, monkeypatch):
    """An entry whose `profile` no longer exists (real scenario: an older snapshot still saying 'sl'
    after that profile was retired, per ops/routine_backup.json's _meta) must not crash restore() with
    an uncaught KeyError from `profiles[entry["profile"]]` -- every other restore failure mode (unknown
    routine id, CRON_UNCONFIRMED) is already handled gracefully by skipping the entry and appending a
    clear message to `errors`; a missing profile must be handled the same way, naming both the routine
    and the missing profile."""
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))
    doc = rb.load_backup()
    doc["routines"]["D1"]["profile"] = "sl"
    rb.write_backup(doc)

    bodies, errors, _ = rb.restore(["D1"])
    assert bodies == []
    assert len(errors) == 1
    assert "D1" in errors[0] and "sl" in errors[0]


def test_main_restore_returns_nonzero_on_missing_profile(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))
    doc = rb.load_backup()
    doc["routines"]["D1"]["profile"] = "sl"
    rb.write_backup(doc)
    monkeypatch.setattr("sys.argv", ["routine_backup.py", "restore", "D1"])
    assert rb.main() == 1


# ---- OPS2 no-addendum special case, across ingest AND check -----------------------------------------
def test_ops2_instruction_has_no_addendum_after_ingest(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch)
    infile = _write(tmp_path, "in.json", {"data": [_raw_trigger(
        tid="trig_OPS2AAAA", name="OPS2. Catch-up Executor — regular routine",
        content="Read Claude_Task_Plan.md. Perform OPS2. Catch-up Executor — regular routine.")]})
    rb.ingest(str(infile))
    doc = rb.load_backup()
    assert doc["routines"]["OPS2"]["instruction"] == (
        "Read Claude_Task_Plan.md. Perform OPS2. Catch-up Executor — regular routine.")
    assert ADDENDUM not in doc["routines"]["OPS2"]["instruction"]


# ---- check(): the four validations + failure modes ---------------------------------------------------
def _good_backup_doc():
    profiles = copy.deepcopy(rb.DEFAULT_PROFILES)
    return {
        "_meta": {"last_ingested": "2026-08-01"},
        "profiles": profiles,
        "routines": {
            "D1": {
                "trigger_id": "trig_D1AAAA", "name": "D1. Test Routine — deep research",
                "cron_expression": "0 16 * * *", "enabled": True, "profile": "fleet",
                "instruction": ("Read Claude_Task_Plan.md. Perform D1. Test Routine — deep research."
                                + ADDENDUM + SCOPE_ADDENDUM
                                + rb.guard_addendum("D1. Test Routine — deep research")),
            },
            "OPS2": {
                "trigger_id": "trig_OPS2AAAA", "name": "OPS2. Catch-up Executor — regular routine",
                "cron_expression": "0 4 * * *", "enabled": True, "profile": "fleet",
                "instruction": ("Read Claude_Task_Plan.md. Perform OPS2. Catch-up Executor — regular "
                                "routine." + SCOPE_ADDENDUM
                                + rb.guard_addendum("OPS2. Catch-up Executor — regular routine")),
            },
        },
        "_unmatched": {},
    }


def test_check_ok_on_a_consistent_backup(tmp_path, monkeypatch, capsys):
    _wire(tmp_path, monkeypatch, backup_doc=_good_backup_doc())
    assert rb.check() == 0
    out = capsys.readouterr().out
    assert "ROUTINE BACKUP CHECK: OK" in out


def test_check_ok_when_profile_connectors_predate_the_per_tool_policy_fields(tmp_path, monkeypatch, capsys):
    """Backward compatibility (2026-08-08): _good_backup_doc() above derives from rb.DEFAULT_PROFILES,
    the REAL production profiles -- pinned here to confirm their mcp_connections entries have exactly
    the old 3 keys, with no permitted_tools/tool_policy_overrides/clear_tool_policy_overrides at all
    (the actual shape of the committed ops/routine_backup.json before this fix). check() must still
    pass cleanly; nothing in the new per-tool-policy comparison/validation code may require those keys
    to be present."""
    doc = _good_backup_doc()
    for p in doc["profiles"].values():
        for conn in p["mcp_connections"]:
            assert set(conn) == {"connector_uuid", "name", "url"}, (
                "this test's premise (profile connectors predate the policy fields) no longer holds -- "
                "update it if DEFAULT_PROFILES' mcp_connections shape intentionally changed")
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 0
    assert "ROUTINE BACKUP CHECK: OK" in capsys.readouterr().out


def test_check_fails_when_backup_file_missing(tmp_path, monkeypatch, capsys):
    _cadence, _triggers, _trigger_ids, backup = _wire(tmp_path, monkeypatch, backup_doc=None)
    assert not backup.exists()
    assert rb.check() == 1
    assert "does not exist" in capsys.readouterr().out


def test_check_fails_on_invalid_json(tmp_path, monkeypatch, capsys):
    _, _, _, backup = _wire(tmp_path, monkeypatch)
    backup.write_text("{not valid json")
    assert rb.check() == 1
    assert "not valid JSON" in capsys.readouterr().out


def test_check_fails_when_a_cadence_routine_is_missing_from_backup(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    del doc["routines"]["OPS2"]
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "OPS2: in ops/cadence.yaml but missing" in out


def test_check_fails_on_instruction_drift_for_a_normal_routine(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["instruction"] = "Read Claude_Task_Plan.md. Perform D1. WRONG TEXT." + ADDENDUM
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    assert "D1: instruction drift" in capsys.readouterr().out


def test_check_fails_when_a_normal_routine_is_missing_its_addendum(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["instruction"] = "Read Claude_Task_Plan.md. Perform D1. Test Routine — deep research."
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    assert "D1: instruction drift" in capsys.readouterr().out


def test_check_fails_when_ops2_incorrectly_carries_the_addendum(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["OPS2"]["instruction"] += ADDENDUM
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "OPS2: instruction drift" in out
    assert "NO addendum" in out


def test_check_fails_when_a_normal_routine_is_missing_its_scope_addendum(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["instruction"] = ("Read Claude_Task_Plan.md. Perform D1. Test Routine — "
                                             "deep research." + ADDENDUM)
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    assert "D1: instruction drift" in capsys.readouterr().out


def test_check_fails_when_ops2_is_missing_its_scope_addendum(tmp_path, monkeypatch, capsys):
    """SCOPE_ADDENDUM carries no OPS2 exception (unlike ADDENDUM) -- OPS2 must have it."""
    doc = _good_backup_doc()
    doc["routines"]["OPS2"]["instruction"] = (
        "Read Claude_Task_Plan.md. Perform OPS2. Catch-up Executor — regular routine.")
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    assert "OPS2: instruction drift" in capsys.readouterr().out


def test_check_fails_on_trigger_id_mismatch(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["trigger_id"] = "trig_WRONG_ID"
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    assert "D1: trigger_id mismatch" in capsys.readouterr().out


def test_check_fails_when_cadence_routine_missing_from_trigger_ids_json(tmp_path, monkeypatch, capsys):
    """BUG FIX (routine-backup#2, 2026-08-31 code-quality pass) regression test: a cadence routine with
    NO entry at all in ops/trigger_ids.json used to make want_tid None and skip the whole trigger_id
    comparison -- so an already-wrong stored trigger_id (here 'trig_WRONG_ID', deliberately never
    checked against anything before this fix) sailed through silently."""
    doc = _good_backup_doc()
    doc["routines"]["D1"]["trigger_id"] = "trig_WRONG_ID"
    _, _, trigger_ids_path, _ = _wire(tmp_path, monkeypatch, backup_doc=doc)
    trigger_ids_doc = json.loads(trigger_ids_path.read_text())
    del trigger_ids_doc["D1"]
    trigger_ids_path.write_text(json.dumps(trigger_ids_doc))
    assert rb.check() == 1
    assert "D1: no trigger_id recorded in ops/trigger_ids.json" in capsys.readouterr().out


def test_check_fails_when_trigger_ids_json_entry_is_missing_the_trigger_id_field(tmp_path, monkeypatch, capsys):
    """Same gap, different shape of the input: an ops/trigger_ids.json entry that EXISTS for the
    routine but was hand-edited without its `trigger_id` key (e.g. a 'verified_via: pending'
    placeholder recorded before the id was known) must be treated the same as a missing entry, not
    silently skipped."""
    doc = _good_backup_doc()
    doc["routines"]["D1"]["trigger_id"] = "trig_WRONG_ID"
    _, _, trigger_ids_path, _ = _wire(tmp_path, monkeypatch, backup_doc=doc)
    trigger_ids_doc = json.loads(trigger_ids_path.read_text())
    trigger_ids_doc["D1"] = {"verified_via": "pending"}
    trigger_ids_path.write_text(json.dumps(trigger_ids_doc))
    assert rb.check() == 1
    assert "D1: no trigger_id recorded in ops/trigger_ids.json" in capsys.readouterr().out


def test_check_fails_when_profile_does_not_exist(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["profile"] = "no_such_profile"
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "D1: profile 'no_such_profile' not in" in out


# ---- check(): a non-personal entry cadence.yaml does not know (2026-11-16) -----------------------------
def test_check_fails_on_a_routines_entry_that_is_not_in_cadence(tmp_path, monkeypatch, capsys):
    """Check (1) only ran cadence -> backup. A retired routine's surviving entry passed `check`, and a
    restore-all (which targets every `routines` key) would have recreated its live trigger."""
    doc = _good_backup_doc()
    doc["routines"]["ZZ9"] = dict(doc["routines"]["D1"], trigger_id="trig_ZZ9")
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    assert "ZZ9: in " in capsys.readouterr().out


def test_check_fails_when_enabled_is_not_a_bool(tmp_path, monkeypatch, capsys):
    """Both create-body builders hard-index entry["enabled"]: a missing key passed `check` and then
    raised KeyError out of a restore-all, taking every healthy body with it."""
    doc = _good_backup_doc()
    del doc["routines"]["D1"]["enabled"]
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    assert "D1: enabled must be true/false (None)" in capsys.readouterr().out


# ---- check(): profile existence checked for EVERY entry, not just cadence-known ones (mutation gap 6) --
def test_check_profile_existence_checked_for_non_cadence_entries_too(tmp_path, monkeypatch, capsys):
    """check()'s docstring claims profile existence is validated for ANY entry, not just ones
    ops/cadence.yaml knows about -- e.g. a 'personal_*' routine. A mutant that narrowed this check to
    cadence-known ids only would miss a broken profile reference on a non-cadence entry."""
    doc = _good_backup_doc()
    doc["routines"]["personal_extra"] = {
        "trigger_id": "trig_PERSONAL_X", "name": "Extra Personal", "cron_expression": "0 6 1 * *",
        "enabled": False, "profile": "no_such_profile", "instruction": "whatever",
    }
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "personal_extra: profile 'no_such_profile' not in" in out


# ---- check(): schedule shape -- exactly one of cron_expression/run_once_at (B1) -------------------------
def test_check_fails_when_entry_has_both_cron_and_run_once_at(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["run_once_at"] = "2099-01-01T00:00:00Z"   # cron_expression already present
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "D1" in out and "BOTH cron_expression and run_once_at" in out


def test_check_fails_when_entry_has_neither_cron_nor_run_once_at(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    del doc["routines"]["D1"]["cron_expression"]
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "D1" in out and "NEITHER cron_expression nor run_once_at" in out


def test_check_ok_when_entry_uses_run_once_at_instead_of_cron(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    del doc["routines"]["D1"]["cron_expression"]
    doc["routines"]["D1"]["run_once_at"] = "2099-01-01T00:00:00Z"
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 0
    out = capsys.readouterr().out
    assert "ROUTINE BACKUP CHECK: OK" in out
    assert "WARNING" not in out  # a future run_once_at must never trip the new staleness warning


def test_check_warns_but_does_not_fail_on_a_stale_past_run_once_at(tmp_path, monkeypatch, capsys):
    """BUG FIX (routine-backup#0, 2026-08-31 code-quality pass) regression test: before this fix,
    check() never flagged a run_once_at that had already passed, even though restore()'s
    _one_shot_restore_error() (reused here) immediately refuses to restore one. Uses a non-cadence
    entry (like the real committed personal_* routines this was found against) so the assertion
    isolates (5b) from the unrelated cadence-only checks (1)/(2)/(3). This is a WARNING, not an error
    -- it must NOT flip the exit code, mirroring the real committed ops/routine_backup.json today
    (both personal_* entries carry an equally stale run_once_at and `check` must stay green)."""
    doc = _good_backup_doc()
    doc["routines"]["personal_stale_one_shot"] = {
        "trigger_id": "trig_STALE", "name": "Stale One-Shot", "enabled": False, "profile": "fleet",
        "run_once_at": "2020-01-01T00:00:00Z",
        "instruction": "whatever -- not a cadence routine, instruction isn't checked",
    }
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 0
    out = capsys.readouterr().out
    assert "ROUTINE BACKUP CHECK: OK" in out
    assert "WARNINGS" in out
    assert ("personal_stale_one_shot: run_once_at (2020-01-01T00:00:00Z) is in the past" in out)


# ---- check(): resolved (profile + overrides) fields must be real recovery data, not just present (B3) --
def test_check_catches_a_profile_wiped_by_an_empty_session_context(tmp_path, monkeypatch, capsys):
    """Reproduces the B3 bug directly through ingest(): a payload with session_context: {} (and no
    top-level mcp_connections) ingests into overrides of {"model": None, "allowed_tools": [],
    "environment_id": None, "sources": [], "mcp_connections": []} -- the OLD check() still printed OK,
    i.e. it blessed a snapshot whose actual recovery data is wiped."""
    _wire(tmp_path, monkeypatch)
    raw = _raw_trigger()
    raw["job_config"]["ccr"]["session_context"] = {}
    raw["job_config"]["ccr"]["environment_id"] = None
    raw["mcp_connections"] = []
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [raw]})))
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "ROUTINE BACKUP CHECK: FAIL" in out
    assert "environment_id" in out and "model" in out and "allowed_tools" in out


def test_check_fails_when_resolved_model_is_empty(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["overrides"] = {"model": ""}
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "D1: resolved model is missing/empty" in out


def test_check_fails_when_resolved_allowed_tools_is_empty(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["overrides"] = {"allowed_tools": []}
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "D1: resolved allowed_tools is missing/empty" in out


def test_check_fails_when_resolved_sources_is_empty(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["overrides"] = {"sources": []}
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "D1: resolved sources is missing/empty" in out


def test_check_fails_when_resolved_mcp_connections_is_empty(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["overrides"] = {"mcp_connections": []}
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "D1: resolved mcp_connections is missing/empty" in out


def test_check_fails_when_resolved_notifications_malformed(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["overrides"] = {
        "notifications": {"channel": {"email": "not-a-bool", "push": False, "slack": False}}}
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "D1: resolved notifications missing/malformed" in out


def test_check_fails_when_entry_name_is_empty(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["name"] = ""
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "D1: name is missing/empty" in out


def test_check_fails_when_a_fleet_cron_is_unconfirmed(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["cron_expression"] = rb.CRON_UNCONFIRMED
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "D1" in out and rb.CRON_UNCONFIRMED in out and "incomplete" in out


def test_check_rejects_malformed_one_shot_timestamp(tmp_path, monkeypatch, capsys):
    _wire(tmp_path, monkeypatch, backup_doc=_one_shot_backup_doc("not-a-timestamp"))
    assert rb.check() == 1
    assert "timezone-qualified RFC3339" in capsys.readouterr().out


# ---- check() (8): model-of-record lockstep (2026-09-28) ------------------------------------------------
# The fixture cadence.yaml's routine_model comes from _wire(routine_model=...); the backup file's
# profiles come from the doc; DEFAULT_PROFILES is monkeypatched. All paths are tmp_path fixtures.
_MOR_LIVE = "claude-opus-5-5"
_MOR_STALE = "claude-opus-5"


def _mor_doc(model=_MOR_LIVE):
    doc = _good_backup_doc()
    doc["profiles"]["fleet"]["model"] = model
    return doc


def _mor_defaults(monkeypatch, model):
    profiles = copy.deepcopy(rb.DEFAULT_PROFILES)
    profiles["fleet"]["model"] = model
    monkeypatch.setattr(rb, "DEFAULT_PROFILES", profiles)


def test_check_model_of_record_ok_when_all_three_agree(tmp_path, monkeypatch, capsys):
    _mor_defaults(monkeypatch, _MOR_LIVE)
    doc = _mor_doc(_MOR_LIVE)
    doc["routines"]["D1"]["overrides"] = {"model": _MOR_LIVE}  # a redundant-but-equal override is fine
    _wire(tmp_path, monkeypatch, backup_doc=doc, routine_model=_MOR_LIVE)
    assert rb.check() == 0
    assert "ROUTINE BACKUP CHECK: OK" in capsys.readouterr().out


def test_check_fails_when_backup_fleet_profile_model_differs_from_routine_model(tmp_path, monkeypatch, capsys):
    """The 2026-09-28 defect: cadence.yaml still says the old model while the ingested backup already
    carries the live one -- CI used to stay green."""
    _mor_defaults(monkeypatch, _MOR_STALE)  # isolate: only the backup-file profile disagrees
    _wire(tmp_path, monkeypatch, backup_doc=_mor_doc(_MOR_LIVE), routine_model=_MOR_STALE)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "ROUTINE BACKUP CHECK: FAIL" in out
    assert f"profiles.fleet.model='{_MOR_LIVE}' != ops/cadence.yaml routine_model='{_MOR_STALE}'" in out
    assert "DEFAULT_PROFILES" not in out.split("WHICH SIDE TO FIX")[0]  # only the backup side flagged
    # the message names which side to fix and forbids hand-editing the snapshot
    assert "WHICH SIDE TO FIX" in out and "RemoteTrigger" in out and "Never hand-edit" in out


def test_check_fails_when_default_profiles_fleet_model_differs_from_routine_model(tmp_path, monkeypatch, capsys):
    _mor_defaults(monkeypatch, _MOR_STALE)  # DEFAULT_PROFILES lags; the backup file and routine_model agree
    _wire(tmp_path, monkeypatch, backup_doc=_mor_doc(_MOR_LIVE), routine_model=_MOR_LIVE)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert "ROUTINE BACKUP CHECK: FAIL" in out
    assert (f"DEFAULT_PROFILES['fleet']['model']='{_MOR_STALE}' != ops/cadence.yaml "
            f"routine_model='{_MOR_LIVE}'") in out
    assert "profiles.fleet.model=" not in out  # the backup-file profile is consistent, so not flagged


def test_check_fails_when_a_fleet_override_model_differs_from_routine_model(tmp_path, monkeypatch, capsys):
    _mor_defaults(monkeypatch, _MOR_LIVE)
    doc = _mor_doc(_MOR_LIVE)
    doc["routines"]["D1"]["overrides"] = {"model": _MOR_STALE}
    _wire(tmp_path, monkeypatch, backup_doc=doc, routine_model=_MOR_LIVE)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert ("D1: model of record: " in out and f"overrides.model='{_MOR_STALE}' != "
            f"ops/cadence.yaml routine_model='{_MOR_LIVE}'" in out)
    assert "OPS2: model of record" not in out  # only the pinned routine is named


_SONNET = "claude-sonnet-5-5"  # model-id-exempt (test fixture)
_EXC_YAML = f"routine_model_overrides:\n  D1: {_SONNET}\n"


def test_check_allows_a_listed_per_routine_model_exception(tmp_path, monkeypatch, capsys):
    """2026-12-12: a routine listed in cadence.yaml routine_model_overrides may (must) carry that model."""
    _mor_defaults(monkeypatch, _MOR_LIVE)
    doc = _mor_doc(_MOR_LIVE)
    doc["routines"]["D1"]["overrides"] = {"model": _SONNET}
    _wire(tmp_path, monkeypatch, backup_doc=doc, routine_model=_MOR_LIVE, model_overrides_yaml=_EXC_YAML)
    assert rb.check() == 0
    assert "ROUTINE BACKUP CHECK: OK" in capsys.readouterr().out


def test_check_fails_when_a_listed_exception_is_missing_from_the_backup(tmp_path, monkeypatch, capsys):
    _mor_defaults(monkeypatch, _MOR_LIVE)
    _wire(tmp_path, monkeypatch, backup_doc=_mor_doc(_MOR_LIVE), routine_model=_MOR_LIVE,
          model_overrides_yaml=_EXC_YAML)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert (f"D1: model of record: " in out and f"model='{_MOR_LIVE}' != ops/cadence.yaml "
            f"routine_model_overrides[D1]='{_SONNET}'" in out)
    assert "OPS2: model of record" not in out


def test_check_fails_when_an_unlisted_routine_is_pinned_to_the_exception_model(tmp_path, monkeypatch, capsys):
    _mor_defaults(monkeypatch, _MOR_LIVE)
    doc = _mor_doc(_MOR_LIVE)
    doc["routines"]["D1"]["overrides"] = {"model": _SONNET}
    doc["routines"]["OPS2"]["overrides"] = {"model": _SONNET}
    _wire(tmp_path, monkeypatch, backup_doc=doc, routine_model=_MOR_LIVE, model_overrides_yaml=_EXC_YAML)
    assert rb.check() == 1
    out = capsys.readouterr().out
    assert f"OPS2: model of record: " in out and "routine_model_overrides only with a recorded" in out
    assert "D1: model of record" not in out


def test_check_fails_when_an_exception_names_an_unknown_routine(tmp_path, monkeypatch, capsys):
    _mor_defaults(monkeypatch, _MOR_LIVE)
    _wire(tmp_path, monkeypatch, backup_doc=_mor_doc(_MOR_LIVE), routine_model=_MOR_LIVE,
          model_overrides_yaml=f"routine_model_overrides:\n  ZZ9: {_SONNET}\n")
    assert rb.check() == 1
    assert "ZZ9: model of record: ops/cadence.yaml routine_model_overrides names a routine" in capsys.readouterr().out


def test_check_model_of_record_ignores_the_personal_profile_model(tmp_path, monkeypatch, capsys):
    """'personal' targets a different repo and is deliberately not tied to routine_model -- neither its
    profile model, its DEFAULT_PROFILES model, nor a personal routine's overrides.model may fail check()."""
    profiles = copy.deepcopy(rb.DEFAULT_PROFILES)
    profiles["fleet"]["model"] = _MOR_LIVE
    profiles["personal"]["model"] = "claude-sonnet-4-5"
    monkeypatch.setattr(rb, "DEFAULT_PROFILES", profiles)
    doc = _mor_doc(_MOR_LIVE)
    doc["profiles"]["personal"]["model"] = "claude-haiku-4-5"
    doc["routines"]["personal_x"] = {
        "name": "Personal X", "cron_expression": "0 9 * * 1", "enabled": False, "profile": "personal",
        "instruction": "Do a personal thing.", "overrides": {"model": "claude-sonnet-4-5"},
    }
    _wire(tmp_path, monkeypatch, backup_doc=doc, routine_model=_MOR_LIVE)
    assert rb.check() == 0
    assert "ROUTINE BACKUP CHECK: OK" in capsys.readouterr().out


def test_check_fails_when_cadence_routine_model_is_missing(tmp_path, monkeypatch, capsys):
    """No routine_model means the comparison could pass vacuously -- that must be reported, not skipped."""
    _wire(tmp_path, monkeypatch, backup_doc=_good_backup_doc(), routine_model=None)
    assert rb.check() == 1
    assert "no usable top-level 'routine_model'" in capsys.readouterr().out


def test_check_model_of_record_does_not_touch_real_repo_files(tmp_path, monkeypatch):
    """Guard against the known repo trap (tests clobbering real files): check() must run against the
    tmp_path fixtures only."""
    _, _, _, backup = _wire(tmp_path, monkeypatch, backup_doc=_good_backup_doc())
    assert rb.BACKUP_PATH == str(backup) and rb.CADENCE_PATH.startswith(str(tmp_path))


# ---- CLI wiring (main()) -----------------------------------------------------------------------------
def test_main_check_subcommand_returns_checks_exit_code(tmp_path, monkeypatch):
    _wire(tmp_path, monkeypatch, backup_doc=_good_backup_doc())
    monkeypatch.setattr("sys.argv", ["routine_backup.py", "check"])
    assert rb.main() == 0


def test_main_ingest_subcommand(tmp_path, monkeypatch, capsys):
    _wire(tmp_path, monkeypatch)
    infile = _write(tmp_path, "in.json", {"data": [_raw_trigger()]})
    monkeypatch.setattr("sys.argv", ["routine_backup.py", "ingest", str(infile)])
    assert rb.main() == 0
    assert "1 added" in capsys.readouterr().out


def test_main_restore_subcommand_prints_bodies(tmp_path, monkeypatch, capsys):
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))
    monkeypatch.setattr("sys.argv", ["routine_backup.py", "restore", "D1"])
    assert rb.main() == 0
    out = capsys.readouterr().out
    assert "=== D1 ===" in out
    assert '"cron_expression": "0 16 * * *"' in out


# ---- main() propagates cmd_restore's real exit code (mutation gap 7) ----------------------------------
def test_main_restore_subcommand_returns_nonzero_on_unknown_routine_id(tmp_path, monkeypatch):
    """cmd_restore() must actually surface a failure through main()'s exit code -- a mutant that made
    cmd_restore always `return 0` regardless of errors would make this pass silently."""
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))
    monkeypatch.setattr("sys.argv", ["routine_backup.py", "restore", "NOT_A_ROUTINE"])
    assert rb.main() == 1


# ---- main() ingest subcommand surfaces a conflict loudly and non-zero (B5) ----------------------------
def test_main_ingest_returns_nonzero_and_prints_conflict(tmp_path, monkeypatch, capsys):
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "first.json", {"data": [_raw_trigger()]})))
    conflicting = _raw_trigger(
        tid="trig_D1AAAA",
        content="Read Claude_Task_Plan.md. Perform OPS2. Catch-up Executor — regular routine."
                + ADDENDUM)
    infile2 = _write(tmp_path, "second.json", {"data": [conflicting]})
    monkeypatch.setattr("sys.argv", ["routine_backup.py", "ingest", str(infile2)])
    assert rb.main() == 1
    out = capsys.readouterr().out
    assert "CONFLICT" in out
    assert "trig_D1AAAA" in out and "'D1'" in out and "'OPS2'" in out


# ---- SEARCH GUARD (2026-11-14, Tavily -> Parallel Search) --------------------------------------------
def test_guard_addendum_names_the_routine_and_keeps_the_unfilled_email_placeholder():
    g = rb.guard_addendum("A1 — deep research")
    assert g.startswith("\n\nSEARCH GUARD. This routine's name is A1 — deep research.")
    assert f"Gmail send_message to {rb.NOTIFY_EMAIL} with subject" in g
    assert "{{" not in g  # no unfilled placeholder
    assert "[Routine paused] Parallel Search unavailable" in g
    assert "PARALLEL_UNAVAILABLE" in g
    assert "A single URL that fails or is blocked inside a web_fetch result is NOT unavailability." in g
    assert "tavily" not in g.lower()


def test_check_fails_when_a_fleet_routine_lacks_the_search_guard(tmp_path, monkeypatch, capsys):
    doc = _good_backup_doc()
    doc["routines"]["D1"]["instruction"] = ("Read Claude_Task_Plan.md. Perform D1. Test Routine — "
                                            "deep research." + ADDENDUM + SCOPE_ADDENDUM)
    _wire(tmp_path, monkeypatch, backup_doc=doc)
    assert rb.check() == 1
    assert "GUARD_ADDENDUM" in capsys.readouterr().out


def test_fleet_profile_hard_denies_builtin_web_tools_and_create_body_carries_it():
    """Built-in WebSearch/WebFetch are denied via session_context.disallowed_tools (leaving them off
    allowed_tools does NOT block them -- measured 2026-11-14), so a restored routine must carry it."""
    for name in ("fleet", "personal"):
        prof = rb.DEFAULT_PROFILES[name]
        assert sorted(prof["disallowed_tools"]) == ["WebFetch", "WebSearch"]
        assert "WebSearch" not in prof["allowed_tools"] and "WebFetch" not in prof["allowed_tools"]
    body = rb._assemble_create_body(
        name="x", cron_expression="0 0 * * *", enabled=True, instruction="i", environment_id="e",
        model="m", allowed_tools=["Bash"], autofix_on_pr_create=True, sources=[], mcp_connections=[],
        disallowed_tools=["WebFetch", "WebSearch"])
    assert body["job_config"]["ccr"]["session_context"]["disallowed_tools"] == ["WebFetch", "WebSearch"]


def test_restore_emits_one_body_for_an_id_named_twice(tmp_path, monkeypatch):
    """Two bodies for one routine would recreate it as two live scheduled triggers."""
    _wire(tmp_path, monkeypatch)
    rb.ingest(str(_write(tmp_path, "in.json", {"data": [_raw_trigger()]})))
    bodies, errors, _ = rb.restore(["D1", "D1"])
    assert errors == []
    assert [rid for rid, _ in bodies] == ["D1"]
