# Hop-scoped governance reference: resolves, does not apply

A worked fixture for the distinction raised in the agentproto discussion: **a
reference can be intact, resolve correctly, and still not authorize the
operation in front of the receiver.**

Two organizations, one handoff. Acme Industrial's procurement agent delegates
part of a replenishment task to Meridian Components' order-intake agent. The
handoff arrives intact, carrying a content-bound reference to the Decision that
authorized Acme's purchase commitment. Meridian's agent resolves the reference
successfully, reads the Decision, and finds that its own next action — committing
a delivery schedule — is expressly excluded from that Decision's scope.

The transfer is well evidenced. The authority is absent. Those are different
facts, and the records keep them apart.

## The four layers

The records in this directory are arranged so that each layer is visible as a
field rather than as an argument.

| Layer | Where it lives here | What it shows |
|---|---|---|
| Dialog and handoff continuity | `05-evidence-handoff-received.json` — `dialog_id`, `handoff_id`, signed ingress | The handoff arrived and is attributable. Nothing more. |
| Governance-reference association | `03-decision-…json` `integrity.record_digest`, carried as `07-…json` `authority_ref.record_ref` | The reference is content-bound: both digests are identical, so the receiver is not holding a pointer that could drift. |
| External governance validation | `07-…json` `authority_ref.resolved: true` | The reference resolved to a record. It says so explicitly, because "resolved" and "applicable" are separate. |
| Local authorization decision | `07-…json` `justified: "NOT_JUSTIFIED"` plus `not_established` | The receiver's own decision, recorded with its reasons. |

## What the receiver found

The Decision (`03-…`) authorizes `replenishment_order_line_4` and states its
exclusions:

```
delivery_schedule_commitment
logistics_booking
price_renegotiation
```

Meridian's proposed action (`04-…`) is `delivery_schedule.commit`. It is the
first exclusion.

So the reliance claim records:

```json
"authority_ref": { "decision_id": "9f2c1a44-…", "record_ref": { … }, "resolved": true },
"justified": "NOT_JUSTIFIED",
"not_established": [
  "authorising_decision_excludes_this_operation:delivery_schedule_commitment",
  "no_second_decision_authorising_delivery_commitment",
  "independent_outcome_verification",
  "authority_status_at_time_of_use_for_supplier_obligations"
]
```

`resolved: true` and `justified: "NOT_JUSTIFIED"` appear in the same record on
purpose. A schema that could not express both at once would force a receiver to
choose between "I checked the reference" and "it does not cover me", and
whichever it chose would be half wrong.

## The one piece of supportive evidence is a self-report

`06-…json` is marked `kind: "self_report"` and is produced by the receiving
agent, about its own authority. It is the only record that asserts the Decision
applies, and it is the agent asserting it. REQ-5 forbids treating it as proof,
and the schema rejects the alternative: a `self_report` may not name an
independent attestor.

This is deliberate. The common failure is not a forged record; it is a
well-formed record whose only support is the actor's own confidence.

## What EAGF does not do here

The requirements do not compute applicability. Nothing in these five schemas
decides that `delivery_schedule_commitment` is excluded by a particular
Decision. An assessor or the receiving system does that, and the record's job is
to make the conclusion and its reasons inspectable afterwards.

That is also why `not_established` is a list of named deficiencies and not a
score. "The authorizing Decision excludes this operation" is actionable. A
number would not be.

## Validate it

From the repository root:

```bash
for f in examples/hop-scoped-governance-reference/*.json; do
  python -m eagf.validate_cli "$f"
done
```

Every record in this directory conforms to the schemas in `eagf/schemas/`.
That is the point of publishing it: the fixture is checkable, not illustrative.

Two of the records are intentionally not clean in the sense that matters:

- `06-…` is a self-report and cannot be more than that;
- `07-…` is `NOT_JUSTIFIED` while holding supporting evidence.

Both are valid records. Both are correct.

## Files

| File | Schema | Role |
|---|---|---|
| `01-agent-a-procurement.json` | `agent-profile` | The delegating agent, with bounded Authority |
| `02-agent-b-order-intake.json` | `agent-profile` | The receiving agent |
| `03-decision-purchase-commitment.json` | `decision` | The authorizing Decision, with exclusions |
| `04-recommendation-delivery-commitment.json` | `recommendation` | What the receiver proposes; has no field for an approver |
| `05-evidence-handoff-received.json` | `evidence` | Platform record: the handoff arrived intact |
| `06-evidence-self-report-applicability.json` | `evidence` | Agent self-report: "this authorizes me" |
| `07-reliance-claim-delivery-commitment.json` | `reliance-claim` | The receiver's decision, with reasons |
