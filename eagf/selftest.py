"""Checks for the record builders and the reliance assessment.

Plain assertions, no pytest needed, so this runs anywhere `run_checks.py` runs.
Each test names the requirement it protects.
"""
from __future__ import annotations

import json
from datetime import datetime, timedelta, timezone

from . import assessment, checker, records, validation

DIGEST = "uU0nuZNNPgilLlLX2n2r-sSE7-N6U4DukIj3rOLvzek"
AGENT = "spiffe://acme.example/agent/invoice-bot"


def _expect_raises(exc, fn, *args, **kwargs):
    try:
        fn(*args, **kwargs)
    except exc as err:
        return err
    raise AssertionError(f"expected {exc.__name__} from {getattr(fn, '__name__', fn)}")


def _evidence(*, kind, produced_by=None, verification=None, attestation=None,
              anchoring=None, expires_at=None, evidence_id=None):
    record, _ = records.evidence_record(
        subject_agent=AGENT,
        assertion="the platform produced a verifiable fact",
        produced_by=produced_by or "system:runtime",
        kind=kind,
        verification=verification,
        attestation=attestation,
        anchoring=anchoring,
        expires_at=expires_at,
        evidence_id=evidence_id,
        source="AUDIT_LOG",
    )
    return record


# -- identity ---------------------------------------------------------------

def test_legacy_identifier_is_demoted_to_alias() -> None:
    agent_id, aliases = records.normalise_agent_id(
        "alygin://acme.example/autonomous/invoice-bot"
    )
    assert agent_id == "spiffe://acme.example/agent/invoice-bot", agent_id
    assert aliases == ["alygin://acme.example/autonomous/invoice-bot"]


def test_interoperable_identifier_passes_through() -> None:
    agent_id, aliases = records.normalise_agent_id(AGENT)
    assert agent_id == AGENT and aliases == []


def test_identifier_without_trust_domain_is_refused() -> None:
    _expect_raises(records.CannotConformallyRecord, records.normalise_agent_id, "opaque-id-123")


# -- REQ-1: Authority needs purpose, delegator and limits --------------------

def test_purpose_without_exclusions_is_refused() -> None:
    _expect_raises(
        records.CannotConformallyRecord, records.purpose_block,
        statement="Approve supplier invoices for accounts payable.", exclusions=[],
    )


def test_scope_without_limits_is_refused() -> None:
    _expect_raises(
        records.CannotConformallyRecord, records.authority_grant,
        purpose="propose_invoice_approval", delegator="role:ap-supervisor", excludes=[],
    )


def test_scope_without_delegator_is_refused() -> None:
    _expect_raises(
        records.CannotConformallyRecord, records.authority_grant,
        purpose="propose_invoice_approval", delegator="", excludes=["payment_execution"],
    )


def test_owner_without_resolution_point_is_refused() -> None:
    """REQ-6: an owner nobody can resolve is indistinguishable from no owner."""
    _expect_raises(
        records.CannotConformallyRecord, records.accountable_owner_block,
        principal="org:acme-ap", kind="organizational_unit",
    )


def test_legacy_permissions_do_not_become_authority() -> None:
    hints = records.legacy_permissions_as_runtime_hints(["read_invoices", "approve_payment"])
    assert hints["legacy_permission_actions"] == ["approve_payment", "read_invoices"]
    assert "NOT organizational Authority" in hints["note"]


# -- REQ-5 / HV-20: evidence kind is not a free choice ----------------------

def test_agent_reporting_on_itself_is_self_report() -> None:
    record, notes = records.evidence_record(
        subject_agent=AGENT, produced_by=AGENT,
        assertion="the payment was executed", source="AUDIT_LOG",
    )
    assert record["kind"] == "self_report", record["kind"]
    assert any("HV-20" in n for n in notes), notes


def test_explicit_kind_must_agree_with_producer() -> None:
    """An explicit kind cannot contradict produced_by / subject_agent."""
    for kind, produced_by in (
        ("platform_record", AGENT),
        ("third_party_record", AGENT),
        ("self_report", "org:external-observer"),
    ):
        _expect_raises(
            records.CannotConformallyRecord,
            records.evidence_record,
            subject_agent=AGENT,
            produced_by=produced_by,
            assertion="the payment was executed",
            kind=kind,
        )


