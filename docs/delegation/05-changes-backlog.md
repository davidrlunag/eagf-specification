# Backlog for `-05`

Changes accumulated after `-04` was published, with provenance. Every item came
from someone outside except the last, and each is dated by the conversation it
came from.

The purpose of this file is that a change documented only in a mail thread is a
change that will be lost. `-05`'s "Changes since -04" appendix should be
generated from this list, not reconstructed from memory.

**Freeze note:** external notes cite the conformance package at `514b560` and the
carrier pickup fixture at `ffa42d8`.  Those commits are unchanged.  The `-05`
conformance changes are being prepared on `main`.

**Status (2026-12-16):** `draft-luna-eagf-agent-delegation-semantics-05.md`
implements the decided changes below and was published as
`draft-luna-eagf-agent-delegation-semantics-05` on 16 December 2026.  E6
(separate verification statement) and the unresolved-dependency question are not
taken into this revision.  The package implements E1–E3, separate attestation,
anchoring and the defeasibility vector; D1–D3, the cumulative-bound verifier and
the result-delivery clauses are specified in the draft but not yet modelled in
the five record schemas.

---

## REQ-2 — Decision Reference

### D1. A Decision must reach the material revision that was consumed  · Andrii Akhtanin

**Gap.** REQ-2 binds an Action to its Decision. It does not bind the Decision to
the revision of the material that the receiving task actually consumed. Where a
Decision constrains identity, provenance or revision, the binding currently stops
at the request.

**Text direction.** Where an applicable Decision constrains the identity,
provenance or revision of material, the binding MUST reach the input actually
consumed, not the request for it. Where the applicable decision is unavailable,
the record MUST state that rather than imply the check happened.

**Source.** agentproto thread; the Radik worked example with two independent
decision owners and two retained revisions.

### D2. A Decision adopted by an automation identity  · Kayode Oluwole Elekula

**Gap.** REQ-2 requires an authorized Subject, and an automation identity is a
Subject in the record grammar. An implementation can record the adopter as a
machine identity and satisfy the requirement as written.

**Text direction.** Profiles that intend human adoption MUST say so, and the
adopter's identity kind MUST be distinguishable from an automation identity.
Assessors SHOULD sample adopting identities, not only their presence.

**Source.** agentproto thread, security considerations review.

### D3. A digest of a Decision record does not establish who decided  · Christian Janbjer

**Gap.** A Decision reference that is a content digest proves the record has not
changed; it does not show who decided. If the operator or the Guardian writes the
record, the digest binds the record to itself. In our schema `adopted_by` is a
field in a platform-written record and is not evidence of adoption by the named
principal.

**Text direction.** For consequential actions the adopting person or role MUST
sign the exact request, or its `action_digest`, together with the scope and
conditions presented, with a key neither the Guardian nor the operator holds. The
Decision reference is the digest of that signed approval, and reusing it for a
different `action_digest` MUST fail. The mechanism is a profile choice: a
signature, a passkey assertion, or another proof of possession.

**Source.** OWASP ACS discussion #128, 26 November; Christian Janbjer, author of
`draft-janbjer-div` and `draft-janbjer-dewp`.

---

## REQ-5 — Evidence Kind

### E1. The verification axis is about the record, not the statement  · Brennan Zambo

**Gap.** The verification enum mixed two subjects. `attested` is a statement
about whether a party asserts the assertion is true. `recomputed`, `failed` and
`unresolvable` are statements about whether the record was checked. One field
carried both.

**Text direction.** The verification axis MUST be stated to be about the record.
`recomputed` means an independent party recomputed the record against the
commitment fixed when the work ran, and it matched. It never means the assertion
is true.

### E2. Attestation leaves the enum  · Brennan Zambo

**Gap.** An attested-only record is not a verified record. Keeping attestation as
one more value let it read as a weaker form of the same thing.

**Text direction.** Attestation is its own fact, carrying the party and the
method, recorded beside the verification state and not as one of its values. The
verification state of an attested-only record is `not_checked`.

### E3. The self-report prohibition is removed  · Brennan Zambo

**Gap.** The package currently rejects a `self_report` carrying a verification
state. That rule was written to protect HV-20 and it protects it by preventing a
fact about the record from being recorded on the record.

