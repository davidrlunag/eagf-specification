"""Builders that turn platform objects into conformant EAGF records.

Design rule, and the reason this module can refuse to work:

    When the platform does not know something the schema requires, the builder
    raises `CannotConformallyRecord`. It does not invent a placeholder.

A placeholder exclusion such as "unspecified" would validate and would be a
lie. The framework this implements exists to prevent exactly that substitution,
so the module reproduces the discipline: NOT DEMONSTRATED, never a fake PASS.

The second design rule concerns the legacy model. `AgentProfile.authority` is a
list of action names. That is infrastructure permission, not organizational
Authority (RM-003C), and it is preserved as a runtime hint rather than promoted
into `authority_grants`.
"""
from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import Any, Iterable, Sequence

from .validation import assert_conformant

ALLOWED_ID_PREFIXES = ("spiffe://", "did:", "urn:", "https://")

OWNER_KINDS = ("person", "role", "organizational_unit")
PROVENANCE_KINDS = ("self_report", "platform_record", "third_party_record")
VERIFICATION_STATES = ("not_checked", "recomputed", "failed", "unresolvable")
#: States that record a party having acted, and therefore require that party and
#: a method to be named. Only not_checked does not.
VERIFIED_STATES = ("recomputed", "failed", "unresolvable")

#: Legacy `AgentStatus` -> EAGF lifecycle_state (RM-007).
LEGACY_LIFECYCLE = {
    "DRAFT": "proposed",
    "REGISTERED": "active",
    "SUSPENDED": "suspended",
    "REVOKED": "revoked",
    "RETIRED": "retired",
}

#: Legacy `Evidence.source` -> provenance. Provenance only: whether anyone
#: recomputed the record is a separate question, carried in `verification`;
#: attestation of the assertion is a further separate fact.
LEGACY_SOURCE_TO_PROVENANCE = {
    "REGISTRY": "platform_record",
    "AUDIT_LOG": "platform_record",
    "ASSESSMENT": "platform_record",
    "BEHAVIORAL": "platform_record",
    "CONTEXTUAL": "platform_record",
    "EXTERNAL": "third_party_record",
}


class CannotConformallyRecord(ValueError):
    """The platform lacks a fact the schema requires.

    Attributes:
        field: dotted path of the missing fact.
        reason: why the fact cannot be defaulted.
    """

    def __init__(self, field: str, reason: str):
        self.field = field
        self.reason = reason
        super().__init__(f"cannot conformally record {field}: {reason}")


# -- helpers -----------------------------------------------------------------

def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")


def _iso(value: Any) -> str | None:
    if value is None:
        return None
    if isinstance(value, str):
        return value
    if isinstance(value, datetime):
        if value.tzinfo is None:
            value = value.replace(tzinfo=timezone.utc)
        return value.isoformat().replace("+00:00", "Z")
    raise CannotConformallyRecord("timestamp", f"cannot render {type(value).__name__} as RFC 3339")


def normalise_agent_id(legacy_aai: str, *, owner: str | None = None) -> tuple[str, list[str]]:
    """Return `(canonical_agent_id, aliases)`.

    A vendor-private scheme is never returned as the canonical identifier: it is
    preserved as an alias and a resolvable SPIFFE identity is derived from the
    trust domain. If no trust domain can be found, this raises rather than
    falling back to the private scheme.
    """
    if not legacy_aai or not isinstance(legacy_aai, str):
        raise CannotConformallyRecord("agent_id", "empty identifier")

    if legacy_aai.startswith(ALLOWED_ID_PREFIXES):
        return legacy_aai, []

    body = legacy_aai.split("://", 1)[-1]
    parts = [part for part in body.split("/") if part]
    if not parts:
        raise CannotConformallyRecord("agent_id", f"{legacy_aai!r} has no path components")

    domain = parts[0] if "." in parts[0] else None
    if domain is None and owner and "." in str(owner):
        domain = str(owner)
    if domain is None:
        raise CannotConformallyRecord(
            "agent_id",
            f"{legacy_aai!r} carries no resolvable trust domain and no domain-shaped "
            "owner was supplied; a vendor-private identifier cannot anchor a "
            "cross-organizational record",
        )

    return f"spiffe://{domain}/agent/{parts[-1]}", [legacy_aai]


