"""`assess_reliance`: what replaces the numeric trust score.

The draft this platform is the reference implementation for says, in its own
non-goals, that it does not define a maturity score or universal trust score.
So the platform must not emit one. What it emits instead answers three
questions that a risk officer can act on:

    1. What exact question is being asked?           -> `question`
    2. What does the answer rest on, and how good?   -> `basis[]`
    3. What could NOT be established?                -> `not_established[]`

`not_established` is the important field. A record that can say "I do not know
whether this authority was revoked at the time of use" is worth more than a
number that says 73.
"""
from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import Any, Iterable, Sequence

from .validation import RecordNotConformant, assert_conformant, validate_record

#: Named reasons, so tests and reports can refer to them instead of strings.
NO_EVIDENCE = "no_evidence_at_all"
NO_INDEPENDENT_EVIDENCE = "no_independent_evidence"
OUTCOME_NOT_VERIFIED = "independent_outcome_verification"
REVOCATION_UNKNOWN = "revocation_status_at_time_of_use"
AUTHORITY_NOT_REFERENCED = "authorizing_decision_not_referenced"
AUTHORITY_UNRESOLVED = "authorizing_decision_unresolved"
LEGACY_SCORE_NOT_DEPENDABLE = "legacy_aggregate_score_not_dependable"

REVOKED_STATES = ("revoked", "expired", "superseded")


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _parse(ts: str | None) -> datetime | None:
    if not ts:
        return None
    try:
        return datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    except ValueError:
        return None


def _is_stale(record: dict[str, Any], as_of: datetime) -> bool:
    raw = record.get("expires_at")
    if not raw:
        return False
    expires = _parse(raw)
    if expires is None:
        raise RecordNotConformant(
            "evidence", [f"expires_at: invalid date-time {raw!r}"]
        )
    return expires < as_of


def _validate_evidence(evidence: Sequence[dict[str, Any]]) -> None:
    errors: list[str] = []
    for index, record in enumerate(evidence):
        for error in validate_record(record, "evidence"):
            errors.append(f"evidence[{index}] {error}")
    if errors:
        raise RecordNotConformant("evidence", errors)


def _basis_from_validated(evidence: Sequence[dict[str, Any]],
                          supports: str) -> list[dict[str, Any]]:
    basis = []
    for record in evidence:
        item: dict[str, Any] = {
            "evidence_id": record["evidence_id"],
            "evidence_kind": record["kind"],
            "supports": supports,
            "role": "supports",
        }
        state = (record.get("verification") or {}).get("state")
        if state:
            item["verification_state"] = state
        basis.append(item)
    return basis


def basis_from_evidence(evidence: Sequence[dict[str, Any]],
                        question: str) -> list[dict[str, Any]]:
    """Turn evidence records into claim basis items.

    Provenance is restated so a reader can assess the conclusion without
    dereferencing every record; verification state is restated for the same
    reason, because "a third party produced it" and "somebody checked it" are
    different facts and a conclusion should show both. On disagreement the
    record wins. Evidence is validated first, so malformed records produce a
    conformance error rather than a KeyError.
    """
    evidence = list(evidence)
    _validate_evidence(evidence)
    return _basis_from_validated(evidence, question)


def _supports_outcome(record: dict[str, Any], as_of: datetime) -> bool:
    """Whether a record can support the assessment's outcome claim.

    Verification state is not treated as truth of the assertion: a third party
    may record an outcome without anyone recomputing the record. It is used
    only to exclude records that are known to have failed or to be
    unresolvable. Independence, freshness and the caller's named basis are the
    rest of the test.
    """
    if record.get("kind") == "self_report":
        return False
    if _is_stale(record, as_of):
        return False
    state = (record.get("verification") or {}).get("state")
    return state not in ("failed", "unresolvable")