**Text direction.** HV-20 says a self-report is not proof of Action. It does not
require the record to be unverifiable. With E1 in place, a recomputation recorded
on a self-report says the bytes matched, which is consistent with HV-20.

**Note.** This is a *stated divergence*, not a closed gap: AER-1 and EAGF agree on
the substance and describe different subjects. Both records should say which.

### E4. A stored verification state is defeasible  · Brennan Zambo

**Gap.** The record's own state was being treated as the fact. EAGF's first
invariant is that a Claim is not Truth, and the verification field is a claim by
the producer about the record. The rule was written and not applied to our own
field.

**Text direction.** A stored verification state MUST be defeasible: a conforming
checker re-runs the named method and may report a different state, and where it
does, the checker's report governs. No composite claim about the underlying
assertion may be derived from the record-level state alone.

**Consequence.** A conformance vector is required: a record whose stored state
says `recomputed`, whose bytes fail recomputation, and a checker that must report
`failed` rather than accept the stamp.

### E5. Anchoring is separate from provenance and verification  · Christian Janbjer

**Gap.** The evidence model names who produced a record and whether it was
verified, and has an optional transparency receipt, but does not make "anchored
somewhere the operator does not control" a first-class property.

**Text direction.** For a record used to establish an effect for an auditor, the
anchoring SHOULD be explicit: where the record is held or logged, who controls
that place, and whether the operator can rewrite it. A record can come from an
independent party and still sit in a store the operator controls; an anchored
record can still be wrong. Provenance and anchoring together decide whether the
auditor has to trust the platform.

**Source.** OWASP ACS discussion #128, 26 November.

### E6. Candidate — verification is a separate, append-only statement about the record  · WIMSE list

**Gap.** The package stores `verification` inside the evidence record. A
verification can be made later, by a party other than the writer, and can change
or be contradicted without the record changing. Putting it in the record couples
the record's identity to a later assessment and invites rewriting it.

**Text direction (candidate).** A verification state is a statement about a record,
not a field of the record. It is carried in a separate statement that cites the
record by digest; the original record stays immutable and later verification is
appended. The state vocabulary describes the record only — `recomputed`, `failed`,
`unresolvable`, `not_checked` — and names the verifier, the method or profile and
the time. Provenance stays on the original record; attestation is about the
assertion, not the record, and is not a verification state. The statement makes
its negative scope explicit: what was not checked is not the same as an empty
check. Where a digest is used, the statement names the rule by which the digest
was computed; a digest over wire bytes supports citation, and cross-implementation
recomputation needs the canonicalization rule named.

**Source.** WIMSE list, 15 December 2026: Darren Wright
(`draft-wright-verdict-record-05`), Dennis Christie (ASIN-HHC); consistent with
Zambo's separate checker report and E1–E4.

---

## REQ-4 — Outcome, result delivery and evidence binding  · Ise (Kumon Shuichi)

**Gap.** REQ-4 says a successful tool invocation is not proof of business Outcome.
It does not state the converse: an effect may be confirmed by an independent
observer while the result is withheld from the model, and the absence of a
delivered result must not be read as a failed Outcome or as permission to retry.

**Text direction.**

- A confirmed effect is a fact about the world. Delivery of the result to the
  model is a separate event; either may occur without the other.
- Where policy denies delivery at the result hook, the effect may still be
  confirmed by an independent observer. The model receiving nothing is not
  evidence of failure, and is not permission to retry. A retry requires a new
  Decision on the confirmed state.
- Evidence confirming an effect MUST be bound to the operation it concerns
  (`action_digest` or `effect_id`). An authentic record for another operation
  does not confirm this one and leaves it unconfirmed, not failed.
- A timeout at the Guardian before dispatch MUST NOT be labeled "not dispatched"
  unless the runtime can establish that dispatch did not occur.
- An independently authorized status update may proceed under its own Authority
  and disclosure limits, separately from the refund.

**Source.** OWASP ACS discussion #128, 11 December; Ise (Kumon Shuichi),
independent AI researcher.

---

## Representing an unresolved dependency  · Chris D'Aloisio

**Open question, not yet a requirement.** Another working model can hold
"possible dependency, basis unknown" as an object. EAGF can hold it only as a
Claim whose basis is not established, surfaced through the reliance claim's
`not_established`. We do not publish a Claim schema.