def lifecycle_state(status: Any) -> str:
    """Map a legacy `AgentStatus` (or its string form) to a lifecycle_state."""
    raw = str(status)
    key = raw.split(".")[-1].upper()
    if key in LEGACY_LIFECYCLE:
        return LEGACY_LIFECYCLE[key]
    if raw.lower() in LEGACY_LIFECYCLE.values():
        return raw.lower()
    raise CannotConformallyRecord(
        "lifecycle_state", f"unrecognised status {status!r}; known: {sorted(LEGACY_LIFECYCLE)}"
    )


def accountable_owner_block(*, principal: str, kind: str, resolvable_at: str | None = None,
                            contact: str | None = None) -> dict[str, Any]:
    """REQ-6: an owner a third party can actually resolve."""
    if not principal:
        raise CannotConformallyRecord(
            "accountable_owner", "REQ-6 requires an identifiable accountable owner"
        )
    if kind not in OWNER_KINDS:
        raise CannotConformallyRecord(
            "accountable_owner.kind", f"expected one of {OWNER_KINDS}, got {kind!r}"
        )
    if not resolvable_at:
        raise CannotConformallyRecord(
            "accountable_owner.resolvable_at",
            "an owner nobody can resolve is indistinguishable from no owner; supply a "
            "directory, registry or contract reference",
        )
    block = {"principal": principal, "kind": kind, "resolvable_at": resolvable_at}
    if contact:
        block["contact"] = contact
    return block


def purpose_block(*, statement: str, exclusions: Sequence[str],
                  capability: str | None = None) -> dict[str, Any]:
    """Purpose must carry its own limits, or it cannot bound Authority (REQ-1)."""
    if not statement or len(statement.strip()) < 10:
        raise CannotConformallyRecord(
            "purpose.statement", "a purpose shorter than 10 characters is not a purpose"
        )
    exclusions = [e for e in (exclusions or []) if e and e.strip()]
    if not exclusions:
        raise CannotConformallyRecord(
            "purpose.exclusions",
            "REQ-1: a purpose with no declared exclusions cannot bound Authority. "
            "Declare what the agent must NOT do. This is deliberately not defaultable.",
        )
    block: dict[str, Any] = {"statement": statement.strip(), "exclusions": exclusions}
    if capability:
        block["capability"] = capability
    return block


def authority_grant(*, purpose: str, delegator: str, excludes: Sequence[str],
                    valid_from: Any = None, valid_until: Any = None,
                    cumulative_bound: dict[str, Any] | None = None,
                    chain_depth_remaining: int | None = None,
                    granted_by_decision: dict[str, Any] | None = None) -> dict[str, Any]:
    """A bounded Authority scope (REQ-1). Not a permission."""
    if not purpose or len(purpose.strip()) < 3:
        raise CannotConformallyRecord("authority_grants.purpose", "missing purpose")
    if not delegator:
        raise CannotConformallyRecord(
            "authority_grants.delegator",
            "REQ-1 requires the identity of the delegator; Authority without a source "
            "cannot be withdrawn or audited",
        )
    excludes = [e for e in (excludes or []) if e and e.strip()]
    if not excludes:
        raise CannotConformallyRecord(
            "authority_grants.excludes",
            "REQ-1 requires limits. An empty exclusion list is not a limit.",
        )

    scope: dict[str, Any] = {
        "purpose": purpose.strip(),
        "delegator": delegator,
        "excludes": excludes,
    }
    if valid_from:
        scope["valid_from"] = _iso(valid_from)
    if valid_until:
        scope["valid_until"] = _iso(valid_until)
    if cumulative_bound:
        scope["cumulative_bound"] = cumulative_bound
    if chain_depth_remaining is not None:
        if chain_depth_remaining < 0:
            raise CannotConformallyRecord(
                "authority_grants.chain_depth_remaining", "cannot be negative"
            )
        scope["chain_depth_remaining"] = chain_depth_remaining
    if granted_by_decision:
        scope["granted_by_decision"] = granted_by_decision
    return scope