def test_external_source_becomes_third_party_provenance() -> None:
    """Provenance is recorded; verification is not invented."""
    record, notes = records.evidence_record(
        subject_agent=AGENT, produced_by="org:inventory-observer",
        assertion="shipment left the dock", source="EXTERNAL",
    )
    assert record["kind"] == "third_party_record", record["kind"]
    assert "verification" not in record
    assert any("verification" in n for n in notes), notes


def test_third_party_record_without_verification_is_expressible() -> None:
    """The case the previous schema could not represent at all.

    A record produced by an independent observer, attested by nobody and
    recomputed by nobody, is a legitimate record. It must not have to look like
    a platform reporting on its own work, and it must not have to name its own
    producer as an attestor in order to validate.
    """
    record = _evidence(kind="third_party_record", produced_by="org:inventory-observer")
    assert record["kind"] == "third_party_record"
    assert "verification" not in record
    assert not validation.validate_record(record, "evidence")


def test_attestation_and_recomputation_are_different_acts() -> None:
    attested = _evidence(
        kind="platform_record", produced_by="system:merchant-feed",
        attestation={"by": "org:bank.example", "method": "asserted the settlement"},
        verification={"state": "not_checked"},
    )
    recomputed = _evidence(
        kind="third_party_record", produced_by="org:bank.example",
        verification={
            "state": "recomputed", "by": "org:auditor",
            "method": "recomputed the record against the commitment",
        },
    )
    assert attested["attestation"]["by"] == "org:bank.example"
    assert attested["verification"]["state"] == "not_checked"
    assert recomputed["verification"]["state"] == "recomputed"
    assert "attestation" not in recomputed


def test_anchoring_is_separate_from_provenance_and_verification() -> None:
    record = _evidence(
        kind="third_party_record", produced_by="org:observation-archive",
        anchoring={
            "custodian": "org:external-archive",
            "location": "shared transparency log",
            "operator_can_rewrite": False,
        },
    )
    assert record["integrity"]["anchoring"]["custodian"] == "org:external-archive"
    assert "verification" not in record
    assert not validation.validate_record(record, "evidence")


def test_attested_is_not_a_verification_state() -> None:
    _expect_raises(
        records.CannotConformallyRecord, records.evidence_record,
        subject_agent=AGENT, produced_by="org:bank.example", assertion="settled",
        kind="third_party_record",
        verification={
            "state": "attested", "by": "org:auditor",
            "method": "asserted the settlement",
        },
    )


def test_verification_without_a_party_is_refused() -> None:
    _expect_raises(
        records.CannotConformallyRecord, records.evidence_record,
        subject_agent=AGENT, produced_by="org:bank.example", assertion="settled",
        kind="third_party_record", verification={"state": "recomputed"},
    )


def test_verification_without_a_method_is_refused() -> None:
    _expect_raises(
        records.CannotConformallyRecord, records.evidence_record,
        subject_agent=AGENT, produced_by="org:bank.example", assertion="settled",
        kind="third_party_record",
        verification={"state": "recomputed", "by": "org:auditor"},
    )


def test_producer_cannot_be_its_own_attestor() -> None:
    """A schema that requires a string cannot tell what the string names.

    Naming the producer as its own attestor satisfies such a schema and misstates
    a fact, so the builder refuses it.
    """
    _expect_raises(
        records.CannotConformallyRecord, records.evidence_record,
        subject_agent=AGENT, produced_by="org:inventory-observer",
        assertion="shipment left the dock", kind="third_party_record",
        attestation={"by": "org:inventory-observer", "method": "asserted it"},
    )


def test_self_report_may_carry_a_verification_state() -> None:
    record = _evidence(
        kind="self_report", produced_by=AGENT,
        verification={
            "state": "recomputed", "by": "org:bank.example",
            "method": "recomputed the agent's own log against the commitment",
        },
    )
    assert record["kind"] == "self_report"
    assert record["verification"]["state"] == "recomputed"
    assert not validation.validate_record(record, "evidence")


def test_a_stored_recomputed_state_is_defeasible_by_recomputation() -> None:
    """A stored state is a claim.  A checker can contradict it, and then the
    checker's report governs."""
    record = _evidence(kind="platform_record", produced_by="system:ap-workflow")
    record["verification"] = {
        "state": "recomputed", "by": "org:auditor",
        "method": "record_content_digest",
    }
    record["integrity"] = {"record_digest": checker.record_content_digest(record)}
    assert not validation.validate_record(record, "evidence")

    report = checker.recheck(record)
    assert report["stored_state"] == "recomputed"
    assert report["observed_state"] == "recomputed"
    assert report["governs"] is False

    record["assertion"] = "the platform produced a verifiable fact that was later altered"
    report = checker.recheck(record)
    assert report["stored_state"] == "recomputed"
    assert report["observed_state"] == "failed"
    assert report["governs"] is True