**Decision needed.** Whether a suspected-but-unasserted dependency is (a) a
representable object, (b) a profile concern, or (c) correctly out of scope
because EAGF governs asserted Claims and not suspicions.

**Do not resolve by adding an object.** The framework's discipline is that
suspicion and fact are different things, and a record that holds a suspicion
without an asserter is close to the collapse HV-18 forbids.

---

## Erratum carried from `-04`

### X1. The BCP 14 boilerplate renders with a lost citation

**Defect.** In `-04`, section 2 renders as `BCP 14 RFC2119 [RFC8174]`: markdown
read `[RFC2119] [RFC8174]` as a reference-style link and emitted the first as
plain text. The rendered paragraph therefore differs from the canonical one.

**Fix already in the repository.** Inserting "and" between the citations keeps
both as real citations and removes the unused-reference warning. Verified at
0 errors.

**For `-05`.** State it in the changes appendix rather than silently fixing it.

---

## REQ-1 — Cumulative Bound and status at dispatch  · Tom Sato

**Gap.** `-04` REQ-1 requires that a Delegation make available any limit on how
many Actions or what aggregate effect may be taken under it, but does not say how
a verifier computes that limit: what counts, when an attempt is released, or what
starts a new total. `draft-sato-agent-accountability-refarch-03` Section 4.1.1
supplies the rules and cites `[EAGF]`.

**Text direction (agreed with Tom Sato).**

- A dispatched attempt counts against the Originating Grant from dispatch until an
  observed effect confirms it had no effect. An attempt still unconfirmed when its
  confirmation window closes continues to count.
- The total is derived by the verifier from the records. A stored or claimed total
  is checked against the recomputed one and is never relied on.
- Every Delegation and parallel sub-agent deriving from the Originating Grant
  counts against the same total.
- Automatic reissue under standing policy does not reset the total. Only a new
  Originating Grant by the Principal or its Accountable Role starts a new total.
- Exceeding the bound is a finding. Preventing the excess is enforcement and out
  of scope.
- For each dispatched attempt the record MUST state whether the status of the
  authority relied on was established at dispatch, from which source, and when.
  A cached status is not evidence that status was checked at that moment. Where
  status could not be established, a verifier reports `not_evaluated`, never pass.
- Withdrawal of the Accountable Role before dispatch is an Authorization
  Transition in its own right and MUST be recorded even when no credential
  changes.
- Cross-domain totals: the party that recorded the Originating Grant holds the
  authoritative total; other domains report dispatched attempts and observed
  effects to that party. The reports MUST themselves be verifiable records so a
  verifier can recompute the total rather than sum claims. How the reports are
  carried is left open.

**Verification.** 11 public vectors and a reference verifier at
`https://github.com/TomSatoGH/agent-audit-refarch/tree/main/verifier`. A Python
implementation of Section 4.1.1 reproduced all 11 vectors and all record digests.
That implementation was written while reading the reference verifier, so it is a
second implementation rather than an independent one.

**Open question for Tom.** Whether the Accountable Role is represented in the
record family as a separate identity from the confirming person, or only as a
property of the Decision. Tom's -03 records them separately.

---

## WIMSE AIMS — where the provenance/verification split lives  · WIMSE list

**Finding.** A reader of `draft-ietf-wimse-aims-01` (2 November 2026) reads
section 11 as follows. The minimum audit event set carries the provenance of the
action and of the decision: authenticated agent identifier; delegated subject
when present; the resource or tool being accessed; the action requested and the
authorization decision; timestamp plus a transaction or request correlation
identifier; the posture assessment or risk state that influenced the decision;
and remediation or revocation events with their cause. The record-level
requirement is that audit records be durable and tamper-evident. The set does not
carry any representation of whether the record itself was attested,
independently observed, or recomputed.

**Text direction for `-05`.** Cite AIMS section 11 for the fields that map to the
EAGF Action and Decision records. Do not imply that AIMS treats the verification
state of a record: restate the provenance/verification split as a profile or
implementation concern. Put the question to the WIMSE list for the authors to
confirm.

**Source.** Reply to the `-04` announcement on the WIMSE list, 15 December. The
reading is a reader's, not the authors'.