def assess_reliance(*, agent_id: str, question: str, purpose: str,
                    evidence: Sequence[dict[str, Any]],
                    outcome_evidence_ids: Sequence[str] = (),
                    authority_ref: dict[str, Any] | None = None,
                    revocation: dict[str, Any] | None = None,
                    jurisdiction: str | None = None,
                    valid_until: str | None = None,
                    evaluated_by: str = "system:alygin-conformance",
                    as_of: datetime | None = None,
                    legacy_score: float | int | None = None,
                    extra_not_established: Sequence[str] = (),
                    reliance_id: str | None = None) -> dict[str, Any]:
    """Produce a conformant Reliance Claim.

    Args:
        outcome_evidence_ids: evidence IDs the assessor identifies as
            supporting the Outcome. They must name cited, conformant records.
            The selected records are restated in `outcome_basis`. A claim is
            JUSTIFIED only when at least one selected record is independent,
            fresh, and is not marked failed or unresolvable. Verification state
            is not treated as truth of the assertion.
        as_of: evaluation instant, used for staleness. Defaults to now.
        legacy_score: when migrating from the old scorer, pass the number that
            used to be emitted. It is recorded as an *unestablished* reason, not
            as a justification, which is the whole point of the migration.
    """
    as_of = as_of or datetime.now(timezone.utc)
    evidence = list(evidence or [])
    _validate_evidence(evidence)

    by_id = {record["evidence_id"]: record for record in evidence}
    outcome_ids = list(dict.fromkeys(outcome_evidence_ids or ()))
    unknown = [evidence_id for evidence_id in outcome_ids if evidence_id not in by_id]
    if unknown:
        raise RecordNotConformant(
            "outcome_evidence",
            [f"unknown evidence_id: {evidence_id}" for evidence_id in unknown],
        )
    outcome_records = [by_id[evidence_id] for evidence_id in outcome_ids]

    kinds = {record["kind"] for record in evidence}
    independent = bool(kinds - {"self_report"})

    not_established: list[str] = []

    # 1. Is there anything at all?
    if not evidence:
        not_established.append(NO_EVIDENCE)
    elif not independent:
        # Only the agent's own word. HV-20: that is never proof.
        not_established.append(NO_INDEPENDENT_EVIDENCE)

    # 2. Does the named evidence support the outcome? (REQ-4 / HV-12)
    if not any(_supports_outcome(record, as_of) for record in outcome_records):
        not_established.append(OUTCOME_NOT_VERIFIED)

    # 3. Can status at time of use be established? (Security Considerations)
    status = (revocation or {}).get("status")
    if status is None or status == "unknown":
        not_established.append(REVOCATION_UNKNOWN)

    # 4. Is the authorizing Decision referenced and resolvable? (REQ-2)
    if authority_ref is None:
        not_established.append(AUTHORITY_NOT_REFERENCED)
    elif not authority_ref.get("resolved"):
        not_established.append(AUTHORITY_UNRESOLVED)

    # 5. Is any supporting evidence already stale?
    for record in evidence:
        if _is_stale(record, as_of):
            not_established.append(f"evidence_stale:{record['evidence_id']}")

    # 6. Migration honesty: an aggregate number is not a justification.
    if legacy_score is not None:
        not_established.append(LEGACY_SCORE_NOT_DEPENDABLE)

    # 7. Caller-supplied deficiencies (e.g. insufficient evidence coverage).
    for reason in extra_not_established:
        if reason and reason not in not_established:
            not_established.append(reason)

    # -- verdict ------------------------------------------------------------
    if status in REVOKED_STATES:
        justified = "NOT_JUSTIFIED"
    elif not evidence:
        justified = "NOT_JUSTIFIED"
    elif not independent:
        justified = "NOT_JUSTIFIED"
    elif not not_established:
        justified = "JUSTIFIED"
    else:
        justified = "CONDITIONAL"

    context: dict[str, Any] = {"purpose": purpose}
    if jurisdiction:
        context["jurisdiction"] = jurisdiction
    if valid_until:
        context["valid_until"] = valid_until

    record: dict[str, Any] = {
        "reliance_id": reliance_id or str(uuid.uuid4()),
        "agent_id": agent_id,
        "question": question,
        "context": context,
        "justified": justified,
        "basis": _basis_from_validated(evidence, question),
        "not_established": not_established,
        "evaluated_by": evaluated_by,
        "evaluated_at": as_of.isoformat().replace("+00:00", "Z"),
    }
    if outcome_records:
        record["outcome_basis"] = _basis_from_validated(outcome_records, "outcome")
    if authority_ref is not None:
        record["authority_ref"] = authority_ref

    return assert_conformant(record, "reliance-claim")


def explain(claim: dict[str, Any]) -> str:
    """One-paragraph human rendering. No number, on purpose."""
    lines = [
        f"Question: {claim['question']}",
        f"For purpose: {claim['context']['purpose']}",
        f"Verdict: {claim['justified']}",
    ]
    if claim.get("basis"):
        counts: dict[str, int] = {}
        for item in claim["basis"]:
            counts[item["evidence_kind"]] = counts.get(item["evidence_kind"], 0) + 1
        rendered = ", ".join(f"{kind}={count}" for kind, count in sorted(counts.items()))
        lines.append(f"Rests on: {rendered}")
    else:
        lines.append("Rests on: nothing")
    if claim.get("not_established"):
        lines.append("Not established:")
        lines.extend(f"  - {reason}" for reason in claim["not_established"])
    else:
        lines.append("Not established: nothing")
    return "\n".join(lines)
