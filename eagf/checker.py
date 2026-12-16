"""Re-run a stored verification state (REQ-5).

A stored verification state is a claim by the producer, not a fact.  A
conforming checker re-runs the named method and may reach a different state;
where it does, the checker's report governs.

This module implements one checkable method, `record_content_digest`: the
SHA-256 digest of the canonical JSON (UTF-8, sorted keys, no whitespace) of the
record without its `verification`, `attestation` and `integrity` members.  The
commitment is the record's `integrity.record_digest` when present, or one supplied
by the caller.  The existing example records carry illustrative digests; they
are not expected to match this check.
"""
from __future__ import annotations

import hashlib
import json
from typing import Any

CONTENT_FIELDS_EXCLUDED = ("verification", "attestation", "integrity")
_HASHLIB_NAMES = {
    "sha-256": "sha256",
    "sha-384": "sha384",
    "sha-512": "sha512",
}


def canonical_json(value: Any) -> str:
    """Canonical JSON used for the content commitment."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def record_content_digest(record: dict[str, Any], *, alg: str = "sha-256") -> dict[str, str]:
    """Digest of the record content, excluding verification, attestation and integrity."""
    content = {k: v for k, v in record.items() if k not in CONTENT_FIELDS_EXCLUDED}
    name = _HASHLIB_NAMES.get(alg)
    if name is None:
        raise ValueError(f"unsupported digest algorithm {alg!r}")
    digest = hashlib.new(name, canonical_json(content).encode("utf-8")).hexdigest()
    return {"alg": alg, "digest": digest}


def recheck(record: dict[str, Any], *,
            commitment: dict[str, Any] | None = None) -> dict[str, Any]:
    """Report what a checker observes, independent of the stored state.

    Returns a report with `stored_state`, `observed_state`, and `governs` (True
    when the observation contradicts the stored state).  `not_checked` means no
    commitment was available to re-run.
    """
    stored = (record.get("verification") or {}).get("state", "not_checked")
    commitment = commitment or (record.get("integrity") or {}).get("record_digest")
    if not commitment:
        return {
            "stored_state": stored,
            "observed_state": "not_checked",
            "governs": False,
            "method": "record_content_digest",
            "detail": "no record content commitment present",
        }
    computed = record_content_digest(record, alg=commitment.get("alg", "sha-256"))
    observed = "recomputed" if computed["digest"] == commitment.get("digest") else "failed"
    return {
        "stored_state": stored,
        "observed_state": observed,
        "governs": observed != stored,
        "method": "record_content_digest",
        "commitment": commitment,
        "computed": computed,
    }