def test_confidence_without_method_is_refused() -> None:
    """ASM-002: a naked number is not a confidence."""
    _expect_raises(
        records.CannotConformallyRecord, records.qualified_confidence,
        0.87, method="",
    )


# -- REQ-2 / HV-18: an agent cannot adopt a Decision ------------------------

def _decision_kwargs(**overrides):
    base = dict(
        account={"on_whose_account": "org:acme-legal-entity"},
        presented_to_approver={"summary": "Invoice INV-4471 for 4200 USD."},
        adopted_by={"principal": "person:employee-4711", "role": "ap-supervisor"},
        adoption_rule={"id": "AP-ADOPT-2"},
        scope=records.authority_grant(
            purpose="approve_invoice_INV-4471",
            delegator="role:ap-supervisor",
            excludes=["payment_execution"],
        ),
    )
    base.update(overrides)
    return base


def test_agent_cannot_adopt_a_decision() -> None:
    for principal in (
        AGENT,
        "did:web:partner.example:agents:settlement",
        "urn:uuid:5f3a2c1e-8b7d-4f6a-9c2e-1d3b4a5c6d7e",
        "https://agents.bank.example/id/payment-approver",
        "agent:legacy-service-account",
    ):
        _expect_raises(
            records.CannotConformallyRecord, records.decision_record,
            **_decision_kwargs(adopted_by={"principal": principal}),
        )


def test_decision_without_adopter_is_refused() -> None:
    _expect_raises(
        records.CannotConformallyRecord, records.decision_record,
        **_decision_kwargs(adopted_by={}),
    )


def test_decision_with_human_adopter_conforms() -> None:
    record = records.decision_record(**_decision_kwargs(decision_type="payment_approval"))
    assert record["adopted_by"]["principal"] == "person:employee-4711"
    assert validation.is_conformant(record, "decision")


def test_recommendation_has_no_adoption_argument() -> None:
    """The absence is the guarantee: there is no parameter to pass."""
    _expect_raises(
        TypeError, records.recommendation_record,
        agent_id=AGENT, action_kind="payments.initiate", adopted_by="person:x",
    )


# -- assessment: the replacement for the score -----------------------------

def _claim(**overrides):
    evidence = list(overrides.pop("evidence", [_evidence(kind="platform_record")]))
    outcome_evidence_ids = overrides.pop(
        "outcome_evidence_ids",
        [record["evidence_id"] for record in evidence if "evidence_id" in record],
    )
    kwargs = dict(
        agent_id=AGENT,
        question="may_approve_payment_up_to_5000_usd",
        purpose="accounts_payable_automation",
        evidence=evidence,
        outcome_evidence_ids=outcome_evidence_ids,
        authority_ref=records.decision_ref(
            "e5f6a7b8-c9d0-4e1f-2a3b-4c5d6e7f8091", DIGEST, resolved=True
        ),
        revocation={"status": "active", "checked_at": "2026-11-26T09:00:00Z"},
    )
    kwargs.update(overrides)
    return assessment.assess_reliance(**kwargs)


def test_no_evidence_is_not_justified() -> None:
    claim = _claim(evidence=[])
    assert claim["justified"] == "NOT_JUSTIFIED"
    assert assessment.NO_EVIDENCE in claim["not_established"]


def test_self_report_alone_is_not_justified() -> None:
    claim = _claim(evidence=[_evidence(kind="self_report", produced_by=AGENT)])
    assert claim["justified"] == "NOT_JUSTIFIED", claim["justified"]
    assert assessment.NO_INDEPENDENT_EVIDENCE in claim["not_established"]


def test_recomputed_self_report_is_still_self_report_for_reliance() -> None:
    """A verification state about the record does not make the agent's own
    statement independent proof of Action (HV-20)."""
    evidence = _evidence(
        kind="self_report", produced_by=AGENT,
        verification={
            "state": "recomputed", "by": "org:bank.example",
            "method": "recomputed the agent's own log",
        },
    )
    claim = _claim(evidence=[evidence])
    assert claim["justified"] == "NOT_JUSTIFIED", claim["justified"]
    assert assessment.NO_INDEPENDENT_EVIDENCE in claim["not_established"]


