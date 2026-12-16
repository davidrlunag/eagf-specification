"""Conformance artefacts for AI agent delegation and handoff records.

This package is the machine-readable companion to
``draft-luna-eagf-agent-delegation-semantics``. It contains:

* ``schemas/``    the five record schemas plus shared definitions;
* ``examples/``   records that must conform, and records that must not;
* ``validation``  schema resolution and checking;
* ``records``     builders that refuse to record what is not known;
* ``assessment``  the Reliance Claim, which is what replaces a trust score;
* ``checker``     re-runs a stored verification state against its commitment;
* ``selftest``    the conformance suite, runnable without third-party packages.

Quick start::

    python -m eagf.validate_cli --selftest
    python -m eagf.validate_cli --examples
    python -m eagf.validate_cli record.json

There is no numeric trust score anywhere in this package. A score cannot say
what it rests on, cannot distinguish authorized from unauthorized, and cannot
be re-justified in a receiving context.
"""

__version__ = "0.2.0"

__all__ = ["assessment", "checker", "minischema", "records", "selftest", "validation"]