def legacy_permissions_as_runtime_hints(actions: Iterable[str] | None) -> dict[str, Any]:
    """Preserve `authority: [action, ...]` without calling it Authority.

    RM-003C: an infrastructure permission is not organizational Authority.
    Demoting the legacy list to a runtime hint keeps the information without
    letting it masquerade as a delegation.
    """
    return {
        "legacy_permission_actions": sorted(a for a in (actions or []) if a),
        "note": (
            "Infrastructure permissions carried over from the legacy model. They "
            "are NOT organizational Authority (RM-003C) and confer none. Authority "
            "lives in authority_grants."
        ),
    }


# -- records -----------------------------------------------------------------

def agent_profile_record(*, legacy_aai: str, owner: str, purpose: dict[str, Any],
                         authority_grants: Sequence[dict[str, Any]],
                         accountable_owner: dict[str, Any],
                         lifecycle_status: Any = "REGISTERED",
                         agent_type: str = "autonomous",
                         aliases: Iterable[str] = (),
                         runtime: dict[str, Any] | None = None,
                         created_at: Any = None,
                         created_by: str | None = None) -> dict[str, Any]:
    agent_id, inferred_aliases = normalise_agent_id(legacy_aai, owner=owner)
    state = lifecycle_state(lifecycle_status)
    if not authority_grants and state not in ("revoked", "retired"):
        raise CannotConformallyRecord(
            "authority_grants",
            "an agent that is not revoked or retired with no bounded Authority "
            "grant cannot be governed; registering it would record a subject "
            "with no mandate",
        )

    all_aliases = list(dict.fromkeys([*inferred_aliases, *aliases]))
    record: dict[str, Any] = {
        "agent_id": agent_id,
        "accountable_owner": accountable_owner,
        "purpose": purpose,
        "lifecycle_state": state,
        "authority_grants": list(authority_grants),
        "agent_type": agent_type,
    }
    if all_aliases:
        record["aliases"] = all_aliases
    if runtime:
        record["runtime"] = runtime
    if created_at:
        record["created_at"] = _iso(created_at)
    if created_by:
        record["created_by"] = created_by

    return assert_conformant(record, "agent-profile")


def qualified_confidence(value: float, *, method: str,
                         scale: str = "ratio_0_1") -> dict[str, Any]:
    """Confidence with its interpretation attached (ASM-002, ASM-003)."""
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise CannotConformallyRecord("confidence.value", "must be a number")
    if not 0.0 <= float(value) <= 1.0:
        raise CannotConformallyRecord("confidence.value", "must be within 0..1")
    if not method or len(method.strip()) < 3:
        raise CannotConformallyRecord(
            "confidence.method",
            "ASM-002: a confidence without a named method is a naked number and "
            "MUST NOT be exchanged",
        )
    return {"value": float(value), "scale": scale, "method": method.strip()}


def infer_provenance(*, source: str | None, produced_by: str,
                     subject_agent: str) -> tuple[str, list[str]]:
    """Infer provenance, returning the record's own uncertainty as notes.

    Verification is deliberately *not* inferred. Whether an independent party
    recomputed the record, or attested the assertion, is a fact the caller either
    has or does not have; guessing it is how a schema ends up paying for
    conformance with a false statement.
    """
    notes: list[str] = []
    candidate = LEGACY_SOURCE_TO_PROVENANCE.get((source or "").upper(), "platform_record")

    if produced_by == subject_agent:
        notes.append(
            "produced_by is the subject agent itself; recorded as self_report (HV-20)"
        )
        return "self_report", notes

    if candidate == "third_party_record":
        notes.append(
            "source was EXTERNAL; recorded as third_party_record. Independence is "
            "stated; whether anyone recomputed it is a different fact and belongs "
            "in `verification`; attestation is a further separate fact"
        )
        return "third_party_record", notes

    return "platform_record", notes


