"""Record validation: the gate that stops the platform from lying.

A governance product that can express a requirement only in prose will violate
it silently. This module makes the requirement executable.

Backends, chosen automatically:
  * `jsonschema` (draft 2020-12, full, including `format`) when installed;
  * `minischema`, a dependency-free evaluator, otherwise.

Both are used through the same API, so behaviour does not depend on what
happens to be installed -- only the strictness of `format` does.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

from .minischema import SchemaError, Validator

KINDS = (
    "agent-profile",
    "reliance-claim",
    "recommendation",
    "decision",
    "evidence",
)


class RecordNotConformant(ValueError):
    """Raised when a record does not satisfy its schema.

    `errors` is retained in full: a caller that swallows this exception still
    has to handle a list it can log, which is the point.
    """

    def __init__(self, kind: str, errors: list[str]):
        self.kind = kind
        self.errors = list(errors)
        preview = "; ".join(self.errors[:5])
        more = "" if len(self.errors) <= 5 else f" (+{len(self.errors) - 5} more)"
        super().__init__(f"{kind} record is not conformant: {preview}{more}")


# -- backend selection -------------------------------------------------------

def schema_dir() -> Path:
    """Location of the schema family.

    `EAGF_SCHEMA_DIR` overrides it, which keeps the package testable from a
    staging tree and lets CI point at a pinned copy.
    """
    override = os.environ.get("EAGF_SCHEMA_DIR")
    if override:
        return Path(override)
    return Path(__file__).resolve().parent / "schemas"


try:  # pragma: no cover - environment dependent
    import jsonschema as _jsonschema
    from referencing import Registry, Resource

    _BACKEND = "jsonschema"
except Exception:  # pragma: no cover
    _jsonschema = None
    _BACKEND = "mini"


def backend() -> str:
    return _BACKEND


_mini: Validator | None = None
_registry = None


def _mini_validator() -> Validator:
    global _mini
    if _mini is None:
        _mini = Validator(schema_dir())
    return _mini


def _schema(name: str) -> dict:
    path = schema_dir() / f"{name}.json"
    if not path.exists():
        raise FileNotFoundError(f"no schema {name!r} in {schema_dir()}")
    return json.loads(path.read_text(encoding="utf-8"))


def _registry_for_refs():
    global _registry
    if _registry is None:
        resources = []
        for path in sorted(schema_dir().glob("*.json")):
            contents = json.loads(path.read_text(encoding="utf-8"))
            if "$id" not in contents:
                raise ValueError(f"{path.name} has no $id; cannot be referenced")
            resources.append((contents["$id"], Resource.from_contents(contents)))
        _registry = Registry().with_resources(resources)
    return _registry


# -- public API --------------------------------------------------------------

def validate_record(record: dict[str, Any], kind: str) -> list[str]:
    """Return a list of human-readable errors. Empty means conformant."""
    if kind not in KINDS:
        raise ValueError(f"unknown record kind {kind!r}; expected one of {KINDS}")
    if not isinstance(record, dict):
        return [f"<root>: expected an object, got {type(record).__name__}"]

    if _BACKEND == "jsonschema":
        validator = _jsonschema.Draft202012Validator(
            _schema(kind),
            registry=_registry_for_refs(),
            format_checker=_jsonschema.FormatChecker(),
        )
        out = []
        for error in validator.iter_errors(record):
            location = "/".join(str(p) for p in error.absolute_path) or "<root>"
            out.append(f"{location}: {error.message}")
        return sorted(out)

    return _mini_validator().validate(record, kind)


def is_conformant(record: dict[str, Any], kind: str) -> bool:
    return not validate_record(record, kind)


def assert_conformant(record: dict[str, Any], kind: str) -> dict[str, Any]:
    """Return the record unchanged, or raise with every error attached."""
    errors = validate_record(record, kind)
    if errors:
        raise RecordNotConformant(kind, errors)
    return record


def conformance_summary(record: dict[str, Any], kind: str) -> dict[str, Any]:
    """Non-raising form, for reporting rather than gating."""
    errors = validate_record(record, kind)
    return {
        "kind": kind,
        "conformant": not errors,
        "errors": errors,
        "backend": _BACKEND,
    }