**List response (15 December).** Darren Wright (Sencor AI; not an AIMS author)
reads section 11 the same way and proposes a separate statement that cites the
event by digest. He adds the one hook the minimum set needs: a stable event
identifier and a content digest. Dennis Christie (ASIN-HHC) agrees, asks whether
the negative scope ("what was not checked") in a verification statement is
required or optional, and asks whether the digest pins the event as serialized on
the wire or a canonical form; he proposes an append-only verification event with
state, verifier, method, timestamp and evidence reference. Darren points to
`draft-wright-verdict-record-05`. A common state vocabulary in AIMS would keep
profiles from each inventing labels for the same distinction.

**Position for `-05`.** Leave verification out of the minimum event set; support
the single addition of a stable event identifier and digest. The negative scope
belongs in the verification statement. The digest rule must be named if the digest
is to support more than citation. The state vocabulary must keep provenance (who
wrote or observed) and attestation (about the assertion) out of the verification
states.

**Related: AIMS §10.4 operation applicability (Songbo Bu, 3 December).** The
standalone example for the receiving service keeps three cases distinct:
`ESTABLISHED` (confirmation authenticated and identifying this order),
`MISMATCH` (confirmation authenticated and identifying another order) and
`INDETERMINATE` (the required confirmation cannot be obtained). It states that
neither a mismatching nor an unavailable confirmation establishes, by itself,
that the required upstream action did not occur, and that withholding the
downstream action does not resolve the earlier payment outcome. It keeps the
applicability result, the service's authorization decision and the observed
downstream effect in separate records. That is the same boundary as REQ-4
(evidence bound to the operation; unconfirmed rather than failed) and REQ-5
(`not_established` distinct from a contradiction). It is informative and imposes
no evidence format.

---

## Related work — reasoning-layer governance  · Maureen Doyle-Spare

**Request (15 December).** Add her earlier publications to the related-work
section of the next revision: `Agentic Workflow Drift and Agentic Workflow
Subversion` (SSRN, 23 March 2026), `The Semantic Deviation Index` (SSRN, 8 April
2026), and `Agentic AI Systems Governance: A Runtime Reference Architecture for
the Reasoning Layer and the Semantic Control Plane` (Zenodo, 18 June 2026).

**Assessment.** Adjacent surface, not a requirement. Her work governs whether
the Operational Interpretation an agent resolves at runtime is authorized against
an institutional Reasoning Baseline before execution. EAGF governs delegation and
handoff of authority and the records that make it verifiable. The point of contact
is the semantic gap between permissions and organizational authority and the
pre-execution gate, not any one requirement of the draft.

**Confirmed (16 December).** She reviewed `-04` and identifies REQ-2 and REQ-6 as
the intersections. For REQ-2, sections 9 and 10 address pre-execution semantic
authorization, deterministic enforcement and decision-level governance evidence.
For REQ-6, the institutional ownership mechanics are in section 14.7: five
mechanics with named owners and defined authority pathways, traceable through the
Semantic Audit Trail. Appendix A adds the deployment ownership readiness matrix.

**Decision.** Cite the Zenodo paper in Related Work of `-05`. One bullet, no
change to a requirement, and do not cite the two SSRN papers. The Zenodo record is
All Rights Reserved; a citation needs no licence, and no text will be reproduced.

**Text direction.** One bullet citing [DOYLE-SPARE-2026] for the two
intersections (sections 9 and 10 for REQ-2; section 14.7 for REQ-6) and for the
boundary: the work governs the reasoning layer, not the delegation and handoff of
authority or the records that make it verifiable.

---

## Related work — HAIWC  · Chris D'Aloisio and Christian Davenport

**Publication (9 December).** *Human–AI Work Coordination: A framework for
accountable work across human and AI contributions*, v1.0, Zenodo,
doi:10.5281/zenodo.25011274, CC-BY-4.0. A four-page public research overview; it
proposes no runtime enforcement, credential service or access-control layer.

**Relation.** The closest external description of the same problem: what was
authorized, what someone actually relied on, and which decisions need another look
when evidence changes. Its three-way split — Acceptance, Authorized Reliance,
Actual Reliance — is not something our record family carries as three separate
records. The changing-evidence section is the same boundary as REQ-8 and the
carrier-pickup fixture: earlier versions, decision records and later corrections
stay distinguishable; the history explains what was known or cited at the time; it
does not prove that an event occurred. "A decision note can provide evidence of
that use; receipt or forwarding alone may leave it unknown."