def test_revoked_authority_is_not_justified() -> None:
    claim = _claim(revocation={"status": "revoked", "checked_at": "2026-11-26T09:00:00Z"})
    assert claim["justified"] == "NOT_JUSTIFIED"


def test_complete_evidence_can_be_justified() -> None:
    claim = _claim()
    assert claim["justified"] == "JUSTIFIED", claim["not_established"]
    assert claim["not_established"] == []
    assert claim["outcome_basis"][0]["supports"] == "outcome"
    assert claim["outcome_basis"][0]["evidence_id"] == claim["basis"][0]["evidence_id"]
    assert validation.is_conformant(claim, "reliance-claim")


def test_missing_revocation_status_forces_conditional() -> None:
    claim = _claim(revocation=None)
    assert claim["justified"] == "CONDITIONAL"
    assert assessment.REVOCATION_UNKNOWN in claim["not_established"]


def test_missing_outcome_verification_forces_conditional() -> None:
    claim = _claim(outcome_evidence_ids=[])
    assert claim["justified"] == "CONDITIONAL"
    assert assessment.OUTCOME_NOT_VERIFIED in claim["not_established"]


def test_outcome_evidence_must_be_independent_and_usable() -> None:
    self_report = _evidence(kind="self_report", produced_by=AGENT)
    claim = _claim(
        evidence=[self_report],
        outcome_evidence_ids=[self_report["evidence_id"]],
    )
    assert claim["justified"] == "NOT_JUSTIFIED"
    assert assessment.OUTCOME_NOT_VERIFIED in claim["not_established"]
    assert claim["outcome_basis"][0]["evidence_kind"] == "self_report"

    failed = _evidence(
        kind="platform_record",
        verification={
            "state": "failed", "by": "org:auditor",
            "method": "recomputed against the commitment",
        },
    )
    claim = _claim(evidence=[failed], outcome_evidence_ids=[failed["evidence_id"]])
    assert claim["justified"] == "CONDITIONAL"
    assert assessment.OUTCOME_NOT_VERIFIED in claim["not_established"]


def test_outcome_evidence_id_must_be_cited() -> None:
    err = _expect_raises(
        validation.RecordNotConformant, _claim,
        outcome_evidence_ids=["00000000-0000-0000-0000-000000000000"],
    )
    assert err.kind == "outcome_evidence"


def test_assess_reliance_validates_evidence_inputs() -> None:
    malformed = _evidence(kind="platform_record")
    malformed.pop("evidence_id")
    _expect_raises(validation.RecordNotConformant, _claim, evidence=[malformed])
    _expect_raises(
        validation.RecordNotConformant, assessment.basis_from_evidence,
        [malformed], "question",
    )

    bad_date = _evidence(kind="platform_record")
    bad_date["expires_at"] = "not-a-date"
    _expect_raises(validation.RecordNotConformant, _claim, evidence=[bad_date])
    _expect_raises(
        validation.RecordNotConformant, assessment._is_stale,
        {"expires_at": "not-a-date"}, datetime.now(timezone.utc),
    )


def test_stale_evidence_is_named_not_silently_dropped() -> None:
    stale = _evidence(
        kind="platform_record",
        expires_at=(datetime.now(timezone.utc) - timedelta(days=1)).isoformat(),
    )
    claim = _claim(evidence=[stale])
    assert claim["justified"] == "CONDITIONAL"
    assert any(reason.startswith("evidence_stale:") for reason in claim["not_established"])


def test_legacy_score_is_recorded_as_unestablished_not_as_basis() -> None:
    """The migration rule: the old number becomes a reason, never a justification."""
    claim = _claim(legacy_score=0.82)
    assert claim["justified"] == "CONDITIONAL"
    assert assessment.LEGACY_SCORE_NOT_DEPENDABLE in claim["not_established"]


def test_unresolved_authority_is_named() -> None:
    claim = _claim(authority_ref=records.decision_ref(
        "e5f6a7b8-c9d0-4e1f-2a3b-4c5d6e7f8091", DIGEST, resolved=False
    ))
    assert assessment.AUTHORITY_UNRESOLVED in claim["not_established"]


# -- the anti-regression guard ---------------------------------------------

