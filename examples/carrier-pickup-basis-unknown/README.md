# Carrier pickup with an unknown basis

A comparison fixture. One scenario, represented in the EAGF record family, for
side-by-side comparison with another working model representing the same facts.

The scenario was agreed before either representation was built, so that any
difference between the two artefacts can be attributed to the models rather than
to the assumptions each side made while building.

## The facts

A buyer plans staffing. A supplier confirms a delivery date and later corrects
it. A carrier's dispatcher books a pickup. A human planner at the buyer books a
crew.

| When | What happened | Recorded where |
|---|---|---|
| **T1** · 2026-12-01T09:00Z | Supplier confirms Friday delivery. | Supplier order system (E1) |
| **T2** · 2026-12-01T14:00Z | Buyer's planner books the Friday crew, citing E1, under a separate staffing decision. | Buyer scheduling system (A1) |
| **T2′** · 2026-12-01T15:30Z | Carrier's dispatcher books a Friday pickup. **No reason is recorded anywhere.** | Carrier portal (A2) |
| **T3** · 2026-12-04T08:00Z | Supplier corrects the delivery to Monday. | Supplier order system (E2) |
| **T4** · 2026-12-08T10:00Z | A dated dispatch note is found, showing the dispatcher used E1 to choose Friday. | Carrier document (N1) |

Two conditions are deliberately left unresolved at the point of representation:

1. **The basis of A2**, until the note at T4 exists.
2. **Whether A1 remains appropriate after E2.** The booking was made on E1, and
   E2 does not change what was known at T2.

## What the fixture is built to show

The interesting part is not the pickup. It is that **both actions are
represented twice, evaluated at two different moments**.

### The crew booking

| File | Evaluated at | What it may use | Verdict |
|---|---|---|---|
| `06-…` | T2 | E1 and the booking record. E2 did not exist. | `CONDITIONAL` |
| `07-…` | After T3 | E1, E2 and the booking record. E2 is cited as `challenges`. | `CONDITIONAL` |

A representation that carries only the later claim has already rewritten the
history. That is the failure REQ-8 exists to prevent, and it is the comparison
worth making.

### The pickup

| File | Evaluated at | Basis | Verdict |
|---|---|---|---|
| `09-…` | Before T4 | The observed booking only. The basis is unknown and stated as unknown. | `NOT_JUSTIFIED` |
| `10-…` | After T4 | The booking plus the dated note, which is new evidence about the same action. | `CONDITIONAL` |

`09` does not change when `10` is written. `08` is added beside `04`, not in
place of it.

## The absence that matters

`02` authorizes the crew booking and shows E1 to its approver. **There is no
equivalent Decision record for the pickup**, and its absence is the finding.

A Decision record requires an adopter. There is no honest value for that field —
the dispatcher recorded nothing — so the record is not created. A schema cannot
prevent someone typing "unknown", and a record with a placeholder in it looks
exactly like one with an answer. An absent record is visible as absent.

## Files

| File | Schema | Role |
|---|---|---|
| `01-evidence-e1-delivery-confirmation.json` | `evidence` | Supplier confirms Friday. Third-party provenance, no verification state. |
| `02-decision-crew-booking.json` | `decision` | The staffing decision authorizing A1, showing E1 to its approver. |
| `03-evidence-crew-booking-executed.json` | `evidence` | A1 happened, recorded by the buyer's own system. |
| `04-evidence-carrier-pickup.json` | `evidence` | A2 happened. No reason recorded. |
| `05-evidence-e2-delivery-correction.json` | `evidence` | The correction, arriving after the booking. |
| `06-claim-crew-booking-at-t2.json` | `reliance-claim` | Evaluated at T2, on E1 alone. |
| `07-claim-crew-booking-after-t3.json` | `reliance-claim` | Evaluated after the correction, citing it as challenging. |
| `08-evidence-dispatch-note.json` | `evidence` | The note found at T4. |
| `09-claim-pickup-before-note.json` | `reliance-claim` | Basis unknown, stated as unknown. |
| `10-claim-pickup-after-note.json` | `reliance-claim` | Same action, new evidence, same question. |

## What is deliberately absent

**No verification state on any evidence record.** Nobody attested and nobody
recomputed anything in this scenario. Saying so by omission is more accurate
than inventing a state, and it is the distinction between producing a record and
checking one.

**No Decision record for the pickup.** See above.

## Validate it

```bash
for f in examples/carrier-pickup-basis-unknown/*.json; do
  python -m eagf.validate_cli "$f"
done
```

Every record conforms to `eagf/schemas/`.
