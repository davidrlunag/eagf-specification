"""Command line entry point for the conformance artefacts.

Everything is runnable with a bare Python 3.9+ interpreter: no pytest, no
jsonschema, no network.

    python -m eagf.validate_cli --selftest    # full suite
    python -m eagf.validate_cli --examples     # example corpus only
    python -m eagf.validate_cli record.json    # one record
"""
from __future__ import annotations

import argparse
import inspect
import json
import sys
import traceback
from pathlib import Path
from urllib.parse import unquote, urljoin

from . import validation

PKG = Path(__file__).resolve().parent
SCHEMA_DIR = PKG / "schemas"
EXAMPLES_DIR = PKG / "examples"
FIXTURES_DIR = PKG.parent / "examples"


def infer_schema(doc: dict) -> str | None:
    if "reliance_id" in doc:
        return "reliance-claim"
    if "recommendation_id" in doc:
        return "recommendation"
    if "decision_id" in doc:
        return "decision"
    if "evidence_id" in doc:
        return "evidence"
    if "accountable_owner" in doc:
        return "agent-profile"
    return None


def _iter_schema_refs(node) -> list[str]:
    refs: list[str] = []
    if isinstance(node, dict):
        ref = node.get("$ref")
        if isinstance(ref, str):
            refs.append(ref)
        for value in node.values():
            refs.extend(_iter_schema_refs(value))
    elif isinstance(node, list):
        for value in node:
            refs.extend(_iter_schema_refs(value))
    return refs


def _json_pointer(document, pointer: str):
    if pointer in ("", "#"):
        return document
    if pointer.startswith("#"):
        pointer = pointer[1:]
    if pointer == "":
        return document
    if not pointer.startswith("/"):
        raise KeyError(f"unsupported JSON Pointer {pointer!r}")
    current = document
    for raw in pointer[1:].split("/"):
        token = unquote(raw).replace("~1", "/").replace("~0", "~")
        if isinstance(current, list):
            try:
                current = current[int(token)]
            except (ValueError, IndexError) as exc:
                raise KeyError(token) from exc
        elif isinstance(current, dict):
            if token not in current:
                raise KeyError(token)
            current = current[token]
        else:
            raise KeyError(token)
    return current


def _resolve_schema_ref(ref: str, document: dict, by_id: dict[str, dict]):
    if ref.startswith("#"):
        target = document
        fragment = ref[1:]
    else:
        base, _, fragment = ref.partition("#")
        current_id = document.get("$id", "")
        resolved = urljoin(current_id, base) if current_id else base
        if resolved not in by_id:
            raise KeyError(f"unknown schema {resolved!r}")
        target = by_id[resolved]
    _json_pointer(target, fragment)


def run_examples() -> int:
    """valid/ must conform; invalid/ must be rejected."""
    failures = 0
    checked = 0

    for kind, should_pass in (("valid", True), ("invalid", False)):
        directory = EXAMPLES_DIR / kind
        if not directory.exists():
            continue
        for path in sorted(directory.glob("*.json")):
            schema_name = path.name.split("__")[0]
            doc = json.loads(path.read_text(encoding="utf-8"))
            errors = validation.validate_record(doc, schema_name)
            checked += 1

            if should_pass and errors:
                failures += 1
                print(f"FAIL  {kind}/{path.name} should conform but did not:")
                for message in errors:
                    print(f"  at {message}")
            elif not should_pass and not errors:
                failures += 1
                print(f"FAIL  {kind}/{path.name} should be rejected but conformed.")
            elif not should_pass:
                print(f"ok    {kind}/{path.name} rejected as intended")
            else:
                print(f"ok    {kind}/{path.name}")

    print(f"\n{checked} example(s) checked, {failures} unexpected result(s).")
    return 1 if failures else 0


