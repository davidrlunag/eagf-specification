# Backlog for `-06`

**Status (2026-12-17):** initial candidates recorded after
`draft-luna-eagf-agent-delegation-semantics-05` was published on 16 December
2026. Updated the same day after Ise (Kumon Shuichi) published v0.5 and
corrected the attribution of cases K and L. Updated 17 December with F4 from the
agentproto Q17 thread and G1–G2 from Brennan Zambo's `-05` recheck. Updated with
F5 from Arjun Garg's issue #10 clarification. Nothing here is committed to a
revision; no `-06` date is set.

Other open items from the `-05` cycle remain in
[05-changes-backlog.md](05-changes-backlog.md). This file records candidates
raised after `-05` was published.

---

## REQ-4 — Evidence binding

### F1. A content digest does not establish an occurrence · Ise (Kumon Shuichi)

**Gap.** REQ-4 requires evidence confirming an Outcome to be bound to the
operation it concerns, "for example by an action_digest or an effect_id". A
digest of the request is content binding: it identifies what was asked, not
which occurrence. If the same content can occur twice — retries, parallel
agents, or a provider processing a second identical request — a record that
carries only the digest does not let the observer say which occurrence it
reports. The ACS `request_id`/`request_id_ref` correlate the hook request and
result inside the host; they are not a provider occurrence binding. A local
operation ID that the provider does not echo does not bind either. Nor does an
approval nonce establish an effect: DEWP §4.7 allows multiple dispatch records
for one nonce, as v0.5 M and O show.

**Text direction.** Distinguish content binding from occurrence binding in
REQ-4. Evidence confirming an Outcome MUST bind to the occurrence it concerns,
by an occurrence reference the provider can echo or that is otherwise trusted
(for example an `effect_id`/provider transaction id). A content digest MAY
additionally bind the content. An approval nonce binds an approval, not by
itself an effect. Where no occurrence can be established, the Outcome remains
unconfirmed, not failed.

**Evidence.** Ise's v0.4 case J, unchanged in v0.5: two identical requests, one
digest-only record; neither occurrence is confirmed and both retries stay held.
The example also checks that a local operation ID not echoed by the provider
cannot substitute. v0.5 N adds a provider transaction id without a trusted link
to the request, and P shows that a complete provider ledger is a separate
assumption about effect counts.

**Source.** Ise (Kumon Shuichi), v0.4 and v0.5 of
`acs-execution-outcome-example`, OWASP ACS Discussion #128, 16 December 2026:
https://github.com/iseyan/acs-execution-outcome-example/tree/v0.5

---

## REQ-2 — Decision Reference

### F2. An approval that binds only content does not identify the Decision · Ise (Kumon Shuichi) / Christian Janbjer

**Gap.** D3 requires the adopting Subject to sign the exact request, or its
`action_digest`, with scope and conditions, and says the Decision reference is
the digest of that signed approval. Two Decisions on identical request content
and scope can be signed over the same content; if the Decision reference is the
digest of that signed approval and nothing in the signed content identifies the
Decision, the references do not distinguish the two. D3 rejects reuse for a
different `action_digest` but does not require a unique Decision occurrence. It
also does not say whether an approval may cover more than one dispatch. The
K/L correction matters here: K illustrates the evidence binding in DEWP §4.7,
and L illustrates the single-use mechanism in DIV §5. DEWP §4.7 permits multiple dispatch records under one nonce, so a nonce
is not by itself a one-time dispatch guard. Single use is a profile mechanism
(DIV is one example), not a property guaranteed by DEWP evidence binding.

**Text direction.** In REQ-2/D3, require the Decision reference to identify the
exact Decision when identical requests can be approved more than once (for
example by a unique Decision identifier or nonce inside the signed approval).
Keep the question of single use separate: where a profile prohibits a second
dispatch or effect from one approval, it must state that mechanism and enforce
it atomically; where multiple dispatch records are permitted, they need separate
effect evidence (F3). A content digest does not by itself bind the Decision
occurrence.

**Evidence.** Ise's v0.4 K and L, unchanged in v0.5: K binds evidence with a
provider, nonce and digest; L consumes an approval once at the gate and rejects
reuse even with an identical digest. v0.5 M and O show that one nonce can have
multiple dispatch records, and v0.5 N shows that a provider transaction id
needs a trusted request mapping.

**Source.** Ise (Kumon Shuichi), v0.4 and v0.5, OWASP ACS Discussion #128;
Christian Janbjer, `draft-janbjer-dewp` §4.7 (evidence binding) and
`draft-janbjer-div` §5 (single use).

---

## REQ-4 — Dispatch, effect count and completeness

### F3. Dispatch records do not establish the number of effects · Ise (Kumon Shuichi)

