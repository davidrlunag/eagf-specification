# Backlog for `-05`

Changes accumulated after `-04` was published, with provenance. Every item came
from someone outside except the last, and each is dated by the conversation it
came from.

The purpose of this file is that a change documented only in a mail thread is a
change that will be lost. `-05`'s "Changes since -04" appendix should be
generated from this list, not reconstructed from memory.

**Freeze note:** the conformance package stays at `514b560` and the carrier
pickup fixture at `ffa42d8` until `-05` posts, so that external notes and
comparisons describe a model that existed rather than one in motion.

---

## REQ-2 — Decision Reference

### D1. A Decision must reach the material revision that was consumed  · Andrii Akhtakin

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

---

## What the external parties will check

**Brennan Zambo**, on posting: the verification axis stated to be about the
record; attestation out of the enum; the self-report prohibition removed; a stored
state defeasible with the checker's report governing; and a vector where stored
says `recomputed`, bytes fail, and the checker must report `failed`.

**Chris D'Aloisio**, separately: the carrier pickup comparison, against fixture
`ffa42d8`, after `-05`.

---

## Provenance

| Source | Contribution |
|---|---|
| Brennan Zambo — AER-1, `draft-zambo-aer1-26` | E1, E2, E3, E4; the `unresolvable` state; the party rule; the corpus run |
| Andrii Akhtakin — Radiolaria | D1 |
| Kayode Oluwole Elekula — agentproto | D2; originator of *Hop-Scoped Governance Reference Binding* |
| Chris D'Aloisio — HAIWC | the unresolved-dependency question; the cross-model fixture |
| Internal | X1 |

One of these four ran a conformance corpus against our schemas and reported
results; one is building a representation of the same scenario for comparison;
one drafted architectural text; one asked two questions we could not answer from
the document alone.