def run_fixture_examples() -> int:
    """Validate the root examples/ fixtures against their inferred schemas."""
    failures = 0
    checked = 0

    for path in sorted(FIXTURES_DIR.rglob("*.json")):
        relative = path.relative_to(FIXTURES_DIR)
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            failures += 1
            print(f"FAIL  examples/{relative}: cannot read JSON: {exc}")
            continue

        schema_name = infer_schema(doc) if isinstance(doc, dict) else None
        if schema_name is None:
            failures += 1
            print(f"FAIL  examples/{relative}: could not infer a schema")
            continue

        errors = validation.validate_record(doc, schema_name)
        checked += 1
        if errors:
            failures += 1
            print(f"FAIL  examples/{relative} as {schema_name}:")
            for message in errors:
                print(f"  at {message}")
        else:
            print(f"ok    examples/{relative} as {schema_name}")

    print(f"\n{checked} fixture record(s) checked, {failures} unexpected result(s).")
    return 1 if failures else 0


def check_schema_hygiene() -> int:
    """Every schema must declare 2020-12, have an $id, and resolve its $refs."""
    failures = 0
    documents: list[tuple[Path, dict]] = []
    by_id: dict[str, dict] = {}

    for path in sorted(SCHEMA_DIR.glob("*.json")):
        try:
            contents = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"FAIL  {path.name}: cannot read JSON: {exc}")
            failures += 1
            continue
        if not isinstance(contents, dict):
            print(f"FAIL  {path.name}: schema is not a JSON object")
            failures += 1
            continue

        if not contents.get("$schema", "").endswith("2020-12/schema"):
            print(f"FAIL  {path.name}: does not declare JSON Schema 2020-12")
            failures += 1
        if "$id" not in contents:
            print(f"FAIL  {path.name}: has no $id")
            failures += 1
        else:
            by_id[contents["$id"]] = contents
        documents.append((path, contents))

    for path, contents in documents:
        for ref in _iter_schema_refs(contents):
            try:
                _resolve_schema_ref(ref, contents, by_id)
            except (KeyError, TypeError, ValueError, IndexError) as exc:
                print(f"FAIL  {path.name}: unresolved $ref {ref!r}: {exc}")
                failures += 1

    print(f"schema hygiene: {failures} problem(s)")
    return failures


def run_selftest() -> int:
    from . import selftest

    failures: list[tuple[str, str]] = []
    ran = 0

    for name, fn in sorted(vars(selftest).items()):
        if not name.startswith("test_") or not callable(fn):
            continue
        if inspect.signature(fn).parameters:
            continue
        ran += 1
        try:
            fn()
        except Exception:
            failures.append((name, traceback.format_exc()))
            print(f"FAIL  {name}")
        else:
            print(f"ok    {name}")

    print()
    hygiene = check_schema_hygiene()
    print()
    example_rc = run_examples()
    print()
    fixture_rc = run_fixture_examples()

    if failures:
        print()
        for name, tb in failures:
            print(f"--- {name}\n{tb}")

    print(f"\n{ran} check(s) run, {len(failures)} failed.")
    return 1 if failures or hygiene or example_rc or fixture_rc else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("document", nargs="?", help="JSON file to validate")
    parser.add_argument("--schema", choices=validation.KINDS, help="schema to use")
    parser.add_argument("--examples", action="store_true",
                        help="validate the bundled examples only")
    parser.add_argument("--selftest", action="store_true",
                        help="run the full conformance suite")
    args = parser.parse_args(argv)

    print(f"backend: {validation.backend()}")
    print(f"schemas: {validation.schema_dir()}\n")

    if args.selftest:
        return run_selftest()
    if args.examples:
        return run_examples()

    if not args.document:
        parser.error("provide a document, or use --examples / --selftest")

    doc = json.loads(Path(args.document).read_text(encoding="utf-8"))
    name = args.schema or infer_schema(doc)
    if name is None:
        print("Could not infer a schema; pass --schema explicitly.", file=sys.stderr)
        return 2

    errors = validation.validate_record(doc, name)
    if not errors:
        print(f"VALID as {name}")
        return 0

    print(f"INVALID as {name} ({len(errors)} error(s)):")
    for message in errors:
        print(f"  at {message}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