**Gap.** An approval or nonce can map to more than one dispatch record. Two
dispatch records with the same nonce and payload do not show whether the
provider posted zero, one or two effects. A provider effect ledger can establish
at least one effect if it is partial, and an exact count if it is complete over
a closed observation window; but completeness and the window are assumptions
about the evidence, and the ledger does not show which dispatch caused which
posting. EAGF REQ-4 requires evidence of an Outcome, but it does not state how
multiple effects under one approval are counted or how a "complete" ledger is
claimed and checked.

**Text direction.** Keep approval, dispatch, effect and result delivery
separate. A profile that claims an exact effect count MUST identify the
observation window and the completeness basis of the evidence, and MUST NOT
infer the count from the number of dispatches or approval uses. A partial report
with one matching effect may establish at least one effect, not an exact count.
Where an exact count matters, the evidence should provide stable per-effect
identifiers and a trustworthy completeness claim. A dispatch conflict is a
distinct result from an unresolved effect count.

**Evidence.** Ise's v0.5 M–P. M: two sends under one nonce and same payload,
exact count unknown. N: a provider transaction id without a trusted request
mapping, unknown. O: two different payload hashes under one nonce, reported as a
dispatch conflict. P: a complete provider ledger establishes zero, one or two
refunds within the window, but not which send caused each posting; a partial
ledger leaves the exact count open. The `complete` flag is a synthetic
assumption that the example cannot verify.

**Source.** Ise (Kumon Shuichi), v0.5, OWASP ACS Discussion #128;
`draft-janbjer-dewp` §4.7.

---

## REQ-2 — Human adopter identity and authority

### F4. Human adoption needs independently verifiable role and authority · Kayode Oluwole Elekula

**Gap.** D2 distinguishes a human or role from an automation identity and
forbids recording an automation identity as the adopter. D3 requires the
adopting Subject to sign the exact request or its `action_digest` with a key the
platform does not hold. Neither requires a verifier to establish that the signer
held the stated organizational role or the authority under which the Decision was
adopted. A name or role string in the record, or a signature over the right
content, is insufficient for that fact. In the Q17 example, a pricing manager
caps a quote at $25 and requires schedule v2; the record must establish that the
person who signed was authorized to do so, separately from the service that
issued the quote.

**Text direction.** Where a profile intends human adoption, the record MUST
identify the adopter's organizational role and the authority under which they
acted, and a verifier MUST be able to establish both from evidence independent of
the platform writing the record. A signature proves control of a key; it does
not by itself establish the role. The role/authority evidence should be bound to
the adopter's identity and the time of adoption. Where either cannot be
established, the adoption is not demonstrated, not passed. The mechanism is a
profile choice: an organizational role credential, role-assignment record,
signed delegation, or equivalent.

**Evidence.** The Q17 quote exercise on the agentproto list, 17 December 2026:
Andrii Akhtanin's costing scenario and Kayode Oluwole Elekula's answer that the
human adopter is separate from the service, that the $25 cap and schedule v2
are signed scope, and that identity and authority must be independently
verifiable. Orie's list-scope note stopped individual-draft discussion on
agentproto; see the
[engagement record](../engagement/agentproto-q17-human-adoption.md).

**Source.** Kayode Oluwole Elekula, reply in the agentproto thread, 17 December
2026; Andrii Akhtanin, same thread.

---

## REQ-2 — Revisioned authorization and the governing evaluation event

### F5. Identify the evaluated authorization revision and the governing event · Arjun Garg

**Gap.** REQ-2 requires the Decision reference and separately references the
governing policy; REQ-1 requires status at dispatch. Neither requires a Decision
that depends on changing authorization to identify the *specific Authority or
Delegation revision* it reports having evaluated, nor to make the event the
governing policy selects for that evaluation unambiguous. The two can change
independently: the issuer-effective revision, the revision received by the
service, the revision available at the decision point and the revision reported
used may differ. Selecting acceptance or booking as the reference event can also
change the finding on the same evidence.

**Text direction.** Where a Decision depends on revisioned authorization, the
Decision record MUST identify, by a content-binding reference, the specific
Authority or Delegation revision it reports having evaluated, or explicitly
state that the revision cannot be established. The versioned object is the
Authority or Delegation revision relied on, not a revision of the governing
policy or of an individual approval; those are distinct objects. The governing
evaluation event (for example acceptance, booking, or another event selected by
the governing policy) MUST also be unambiguously identifiable. Where the
governing policy already identifies the event unambiguously, a versioned,
content-binding policy reference satisfies this without a duplicate field in the
Decision record. The requirement is conditional on Decisions that depend on
revisioned authorization; it does not require unconditional fields in every
Decision record. It applies in addition to, not instead of, REQ-1's
status-at-dispatch rule. "Reported evaluated" remains a claim, not proof of
application; an unknown revision or governing event is an explicit limitation,
not a pass.

