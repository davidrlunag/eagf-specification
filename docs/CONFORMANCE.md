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
instead, and the output says which backend ran. The selftest also validates the
records in the root `examples/` fixtures and checks that every `$ref` in the
schema family resolves; CI runs the same command on pull requests.

Validate a single record:

```bash
python -m eagf.validate_cli path/to/record.json
```

## The five records

| Schema | What it represents | Requirement |
|---|---|---|
| `agent-profile` | An agent as a governed subject: accountable owner, purpose **with exclusions**, bounded authority grants, lifecycle state | REQ-1, REQ-6 |
| `evidence` | Material supporting a claim: provenance (`self_report`, `platform_record` or `third_party_record`), a separate verification state, and optional attestation/anchoring | REQ-5, REQ-8 |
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

## Verification, attestation and anchoring

`kind` is provenance only: who produced the record. Three further facts are
separate from it and from each other:

- `verification` is what an independent party has done with **the record**:
  `not_checked`, `recomputed`, `failed` or `unresolvable`. Every state other
  than `not_checked` names the party (`by`) and the method, so a conforming
  checker can re-run it. `recomputed` means the bytes matched the commitment
  fixed when the work ran; it does not mean the assertion is true.
- `attestation` is a party's assertion that the statement is true. It is not a
  verification state. An attested-only record has verification state
  `not_checked`.
- `integrity.anchoring` says where the record is held or logged, who controls
  that place and whether the operator can rewrite it. An anchored record can
  still be wrong.

A stored verification state is a claim, not a fact. `eagf/checker.py` recomputes
the record content digest and reports what it observes; where that contradicts
the stored state, the checker's report governs. The bundled example records carry
illustrative digests; the checker's positive and negative cases are exercised in
`--selftest`.

## Two things the schemas refuse

These are enforced, not documented:

- A verification state that records an act **may not** omit the party or the
  method. A record that says it was recomputed, or could not be resolved,
  without naming who did it and how is not verifiable.
- A claim **may not** be `JUSTIFIED` unless at least one thing it rests on is
  not the agent's own report, and unless nothing is left in `not_established`.
  If something material is unknown, the honest verdict is `CONDITIONAL`.

A self-report may now carry a verification state. That is a statement about the
record, not proof that the agent's assertion is independent; a recomputed
self-report is still a self-report for the purpose of the second rule.

Both are covered in `--selftest`, along with the invalid examples.

## Not yet modelled

The -05 draft states requirements the five record schemas do not yet represent:
the signed approval over an exact `action_digest` (REQ-2), the cumulative-bound
verification rules and status at dispatch (REQ-1), and the distinction between a
confirmed Outcome and the delivery of a result (REQ-4). They are in the draft and
tracked in [`05-changes-backlog.md`](delegation/05-changes-backlog.md).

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
party has done with a record is carried separately in `verification`.

**Schema change (2026-12-16): verification is about the record.** `attested`
was removed from the verification enum and moved to `attestation`, which carries
`by` and `method`. `unresolvable` is a verification state, and any state other
than `not_checked` requires both `by` and `method`. The prohibition on a
self-report carrying a verification state was removed: recomputing a record and
attesting to its assertion are different acts, and a recomputed self-report is
still not independent proof of the assertion. Anchoring became an explicit
member of `integrity`. The earlier single-axis enum had a value called
`externally_verifiable` that required an attestor, so a record produced by an
independent observer, attested by nobody and recomputed by nobody had no
representation.