**Text direction for `-05`.** Cite the Zenodo record in Related Work as the
research-framework account of authorized and actual reliance and of changing
evidence. Do not treat it as defining record semantics or requirements.

**Source.** Announcement on the carrier-pickup thread, 15 December.

---

## What is not going into `-05`

- No requirement beyond the above. Each addition multiplies objections.
- No maturity model, no scoring, no levels.
- No description of another party's architecture. *Hop-Scoped Governance Reference
  Binding* is Kayode Oluwole Elekula's construct, proposed for the AgentProto
  reference architecture. If `-05` cites it, it cites it as an external
  architectural construct **with attribution to its originator**, never as a
  working group artifact. Referencing does not transfer authorship, and placement
  is a separate question from origin.
- No widened scope on agents outside delegation and handoff.
- No separate verification statement format (E6).  The defeasibility property is
  stated; the statement format remains a profile matter and a candidate for a
  later revision.
- No record type for a suspected-but-unasserted dependency.  The open question
  from Chris D'Aloisio remains open; a suspicion without an asserter is close to
  the collapse HV-18 forbids.

---

## What the external parties will check

**Brennan Zambo**, on posting: the verification axis stated to be about the
record; attestation out of the enum; the self-report prohibition removed; a stored
state defeasible with the checker's report governing; and a vector where stored
says `recomputed`, bytes fail, and the checker must report `failed`.

**Chris D'Aloisio**, separately: the carrier pickup comparison, against fixture
`ffa42d8`, after `-05`.

**Tom Sato**: on posting, the cumulative-bound rules and status-at-dispatch in
`-05`, so the `[EAGF]` reference in `draft-sato-agent-accountability-refarch`
can move from `-04` to `-05`.

**Christian Janbjer and Ise (Kumon Shuichi)**, OWASP ACS discussion #128: the
signed-approval binding, anchoring as a property of evidence, and conformance
scenarios for an effect confirmed while the result is withheld.

**WIMSE list**: the AIMS section 11 question — whether the record's own
verification state is left to profiles or has a place in the minimum audit event
set.

---

## Provenance

| Source | Contribution |
|---|---|
| Brennan Zambo — AER-1, `draft-zambo-aer1-26` | E1, E2, E3, E4; the `unresolvable` state; the party rule; the corpus run |
| Andrii Akhtanin — Radiolaria | D1; wording of the AIMS §10.4 applicability table |
| Kayode Oluwole Elekula — agentproto | D2; originator of *Hop-Scoped Governance Reference Binding* |
| Chris D'Aloisio — HAIWC | the unresolved-dependency question; the cross-model fixture |
| Tom Sato — `draft-sato-agent-accountability-refarch-03` | REQ-1 cumulative-bound rules; status-at-dispatch; Accountable Role withdrawal; cross-domain totals |
| Christian Janbjer — OWASP ACS discussion #128 | D3; E5 |
| Ise (Kumon Shuichi) — OWASP ACS discussion #128 | REQ-4 outcome, result delivery and evidence binding |
| WIMSE list reviewer — `draft-ietf-wimse-aims-01` | the AIMS section 11 boundary: provenance of action and decision, not verification of the record |
| Darren Wright — `draft-wright-verdict-record-05` | E6; stable event identifier and digest; negative scope |
| Dennis Christie — ASIN-HHC | E6; append-only verification events; digest pinning |
| Songbo Bu — `draft-ietf-wimse-aims-01` §10.4 example | operation applicability: ESTABLISHED / MISMATCH / INDETERMINATE |
| Maureen Doyle-Spare — SSRN and Zenodo preprints | related-work citation (confirmed 16 December) |
| Christian Davenport and Chris D'Aloisio — HAIWC overview, `doi:10.5281/zenodo.25011274` | Related Work; Acceptance / Authorized Reliance / Actual Reliance |
| Internal | X1 |

Between them: one ran a conformance corpus against our schemas and reported
results; one is building a representation of the same scenario for comparison;
one drafted architectural text; one published a draft that cites EAGF and
supplied 11 vectors; one raised the signed-approval and anchoring questions;
one proposed the effect-versus-delivery scenarios; one read AIMS section 11 to
place the provenance/verification split.