def evidence_record(*, subject_agent: str, assertion: str, produced_by: str,
                    source: str | None = None, kind: str | None = None,
                    value: dict[str, Any] | None = None,
                    verification: dict[str, Any] | None = None,
                    attestation: dict[str, Any] | None = None,
                    anchoring: dict[str, Any] | None = None,
                    confidence: dict[str, Any] | None = None,
                    observed_at: Any = None, recorded_at: Any = None,
                    recorded_by: str | None = None, expires_at: Any = None,
                    supports: Iterable[dict[str, Any]] = (),
                    challenges: Iterable[dict[str, Any]] = (),
                    classification: str | None = None,
                    reasoning: str | None = None,
                    evidence_id: str | None = None,
                    ) -> tuple[dict[str, Any], list[str]]:
    """Build an Evidence record. Returns `(record, notes)`.

    `notes` explains any inference, so a caller cannot silently treat an
    inferred provenance as a declared one. An explicit `kind` must agree with
    the producer: a record produced by the subject agent is `self_report`, and
    a `self_report` is produced by the subject agent. A contradiction is
    refused rather than overwritten.
    """
    notes: list[str] = []
    if kind is None:
        kind, notes = infer_provenance(
            source=source, produced_by=produced_by, subject_agent=subject_agent,
        )
    if kind not in PROVENANCE_KINDS:
        raise CannotConformallyRecord("kind", f"expected one of {PROVENANCE_KINDS}, got {kind!r}")
    if produced_by == subject_agent and kind != "self_report":
        raise CannotConformallyRecord(
            "kind",
            "produced_by is the subject agent itself, so the evidence is "
            "self_report; an explicit different kind contradicts the producer",
        )
    if kind == "self_report" and produced_by != subject_agent:
        raise CannotConformallyRecord(
            "kind",
            "self_report evidence must be produced by the subject agent",
        )

    state = (verification or {}).get("state")
    if state is not None and state not in VERIFICATION_STATES:
        raise CannotConformallyRecord(
            "verification.state",
            f"expected one of {VERIFICATION_STATES}, got {state!r}",
        )
    if state in VERIFIED_STATES:
        by = (verification or {}).get("by")
        if not by:
            raise CannotConformallyRecord(
                "verification.by",
                "a record cannot claim to have been recomputed or found "
                "unresolvable without naming the independent party that did it",
            )
        if by == produced_by:
            raise CannotConformallyRecord(
                "verification.by",
                "the producer cannot be its own checker: producing a record and "
                "recomputing it are different acts, and naming the producer here "
                "satisfies a schema while misstating a fact",
            )
        if not (verification or {}).get("method"):
            raise CannotConformallyRecord(
                "verification.method",
                "a verification state must name the method so that a conforming "
                "checker can re-run it; without a method the state is a claim "
                "nobody can check",
            )
    if attestation is not None:
        if attestation.get("by") and attestation["by"] == produced_by:
            raise CannotConformallyRecord(
                "attestation.by",
                "the producer cannot be its own attestor: a party asserting that a "
                "statement is true is a different act from producing the record",
            )

    record: dict[str, Any] = {
        "evidence_id": evidence_id or str(uuid.uuid4()),
        "subject_agent": subject_agent,
        "kind": kind,
        "assertion": assertion,
        "produced_by": produced_by,
        "recorded_at": _iso(recorded_at) or _utc_now(),
    }
    if source:
        record["source_system"] = source
    if verification:
        record["verification"] = verification
    if attestation:
        record["attestation"] = attestation
    if anchoring:
        record["integrity"] = {"anchoring": anchoring}
    if value:
        record["value"] = value
    if confidence:
        record["confidence"] = confidence
    if observed_at:
        record["observed_at"] = _iso(observed_at)
    if recorded_by:
        record["recorded_by"] = recorded_by
    if expires_at:
        record["expires_at"] = _iso(expires_at)
    supports = list(supports)
    if supports:
        record["supports"] = supports
    challenges = list(challenges)
    if challenges:
        record["challenges"] = challenges
    if classification:
        record["handling"] = {"classification": classification}
    if reasoning:
        record["reasoning"] = reasoning

    return assert_conformant(record, "evidence"), notes


