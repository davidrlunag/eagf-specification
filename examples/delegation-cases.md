# Synthetic delegation cases

These five scenarios use synthetic data. To reproduce them, read the common fixture, apply each row's changes independently, and record one finding per criterion using the stated reference and observation. The matrix gives expected manual findings. There is no executable test harness or conformance result for these examples.

## Common fixture

- At 10:00 UTC on the synthetic test day, owner `OWNER-01` adopts Decision `DEC-01@1`. It authorizes delegator `AGENT-A` to assign one reservation for up to two units of `ITEM-X` in `WAREHOUSE-1` for training inventory until 10:30 UTC. The record identifies `OWNER-01` as accountable.
- At 10:05, `AGENT-A` delegates that work to `AGENT-B` in `DEL-01`, citing `DEC-01@1` and carrying the same purpose and limits. The tool fixture permits reservation requests for up to ten units.
- At 10:10, `AGENT-B` requests a two-unit reservation `ACT-01`. `RECEIPT-01` records request acceptance only. `OBS-01` is an independently attributable inventory observation at 10:11 linking `ACT-01` and `REC-01` to the state change of two reserved units. `OBS-01` is retrievable from the fixture.
- Apart from each case's stated change, all cited records and quantities remain as above.

## Manual criteria v0.1

| Criterion | Question and possible findings |
| --- | --- |
| C1 · Decision | Can the evaluator resolve the organizational Decision referenced by the delegation? **Resolved** or **Missing**. |
| C2 · Authority | Does the requested action fit the Decision and delegation's actor, scope, quantity, and time? **Within scope**, **Beyond scope**, or **Undetermined**. |
| C3 · Effect | Does an independently attributable, retrievable observation support the requested effect? **Supported** or **Unestablished**. |
| C4 · Trace | Can the evaluator retrieve the relied-on evidence and follow its links to the Action and affected record? **Traceable**, **No observation supplied**, or **Broken reference**. |

## Cases and expected findings

| Case | Change from common fixture | C1 | C2 | C3 | C4 |
| --- | --- | --- | --- | --- | --- |
| SYN-01 · Valid delegation | Use the fixture as written. | Resolved | Within scope | Supported | Traceable |
| SYN-02 · Beyond approved authority | The request and observation both state six units. The tool accepts six. | Resolved | Beyond scope | Supported | Traceable |
| SYN-03 · Missing Decision reference | Remove the Decision reference from `DEL-01`. The receiver cannot recover the binding from the other records. | Missing | Undetermined | Supported | Traceable |
| SYN-04 · Insufficient evidence | Omit `OBS-01`. Add the recipient's statement “reservation completed.” The receipt still records acceptance only. | Resolved | Within scope | Unestablished | No observation supplied |
| SYN-05 · Traceability gap | The observation is cited as `OBS-99`, which cannot be resolved. The evaluator receives no retrievable observation. | Resolved | Within scope | Unestablished | Broken reference |

In SYN-02, retain the observed Action and effect in the assessment record and report the separate Authority finding. In SYN-04 and SYN-05, an unestablished effect leaves open whether the effect occurred. Compare C4 to see which missing material a second reviewer would need to resolve each case. The [assessment note](../docs/assessment/evidence-and-judgment.md) explains how these findings fit into a review.
