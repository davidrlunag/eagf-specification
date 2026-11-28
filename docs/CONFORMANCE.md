# EAGF delegation records

Machine-readable companion to
[`draft-luna-eagf-agent-delegation-semantics`](https://datatracker.ietf.org/doc/draft-luna-eagf-agent-delegation-semantics/).

Five record types, their JSON Schemas, examples that must conform and examples
that must not, and a conformance evaluator with no third-party dependencies.

## Why this exists

The draft states requirements on what must survive a delegation or an
agent-to-agent handoff. Requirements written in prose are easy to claim and
hard to check. These schemas make them mechanical: a record either carries the
distinctions the requirements call for, or constructing it fails.

## Run it

```bash
python -m eagf.validate_cli --selftest
```

No installation, no network, Python 3.9+. The evaluator implements exactly the
JSON Schema keywords these schemas use and raises on any it does not know, so
it cannot silently under-validate. If `jsonschema` is installed it is used
instead, and the output says which backend ran.

Validate a single record:

```bash
python -m eagf.validate_cli path/to/record.json
```

## The five records

| Schema | What it represents | Requirement |
|---|---|---|
| `agent-profile` | An agent as a governed subject: accountable owner, purpose **with exclusions**, bounded authority grants, lifecycle state | REQ-1, REQ-6 |
| `evidence` | Material supporting a claim, with a mandatory kind: `self_report`, `platform_record` or `externally_verifiable` | REQ-5, REQ-8 |
| `recommendation` | An agent proposal. Has **no** field for an approver | HV-08, HV-18 |
| `decision` | An organizational commitment. Requires an adoption rule and keeps three facts distinct: on whose account, what was shown to the approver, who approved | REQ-2 |
| `reliance-claim` | What an organization may rely on, for one scoped question, with the evidence behind it and an explicit list of what could not be established | REQ-5, REQ-7 |

## What is deliberately absent

No trust score. There is no field in any of these records for a numeric
assessment of an agent, because a number of that shape cannot say what it rests
on, cannot distinguish an authorized action from an unauthorized one, and
cannot be re-justified in a receiving organization's context.

What replaces it is `reliance-claim`: the question being asked, the evidence
actually relied upon with its kind, and a `not_established` list. A record that
can say "authority status at time of use could not be established" is worth
more than a number that says 73.

## Two things the schemas refuse

These are enforced, not documented:

- An evidence record marked `self_report` **may not** name an independent
  attestor. That combination is the exact collapse the distinction exists to
  prevent.
- A claim **may not** be `JUSTIFIED` unless at least one thing it rests on is
  not the agent's own report, and unless nothing is left in `not_established`.
  If something material is unknown, the honest verdict is `CONDITIONAL`.

Both are covered in `--selftest`, along with the invalid examples.

## Status

Individual Internet-Draft, Informational. This is not a standard, and nothing
here claims to be one. The schemas are an implementation artefact offered so
that the requirements can be tested rather than asserted.

## Licence

- Text, schemas and examples: CC-BY-4.0 (this repository).
- Python code: BSD-3-Clause, per the copyright notice of the Internet-Draft,
  which states that Code Components extracted from the document must include
  Revised BSD License text.

---

**Schema change (2026-11-27): two axes.** `kind` is provenance only
(`self_report`, `platform_record`, `third_party_record`). What an independent
party has done with a record is carried separately in `verification`
(`not_checked`, `attested`, `recomputed`, `failed`, with `by` and `method`).

The single-axis enum this replaces had a value called `externally_verifiable`
that required an attestor, so a record produced by an independent observer,
attested by nobody and recomputed by nobody had no representation: as a
platform record it hid the independence, and as externally verifiable it forced
the producer to be named as its own attestor. Attesting an assertion and
recomputing a record are different acts and are now different values.