def recommendation_record(*, agent_id: str, action_kind: str,
                          proposed_at: Any = None,
                          parameters: dict[str, Any] | None = None,
                          target: str | None = None,
                          irreversible: bool = False,
                          basis: Iterable[dict[str, Any]] = (),
                          confidence: dict[str, Any] | None = None,
                          reasoning: str | None = None,
                          context_qualification: dict[str, Any] | None = None,
                          recommendation_id: str | None = None) -> dict[str, Any]:
    """A proposal. There is no argument to record an adoption, by design."""
    action: dict[str, Any] = {"kind": action_kind, "irreversible": irreversible}
    if parameters:
        action["parameters"] = parameters
    if target:
        action["target"] = target

    record: dict[str, Any] = {
        "recommendation_id": recommendation_id or str(uuid.uuid4()),
        "agent_id": agent_id,
        "proposed_action": action,
        "requires_decision": True,
        "created_at": _iso(proposed_at) or _utc_now(),
    }
    basis = list(basis)
    if basis:
        record["basis"] = basis
    if confidence:
        record["confidence"] = confidence
    if reasoning:
        record["reasoning"] = reasoning
    if context_qualification:
        record["context_qualification"] = context_qualification

    return assert_conformant(record, "recommendation")


def decision_record(*, account: dict[str, Any],
                    presented_to_approver: dict[str, Any],
                    adopted_by: dict[str, Any],
                    adoption_rule: dict[str, Any],
                    scope: dict[str, Any],
                    adopted_at: Any = None,
                    decision_type: str | None = None,
                    is_adverse_determination: bool = False,
                    valid_until: Any = None,
                    revocation: dict[str, Any] | None = None,
                    supersedes: str | None = None,
                    decision_id: str | None = None) -> dict[str, Any]:
    """An organizational commitment. All three REQ-2 facts are required."""
    principal = (adopted_by or {}).get("principal", "")
    if not principal:
        raise CannotConformallyRecord(
            "adopted_by", "HV-18: an agent output is not a Decision without an authorized adopter"
        )
    # Reject every scheme agent_id allows, plus the legacy agent: prefix.
    if principal.startswith(ALLOWED_ID_PREFIXES + ("agent:",)):
        raise CannotConformallyRecord(
            "adopted_by.principal",
            "an agent cannot adopt a Decision; HV-18 and REQ-2 require an "
            "authorized human, role or organizational unit",
        )

    record: dict[str, Any] = {
        "decision_id": decision_id or str(uuid.uuid4()),
        "account": account,
        "presented_to_approver": presented_to_approver,
        "adopted_by": adopted_by,
        "adoption_rule": adoption_rule,
        "scope": scope,
        "adopted_at": _iso(adopted_at) or _utc_now(),
        "is_adverse_determination": is_adverse_determination,
    }
    if decision_type:
        record["decision_type"] = decision_type
    if valid_until:
        record["valid_until"] = _iso(valid_until)
    if revocation:
        record["revocation"] = revocation
    if supersedes:
        record["supersedes"] = supersedes

    return assert_conformant(record, "decision")


def content_ref(digest: str, *, alg: str = "sha-256", uri: str | None = None) -> dict[str, Any]:
    """REQ-2: a content-bound reference, not a mutable pointer."""
    if not digest or len(digest) < 32:
        raise CannotConformallyRecord(
            "content_ref.digest", "a digest shorter than 32 characters is not content-bound"
        )
    ref: dict[str, Any] = {"alg": alg, "digest": digest}
    if uri:
        ref["uri"] = uri
    return ref


def decision_ref(decision_id: str, digest: str, *, resolved: bool,
                 alg: str = "sha-256") -> dict[str, Any]:
    return {
        "decision_id": decision_id,
        "record_ref": content_ref(digest, alg=alg),
        "resolved": resolved,
    }