**Evidence.** Arjun Garg's issue #10 and `draft-garg-audit-authorization-in-force-02`
§§3 and 7: a payment accepted under revision 1 can be booked after revision 2
takes effect, and the same evidence yields different findings depending on
whether acceptance or booking is selected. The pinned synthetic example is the
AER-1 authorization-availability demonstration, `pair1`. This complements D1
(binding to material actually consumed) without treating an authorization
revision reference as proof of application.

**Source.** Arjun Garg, issue #10, 16 December 2026, and clarification of
18 December 2026:
https://github.com/davidrlunag/eagf-specification/issues/10#issuecomment-7828166836.
David Luna's reply accepting both semantics for `-06` is
https://github.com/davidrlunag/eagf-specification/issues/10#issuecomment-7826053297.
The issue is https://github.com/davidrlunag/eagf-specification/issues/10.

---

## Implementation Experience and interoperability

### G1. Cite AER-1 as an interoperability target · Brennan Zambo

**Gap.** `-05` pins `draft-zambo-aer1-26` in the informative references and
lists the draft in Related Work among "decision and action records such as...",
but it does not present AER-1 as an interoperability target. The word
"interoperability" does not appear in the draft, and the Implementation
Experience section's corpus paragraph describes "a second implementer" without
naming AER-1. On 27–28 November 2026, in issue #1, David offered to cite AER-1
as an interoperability target in the next revision rather than only as related
work; Zambo accepted. That citation did not land in `-05`.

**Text direction.** In `-06`, add an explicit interoperability-target note for
`draft-zambo-aer1-26`, tied to the corpus mapping and the REQ-4/REQ-5/REQ-8
interaction. This is an editorial and positioning change: the five recheck
findings already match the draft and repo, and the model does not change. AER-1
remains an individual submission and a related implementation, not an EAGF
normative dependency or an IETF/WG endorsement.

**Evidence.** Zambo's 16 December 2026 recheck reports no divergence between the
`-05` text and the repository. It explicitly records that the AER-1 reference is
pinned correctly but remains in the informative Related Work list, and that the
interoperability-target citation offered on 27 November did not make `-05`.

**Source.** Brennan Zambo, issue #1 recheck, 16 December 2026:
https://github.com/davidrlunag/eagf-specification/issues/1#issuecomment-7783002834.
The original offer and acceptance are earlier comments in the same issue; the
recheck record is [zambo-aer1-05-recheck.md](../engagement/zambo-aer1-05-recheck.md).

---

### G2. Do not present an old run count as the current run in `-06` · Brennan Zambo

**Gap.** The `-05` Implementation Experience text says "34 checks and 14
examples passed at that point." That run is historical, but the sentence reads
like the current package state. At Zambo's 16 December recheck (repository head
`57d598a`) the run was 39 checks and 18 examples; at the time of this backlog
entry (head `8ffabe6`) it is 45 checks and 18 examples. The repository has moved
after both the draft text and the recheck, while `-05` is published and cannot
be changed.

**Text direction.** In `-06`, tie any implementation-experience count to the
revision, commit, or run it reports, or omit the exact count. Do not replace
34/14 with 39/18 or 45/18 as if it were final; the count changes when the
conformance package changes. The point is to make the run being reported
unambiguous, not to chase the latest number.

**Evidence.** Zambo's recheck found the draft's in-text figures were the earlier
run's and that the repo and David's post carried 39/18. The current tree reports
45/18 after later repository fixes.

**Source.** Brennan Zambo, issue #1 recheck, 16 December 2026:
https://github.com/davidrlunag/eagf-specification/issues/1#issuecomment-7783002834.
The recheck record is [zambo-aer1-05-recheck.md](../engagement/zambo-aer1-05-recheck.md).

---

## Open questions

- Should occurrence binding be required for every Outcome, or only where a
  profile can produce more than one request with the same content? The EAGF
  requirement already says "bound to the operation it concerns"; the
  clarification must not create a new exception.
- Which identifier binds which layer: a Decision/approval id or nonce, a
  dispatch/Attempt id, or an effect/provider transaction id? Which party must
  issue and echo each one?
- How is the completeness and observation window of a provider ledger evidenced
  and checked? What may a verifier conclude from a partial report?
- Should single use be a requirement in REQ-2, a profile property, or security
  guidance? Which point consumes the approval, and how is atomic consumption
  tested?
- How does a provider-issued effect id get tied back to the request when the
  request supplies no operation id? This is case N.
- What evidence should make a human adopter's organizational role and authority
  independently verifiable, and against which trust anchor? A role credential,
  an assignment record, or a signed delegation from the authority holder?
- How should that role/authority evidence bind to the signing key, the adopted
  Decision, and the time of adoption? What is the verifier's conclusion when it
  cannot be established?
- Does independent role/authority verification apply to every human-adoption
  profile, or only where the Decision is consequential?
- The five-record schema package does not yet model occurrence binding, single
  use, effect-count evidence or verification of the adopter's role and
  authority.