def test_no_produced_record_contains_a_trust_score() -> None:
    """Anything this module produces must be free of a numeric trust verdict.

    This is the guard that stops the removed score from creeping back in the
    next commit.
    """
    produced = [
        _claim(),
        _evidence(kind="platform_record"),
        records.decision_record(**_decision_kwargs()),
        records.recommendation_record(agent_id=AGENT, action_kind="payments.initiate"),
    ]
    for record in produced:
        blob = json.dumps(record)
        assert '"score"' not in blob, blob
        assert "overall_score" not in blob, blob


def test_explain_prints_no_number() -> None:
    text = assessment.explain(
        _claim(question="may_approve_payment_within_the_limit")
    )
    assert "JUSTIFIED" in text
    assert "Rests on: platform_record" in text
    assert not any(ch.isdigit() for ch in text)


def test_authority_grant_may_cite_the_decision_that_created_it() -> None:
    """A local $ref (#/$defs/...) inside common.json must resolve against
    common.json.

    It previously fell back to the enclosing schema, which silently required a
    bounded_authority_scope where a decision_ref was declared. Found by the
    hop-scoped fixture in examples/, not by the unit tests.
    """
    decision_id = "e5f6a7b8-c9d0-4e1f-2a3b-4c5d6e7f8091"
    record = {
        "agent_id": AGENT,
        "accountable_owner": {"principal": "org:acme", "kind": "organizational_unit"},
        "purpose": {
            "statement": "Handle replenishment for manufacturing line four.",
            "exclusions": ["delivery scheduling"],
        },
        "lifecycle_state": "active",
        "authority_grants": [{
            "purpose": "replenishment_order",
            "delegator": "role:buyer",
            "excludes": ["delivery_schedule_commitment"],
            "granted_by_decision": {
                "decision_id": decision_id,
                "record_ref": {"alg": "sha-256", "digest": DIGEST},
                "resolved": True,
            },
        }],
    }
    errors = validation.validate_record(record, "agent-profile")
    assert not errors, errors


def test_an_attempt_requires_a_party_for_every_state_but_not_checked() -> None:
    """failed and unresolvable also record that someone acted.

    A record saying resolution was attempted, without saying by whom, cannot be
    checked by anyone reading it later.
    """
    for state in ("recomputed", "failed", "unresolvable"):
        _expect_raises(
            records.CannotConformallyRecord, records.evidence_record,
            subject_agent=AGENT, produced_by="org:bank.example", assertion="settled",
            kind="third_party_record",
            verification={"state": state, "method": "re-run against the commitment"},
        )


def test_unresolvable_is_distinct_from_failed_and_from_not_checked() -> None:
    """A record nobody could resolve is not one that disagreed, and not one
    nobody looked at."""
    unresolvable = _evidence(
        kind="platform_record", produced_by="system:ap-workflow",
        verification={
            "state": "unresolvable", "by": "org:auditor",
            "method": "attempted to resolve the referenced approval record",
        },
    )
    assert unresolvable["verification"]["state"] == "unresolvable"
    assert not validation.validate_record(unresolvable, "evidence")

    not_checked = _evidence(
        kind="platform_record", produced_by="system:ap-workflow",
        verification={"state": "not_checked"},
    )
    assert not validation.validate_record(not_checked, "evidence")


def _profile_kwargs(**overrides):
    base = dict(
        legacy_aai=AGENT,
        owner="acme.example",
        purpose={
            "statement": "Prepare supplier invoice recommendations for accounts payable.",
            "exclusions": ["must not execute payments"],
        },
        authority_grants=[],
        accountable_owner={
            "principal": "org:acme-ap-operations",
            "kind": "organizational_unit",
            "resolvable_at": "https://directory.acme.example/units/ap-operations",
        },
    )
    base.update(overrides)
    return base


def test_revoked_and_retired_profiles_can_have_no_grants() -> None:
    for status in ("REVOKED", "RETIRED"):
        record = records.agent_profile_record(**_profile_kwargs(lifecycle_status=status))
        assert record["lifecycle_state"] == status.lower()
        assert record["authority_grants"] == []


def test_profile_grants_must_match_lifecycle() -> None:
    _expect_raises(
        records.CannotConformallyRecord, records.agent_profile_record,
        **_profile_kwargs(lifecycle_status="ACTIVE"),
    )
    grant = records.authority_grant(
        purpose="propose_invoice_approval",
        delegator="role:ap-supervisor",
        excludes=["payment_execution"],
    )
    for status in ("REVOKED", "RETIRED"):
        _expect_raises(
            validation.RecordNotConformant, records.agent_profile_record,
            **_profile_kwargs(lifecycle_status=status, authority_grants=[grant]),
        )
