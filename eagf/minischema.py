#!/usr/bin/env python3
"""
Minimal, dependency-free JSON Schema evaluator for the EAGF record family.

Why this exists: a conformance artefact that cannot run without installing a
package is a document, not a test. This module implements exactly the keywords
the EAGF schemas use, so that `python validate.py --examples` works on a bare
Python 3.9+ interpreter with no network access.

If the `jsonschema` package happens to be installed, `validate.py` prefers it.
This evaluator is the fallback and is intentionally narrow: unsupported
keywords raise, so silent under-validation is impossible.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

SUPPORTED = {
    "$schema", "$id", "$comment", "$defs", "title", "description", "examples",
    "default", "type", "required", "properties", "additionalProperties",
    "enum", "const", "pattern", "minLength", "maxLength", "minItems",
    "maxItems", "uniqueItems", "minimum", "maximum", "exclusiveMinimum",
    "items", "contains", "not", "allOf", "if", "then", "else", "$ref",
    # `format` is declared but not enforced by this evaluator; the jsonschema
    # backend enforces it. Format is annotation-only in draft 2020-12 by
    # default, so ignoring it here is spec-conformant behaviour.
    "format",
}


class SchemaError(Exception):
    """Raised when the schema uses a keyword this evaluator does not implement."""


class Validator:
    def __init__(self, schema_dir: Path):
        self.schema_dir = Path(schema_dir)
        self._by_id: dict[str, dict] = {}
        self._by_name: dict[str, dict] = {}
        for path in sorted(self.schema_dir.glob("*.json")):
            contents = json.loads(path.read_text(encoding="utf-8"))
            self._by_name[path.stem] = contents
            if "$id" in contents:
                self._by_id[contents["$id"]] = contents
            self._by_id[path.name] = contents
            self._by_id[path.stem] = contents

    # -- reference resolution ------------------------------------------------

    def _resolve(self, ref: str, root: dict) -> tuple[dict, dict]:
        """Resolve a reference to (schema_node, containing_document).

        The containing document is what a local ``#/...`` reference resolves
        against, so it has to be carried through recursion. Passing the
        resolved fragment as the new root loses ``$defs`` and breaks every
        nested local reference.
        """
        if ref.startswith("#"):
            document, node = root, ref[1:]
        else:
            uri, _, fragment = ref.partition("#")
            if uri not in self._by_id:
                raise SchemaError(f"unresolvable $ref: {ref}")
            document, node = self._by_id[uri], fragment

        if not node or not node.startswith("/"):
            return document, document

        current = document
        for token in node.lstrip("/").split("/"):
            token = token.replace("~1", "/").replace("~0", "~")
            current = current[token]
        return current, document

    def _check_keywords(self, schema: dict, path: str) -> None:
        unknown = set(schema) - SUPPORTED
        if unknown:
            raise SchemaError(
                f"schema at {path} uses unsupported keyword(s): {sorted(unknown)}"
            )

    # -- evaluation ----------------------------------------------------------

    def errors(self, instance, schema: dict, root: dict | None = None,
               path: str = "") -> list[str]:
        root = root if root is not None else schema
        self._check_keywords(schema, path or "<root>")
        out: list[str] = []
        where = path or "<root>"

        if "$ref" in schema:
            target, document = self._resolve(schema["$ref"], root)
            out.extend(self.errors(instance, target, document, path))
            # A sibling $ref plus constraints: evaluate the rest too.
            rest = {k: v for k, v in schema.items() if k != "$ref"}
            if set(rest) - {"description", "$comment"}:
                out.extend(self.errors(instance, rest, document, path))
            return out

        # type ---------------------------------------------------------------
        expected = schema.get("type")
        if expected is not None:
            types = expected if isinstance(expected, list) else [expected]
            if not any(_is_type(instance, t) for t in types):
                return [f"{where}: expected {expected}, got {_type_name(instance)}"]

        # const / enum -------------------------------------------------------
        if "const" in schema and instance != schema["const"]:
            out.append(f"{where}: must equal {schema['const']!r}")
        if "enum" in schema and instance not in schema["enum"]:
            out.append(f"{where}: {instance!r} not in {schema['enum']}")

        # combinators --------------------------------------------------------
        for sub in schema.get("allOf", []):
            out.extend(self.errors(instance, sub, root, path))
        if "not" in schema:
            if not self.errors(instance, schema["not"], root, path):
                out.append(f"{where}: must not match {schema['not']}")
        if "if" in schema:
            if not self.errors(instance, schema["if"], root, path):
                if "then" in schema:
                    out.extend(self.errors(instance, schema["then"], root, path))
            elif "else" in schema:
                out.extend(self.errors(instance, schema["else"], root, path))

        # strings ------------------------------------------------------------
        if isinstance(instance, str):
            if "pattern" in schema and not re.search(schema["pattern"], instance):
                out.append(f"{where}: does not match pattern {schema['pattern']!r}")
            if "minLength" in schema and len(instance) < schema["minLength"]:
                out.append(f"{where}: shorter than minLength {schema['minLength']}")
            if "maxLength" in schema and len(instance) > schema["maxLength"]:
                out.append(f"{where}: longer than maxLength {schema['maxLength']}")

        # numbers ------------------------------------------------------------
        if isinstance(instance, (int, float)) and not isinstance(instance, bool):
            if "minimum" in schema and instance < schema["minimum"]:
                out.append(f"{where}: less than minimum {schema['minimum']}")
            if "maximum" in schema and instance > schema["maximum"]:
                out.append(f"{where}: greater than maximum {schema['maximum']}")
            if "exclusiveMinimum" in schema and instance <= schema["exclusiveMinimum"]:
                out.append(f"{where}: not greater than {schema['exclusiveMinimum']}")

        # arrays -------------------------------------------------------------
        if isinstance(instance, list):
            if "minItems" in schema and len(instance) < schema["minItems"]:
                out.append(f"{where}: fewer than minItems {schema['minItems']}")
            if "maxItems" in schema and len(instance) > schema["maxItems"]:
                out.append(f"{where}: more than maxItems {schema['maxItems']}")
            if schema.get("uniqueItems"):
                seen = []
                for item in instance:
                    if item in seen:
                        out.append(f"{where}: duplicate item {item!r}")
                    seen.append(item)
            if "items" in schema:
                for index, item in enumerate(instance):
                    out.extend(self.errors(item, schema["items"], root, f"{path}/{index}"))
            if "contains" in schema:
                if not any(
                    not self.errors(item, schema["contains"], root, path)
                    for item in instance
                ):
                    out.append(f"{where}: no item matches the required 'contains' shape")

        # objects ------------------------------------------------------------
        if isinstance(instance, dict):
            for key in schema.get("required", []):
                if key not in instance:
                    out.append(f"{where}: missing required property {key!r}")

            properties = schema.get("properties", {})
            for key, value in instance.items():
                if key in properties:
                    out.extend(
                        self.errors(value, properties[key], root, f"{path}/{key}")
                    )
                elif schema.get("additionalProperties") is False:
                    out.append(f"{where}: unexpected property {key!r}")

        return out

    def validate(self, instance, schema_name: str) -> list[str]:
        schema = self._by_name[schema_name]
        return self.errors(instance, schema, schema)


def _is_type(instance, name: str) -> bool:
    if name == "object":
        return isinstance(instance, dict)
    if name == "array":
        return isinstance(instance, list)
    if name == "string":
        return isinstance(instance, str)
    if name == "integer":
        return isinstance(instance, int) and not isinstance(instance, bool)
    if name == "number":
        return isinstance(instance, (int, float)) and not isinstance(instance, bool)
    if name == "boolean":
        return isinstance(instance, bool)
    if name == "null":
        return instance is None
    raise SchemaError(f"unsupported type keyword: {name}")


def _type_name(instance) -> str:
    if instance is None:
        return "null"
    if isinstance(instance, bool):
        return "boolean"
    if isinstance(instance, dict):
        return "object"
    if isinstance(instance, list):
        return "array"
    if isinstance(instance, str):
        return "string"
    if isinstance(instance, int):
        return "integer"
    if isinstance(instance, float):
        return "number"
    return type(instance).__name__
