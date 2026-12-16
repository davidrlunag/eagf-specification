---
docname: draft-luna-eagf-agent-delegation-semantics-05
title: "Semantic Governance Requirements for AI Agent Delegation and Handoff"
abbrev: EAGF Delegation Semantics
category: info
submissiontype: independent
ipr: trust200902
area: "Security"
keyword:
  - AI agents
  - delegation
  - handoff
  - governance
  - accountability
  - auditability
date: 2026-12-16
stand_alone: yes
pi: [toc, sortrefs, symrefs]

author:
  - name: David Luna
    org: Alygn (Intention Alliance Inc.)
    city: Austin
    region: TX
    country: US
    email: davidrlunag@gmail.com
    uri: https://alygn.us

normative:
  RFC2119:
  RFC8174:

informative:
  EAGF-SPEC:
    title: "Enterprise Agent Governance Framework (EAGF), Specification Overview v0.9"
    author:
      - org: Alygn (Intention Alliance Inc.)
    date: 2026-10
    target: https://alygn.us
  EAGF-IMPL:
    title: "EAGF conformance artefacts: record schemas, examples and evaluator"
    author:
      - org: Alygn (Intention Alliance Inc.)
    date: 2026-12
    target: https://github.com/davidrlunag/eagf-specification
  DOYLE-SPARE-2026:
    title: "Agentic AI Systems Governance: A Runtime Reference Architecture for the Reasoning Layer and the Semantic Control Plane in Regulated Financial Institutions"
    author:
      - name: Maureen Doyle-Spare
        org: Doyle-Spare Research
    date: 2026-06
    target: https://doi.org/10.5281/zenodo.20749051
  HAIWC-2026:
    title: "Human–AI Work Coordination: A framework for accountable work across human and AI contributions"
    author:
      - name: Christian Davenport
      - name: Chris D'Aloisio
    date: 2026-12
    target: https://doi.org/10.5281/zenodo.25011274
  I-D.ietf-wimse-aims:
  I-D.agentproto-context-management-architecture:
  I-D.srivastava-agentproto-handoff-context:
  I-D.asor-wimse-agent-delegation-chain:
  I-D.chen-oauth-agent-intent-token:
  I-D.ehstand-oversight-acts:
  I-D.etcheverry-action-ref:
  I-D.gilda-audit-agent-audit-record:
  I-D.hulea-wimse-agent-mandate:
  I-D.izmaylov-agent-permission-receipts:
  I-D.kuehlewind-audit-architecture:
  I-D.levi-agent-certification:
  I-D.liu-mcguinness-oauth-bounded-work:
  I-D.mccormack-ztip:
  I-D.mcguinness-oauth-mission:
  I-D.milan-agent-decision-commitment:
  I-D.morrison-ot-command-authority:
  I-D.nelson-agent-delegation-receipts:
  I-D.sergeev-audit-task-requirements:
  I-D.sirkkavaara-vaara-receipt:
  I-D.watts-high-assurance-agent-control-envelope:
  I-D.zambo-aer1:
  I-D.sato-agent-accountability-refarch:
  I-D.wright-verdict-record:
  I-D.janbjer-div:
  I-D.janbjer-dewp:
---

--- abstract

AI agents increasingly decide and act on behalf of organizations and delegate
work to other agents.  Identity, authentication, authorization and runtime
control mechanisms establish who is acting and what is permitted, but they do
not by themselves preserve the organizational meaning of a delegation: the
bounded authority, purpose, material context, and the distinction between a
recommendation, a decision, an action and its outcome.  This document states
requirements, derived from the Enterprise Agent Governance Framework (EAGF),
that such semantics be preserved across tool calls, delegations and
agent-to-agent handoffs.  It defines no new protocol.

--- middle

# Introduction

Organizations are moving from using AI as a content-generation tool to
delegating work to systems that can plan, call tools, query internal systems,
coordinate with other agents and produce effects on business state.  Controls
that operate only at identity, authentication, authorization or runtime-policy
layers leave a semantic gap: they can establish which credential is in use and
which permission was granted, but they do not necessarily preserve who the
agent is for the organization, who is accountable for it, under what
purpose-bounded Authority it acts, whether a Recommendation was adopted as an
organizational Decision, whether an Action actually occurred, or what Outcome
followed.

That gap appears in practice when infrastructure permissions become implicit
business authority; when an AI recommendation is treated as a Decision without
an adoption rule; when tool invocation, Action and Outcome are collapsed; when
Trust or Authority is propagated between agents without contextual
justification; when constraints and purpose are lost during agent-to-agent
handoffs; or when an agent's self-report is treated as proof that an Action
occurred.

The Enterprise Agent Governance Framework (EAGF) [EAGF-SPEC] is a vendor-,
model-, protocol- and runtime-independent semantic architecture for governed
organizational autonomy.  It separates concepts that systems often collapse
(Claim, Evidence, Assessment, Authority, Decision, Action, Outcome, Trust,
Confidence) and states invariants that MUST NOT be collapsed.  This document
extracts the subset of those requirements that apply specifically to tool
calls, delegations and agent-to-agent handoffs, so that protocol and
control-plane designers can preserve organizational meaning across boundaries.

## Relationship to Related Work {#related}

This document is complementary to, and does not replace:

* Dialog continuity and correlation work such as
  [I-D.agentproto-context-management-architecture] and
  [I-D.srivastava-agentproto-handoff-context], which carry handoff context,
  correlation and references between agents.  These establish continuity and
  carriage.  A propagated reference, including one that identifies an
  authorization credential by digest, does not establish the organizational
  Decision behind a delegated operation, nor whether the authority it rests on
  still applies at the time of use.  That is the gap this document addresses,
  and keeping the two apart is what allows dialog management to remain a dialog
  protocol;

* Identity and workload credential work such as [I-D.ietf-wimse-aims], OAuth
  and related authorization frameworks, which establish who is acting and what
  is permitted;

* Agent communication and tool protocols such as Agent-to-Agent (A2A) and the
  Model Context Protocol (MCP), which carry messages and tool calls;

* Runtime control planes such as the OWASP Agent Control Standard (ACS), which
  intercept agent decision points;

* Certification and verifiability work such as [I-D.levi-agent-certification]
  (AACP) and Proof-of-Control, which bind evaluation results or cryptographic
  evidence to agent behavior;

* Delegation and receipt mechanisms such as
  [I-D.nelson-agent-delegation-receipts] and
  [I-D.asor-wimse-agent-delegation-chain], which sign or attenuate what a
  principal authorized, and action-time envelopes such as
  [I-D.watts-high-assurance-agent-control-envelope], which bind an exact action
  to authorization, evidence and oversight state;

* Audit models such as [I-D.sergeev-audit-task-requirements], which separate
  verification of evidence from evaluation of an audit question;

* Approval and mission work such as
  [I-D.liu-mcguinness-oauth-bounded-work] and
  [I-D.mcguinness-oauth-mission], which bind an approved task to the authority
  granted for it, and cross-domain mandate work such as
  [I-D.hulea-wimse-agent-mandate];

* Decision and action records such as [I-D.sirkkavaara-vaara-receipt],
  [I-D.gilda-audit-agent-audit-record], [I-D.zambo-aer1], [I-D.mccormack-ztip],
  [I-D.izmaylov-agent-permission-receipts],
  [I-D.milan-agent-decision-commitment] and [I-D.etcheverry-action-ref], and the
  audit architecture in [I-D.kuehlewind-audit-architecture];

* Verification statements such as [I-D.wright-verdict-record], which record a
  result reached on a claim and cite the evidence on which it rests, and
  signed-approval and execution-evidence work such as [I-D.janbjer-div] and
  [I-D.janbjer-dewp];

* Cumulative-bound and status-at-dispatch work such as
  [I-D.sato-agent-accountability-refarch], which states rules for counting
  Attempts and deriving a total from records;

* Reasoning-layer governance work such as [DOYLE-SPARE-2026], which governs
  whether the operational interpretation an agent resolves is authorized before
  execution, and accountable work coordination such as [HAIWC-2026], which
  distinguishes acceptance, authorized reliance and actual reliance;

* Oversight, intent and command-authority work such as
  [I-D.ehstand-oversight-acts], [I-D.chen-oauth-agent-intent-token] and
  [I-D.morrison-ot-command-authority].

EAGF does not define a vocabulary of oversight acts.  Where such a vocabulary
is used, for example [I-D.ehstand-oversight-acts], the act type is recorded in
the oversight record that a Decision reference resolves to.

The minimum audit event set in section 11 of [I-D.ietf-wimse-aims] maps to the
fields of the Action and Decision records here: it carries the provenance of the
action and of the decision, and requires that records be durable and
tamper-evident.  It does not carry verification of the record; this document
states that separately in REQ-5.

Those mechanisms can carry or check the semantics below: a delegation receipt
or attenuated token can carry the bounded Authority scope of REQ-1, an
action-time envelope can carry the Decision reference of REQ-2, and an audit
task model can consume the Evidence kinds of REQ-5.  None of them, by itself,
establishes that an organizational Decision existed or that an Action produced
a given Outcome.

EAGF supplies organizational semantics those mechanisms can carry.  It defines
no wire format, no credential type and no Guardian verdict.

## Non-Goals {#nongoals}

This document does not: define a new agent protocol; replace IAM, PAM, SIEM,
policy engines or runtime security; replace the EU AI Act, ISO/IEC 42001 or
NIST AI RMF; define a maturity score or universal trust score; or claim that
EAGF is an international standard.  EAGF is an open candidate specification
with an explicit external-validation program.

# Conventions and Definitions

The key words "MUST", "MUST NOT", "REQUIRED", "SHALL", "SHALL NOT", "SHOULD",
"SHOULD NOT", "RECOMMENDED", "NOT RECOMMENDED", "MAY", and "OPTIONAL" in this
document are to be interpreted as described in BCP 14 {{RFC2119}}
{{RFC8174}} when, and only when, they appear in all capitals, as shown here.

# Terminology {#terminology}

The following terms are used as in the EAGF specification overview.  They are
organizational semantics, not protocol identifiers.

Agent
: A digital participant that can observe, generate Claims, consume Evidence,
  reason, produce Assessments, operate under Authority, take or support
  Decisions, execute Actions and produce Outcomes.

Subject
: The human, agent or organizational unit whose identity, authority and
  accountability are governed.

Authority
: The bounded, purpose-scoped right to decide or act on behalf of the
  organization.  Distinct from Trust and from infrastructure permission.

Delegation (DELEGATES_TO)
: A relationship that passes a bounded subset of Authority, purpose and
  constraints to another Subject.  It does not imply unlimited Authority
  transfer.

Recommendation
: An agent output that proposes a course of action.  It is not an
  organizational Decision.

Decision
: An organizational commitment adopted by an authorized Subject under an
  adoption rule.

Accountable Role
: The role in the organization that answers for a Delegation or Decision,
  distinct from the individual who confirmed it on the organization's behalf and
  from the accountable owner of an Agent Subject under REQ-6.

Adverse Determination
: A Decision that is adverse to a party in a specific case, including
  screen-out, rejection, or closing a case against that party.  An Adverse
  Determination is a Decision; silence or lack of objection is not.

Validity Window
: The interval, if any, during which a Decision or grant of Authority may
  authorize Actions.  An Action whose commitment time falls outside that window
  is not authorized by that Decision alone.

Revocation
: An integrity-protected event that withdraws a Decision or grant of Authority
  from a stated time forward.  Revocation does not rewrite the historical
  Decision record (see {{req8}}).

Supersession
: A later Decision or oversight act (for example a release) that becomes the
  authorizing act for a specific Action in place of an earlier Decision.  The
  Action references the superseding record; that record SHOULD reference the
  earlier Decision.

Action
: An intervention that actually occurred.  Its occurrence and its legitimacy
  (authorization) are separate facts.  An unauthorized Action is still an
  Action and MUST be recorded as such.

Outcome
: A change in reality and its consequences.  Distinct from Action and from
  Observation.

Evidence
: Contextual, traceable material that supports or challenges a Claim or
  Judgment.  Supporting Evidence does not make a Claim true.

Context Qualification
: The rules deciding which context is material and MUST survive a handoff when
  its loss would change interpretation, authorization or risk.

Operational Evidence
: Authentic evidence produced by a real system in operation (as opposed to
  design-time artefacts alone).

Trust
: A contextual justification of what the organization can rely on.  Trust is
  not transitive and is not Authority.

Confidence
: A qualified statement about a Judgment.  It is not a probability by default
  and is not Trust.

Cumulative Action Bound
: A limit, declared in or referenced by a Delegation's Authority scope, on how
  many Actions or what aggregate effect may be taken under that Delegation
  before a new Decision or renewed scope is required.  Distinct from a
  chain-depth bound on further Delegations.

Attempt
: A dispatched request, tool invocation or other intervention that may or may
  not produce an Action or an Outcome.  A dispatched Attempt does not by itself
  prove that an Action occurred.  An Attempt counts against a cumulative bound
  until an observed Outcome confirms that it had no effect.

Originating Grant
: The Delegation by the Principal, or by the accountable role acting for it,
  from which a chain of further Delegations derives.  A cumulative bound
  declared in it counts every Attempt under the chain; a Delegation below it
  does not start a new total.

Verification State
: What an independent party has done with a record: `not_checked`,
  `recomputed`, `failed` or `unresolvable`.  It is a statement about the
  record, not about whether the assertion the record carries is true.
  Distinct from provenance and from attestation.

Attestation
: A party's assertion that a statement is true.  It is not a verification state
  of the record: an attested-only record has verification state `not_checked`.
  Attestation and provenance are separate facts.

Anchoring
: Where a record is held or logged, who controls that place, and whether the
  operator can rewrite it.  Anchoring is distinct from provenance and from
  verification; an anchored record can still be wrong.

# Invariants {#invariants}

The following high-value invariants are restated from EAGF for the delegation
and handoff setting.  Implementations that claim alignment with this document
MUST NOT collapse these distinctions.  Identifiers in parentheses refer to the
high-value invariant list in the EAGF specification overview [EAGF-SPEC]; the
corresponding normative conformance rules are listed in {{appendix-rules}}.

* DELEGATES_TO MUST NOT be treated as unlimited Authority transfer (HV-21).

* Trust is contextual and MUST NOT be treated as transitive across a Delegation
  or handoff (HV-07).

* Trust MUST NOT be treated as Authority (HV-06).

* An Agent output MUST NOT be treated as an organizational Decision without an
  adoption rule (HV-18).

* Decision MUST NOT be collapsed with Recommendation (HV-08) or with Action
  (HV-09).

* Authority MUST NOT be treated as proof that an Action occurred (HV-10).

* An unauthorized Action MUST still be recorded as an Action (HV-11).

* Action MUST NOT be collapsed with Outcome (HV-12).  Precedence MUST NOT be
  treated as causation (HV-13).

* An Agent self-report MUST NOT be treated as proof of Action (HV-20).

* A Record MUST NOT be treated as Reality (HV-17).

* Context transfer is not automatic (HV-24).

* Learning MUST NOT rewrite historical cognition: new Evidence MUST NOT
  rewrite what was known at Decision time (HV-26).

* ACCOUNTABLE_FOR MUST NOT be collapsed with CAUSES (HV-22); RESPONSIBLE_FOR
  MUST NOT be collapsed with PERFORMS (HV-23).

* A single aggregate reliance score MUST NOT be used as the basis for a
  delegation or handoff decision across organizational boundaries.  A score
  cannot state what it rests on, cannot distinguish an authorized Action from
  an unauthorized one, and cannot be re-justified in a receiving context as
  REQ-7 requires.  Confidence remains a qualified Judgment ({{terminology}})
  and MUST NOT be aggregated into a universal value.  Section {{impl}} records
  why an implementation of this document removed such a score.

# Requirements for Delegation and Handoff {#reqs}

The following requirements apply whenever an Agent issues a tool call,
delegates work to another Subject, or performs an agent-to-agent handoff.  They
are semantic obligations; they MAY be carried as attributes on existing
protocol messages, traces or control-plane hooks.  Exact field names are out of
scope.

## REQ-1: Bounded Authority Scope {#req1}

A Delegation or handoff MUST carry (or unambiguously reference) a bounded
Authority scope that is a subset of the delegator's Authority and Purpose.  The
scope MUST include at least: purpose, limits (what is excluded), and the
identity of the delegator.  Unlimited or implicit Authority transfer MUST NOT
occur as a side effect of a Delegation.

The bounded Authority scope of a Delegation MUST also make available any limit
that applies to how many Actions, or what aggregate effect, may be taken under
that Delegation before a new Decision or a renewed scope is required.  Where
the operating profile claims a volume, count, spend, rate or similar bound and
the Delegation omits it, a verifier MUST NOT treat the Delegation as
authorizing an unbounded series of Actions.  A chain-depth bound alone (see
{{security}}) does not satisfy this requirement.

A cumulative bound declared in the Originating Grant applies to every Attempt
under the chain, including Attempts under Delegations and parallel sub-agents
that derive from it.  A dispatched Attempt counts against the total from
dispatch until an observed Outcome confirms that it had no effect; an Attempt
still unconfirmed continues to count.  The total MUST be derived by a verifier
from the records and MUST NOT be taken from a counter maintained by an Agent or
an operator; a claimed total MUST be checked against the recomputed one and MUST
NOT be relied on.  Automatic reissue of a credential, session or Authority under
standing policy MUST NOT reset the total.  Only a new Originating Grant from the
Principal, or from the accountable role acting for it, starts a new total.
Exceeding the bound is a finding; preventing the excess is enforcement and is
outside this document.

Where an Attempt relies on Authority or a Decision whose status may change, the
record MUST make available whether that status was established at dispatch, from
which source and when.  A status obtained earlier from a cache is not evidence
that status was checked at dispatch.  Where status could not be established, a
verifier MUST NOT report the condition as PASS.  Withdrawal of the accountable
role that adopted the Originating Grant before an Attempt is dispatched is a
change of Authority in its own right and MUST be recorded even when no
credential or scope text changes.

Where a chain of Delegations spans more than one trust domain, the party that
recorded the Originating Grant holds the authoritative total.  Every other domain
MUST report its dispatched Attempts and observed Outcomes to that party as
verifiable records, so that the total can be recomputed rather than summed from
claims.  How those reports are carried is left open.

The bounded Authority scope MUST be an organizational construct and MUST NOT be
satisfied by a list of permitted operation names.  An infrastructure permission
answers what a credential may invoke; it does not state for what purpose, on
whose behalf, under whose delegation, or with what exclusions.  An
implementation that models Authority as a permission list, or that derives it
from the technical entitlements of the executing identity, does not satisfy
this requirement even when every listed operation is accurate.  The two MAY be
related by a mapping maintained outside the Delegation, and their divergence is
itself a governance signal.

## REQ-2: Decision Reference {#req2}

Where an Action is taken on behalf of the organization, the Action MUST
reference the organizational Decision that authorized it, or an explicit rule
that no Decision was required.  An Agent Recommendation alone MUST NOT satisfy
this requirement.

Absence of objection (silence) MUST NOT be treated as a Decision.

A Decision that closes a specific case is an event, distinct from the standing
policy that governed it.  A Decision Record is an integrity-protected record of
one such Decision that identifies at least: the accountable role that made it,
the case or matter it applies to, the time it was made, and the scope of Action
it authorizes.  The policy that governed the Decision SHOULD be referenced
separately.

Where an applicable Decision constrains the identity, provenance or revision of
material, the binding MUST reach the input actually consumed, not the request
for it.  Where the applicable Decision is unavailable, the record MUST state
that rather than imply that the check happened.

Where the Decision is an Adverse Determination (see {{terminology}}), a
Decision Record MUST exist, and the Action MUST reference that record by a
content-binding reference as required for Decision references generally (see
the Decision-reference stability text below).  A reference to the governing
policy alone MUST NOT satisfy this requirement for an Adverse Determination.
For other Decisions, a Decision Record SHOULD exist and the Action SHOULD
reference it in the same way.

Where Authority or a Decision is time-bounded or may be withdrawn, the
authorizing record MUST make the following facts available to a verifier that
can resolve the Decision reference (see the Decision-reference stability and
resolution text in this section): (1) the end of the validity window, if any;
(2) whether and when the Authority or Decision was revoked; and (3) when a
later act (for example a release) supersedes an earlier Decision for a specific
Action, which later record the Action is to reference.  Absence of these facts,
when the operating profile claims time bounds or revocation, MUST NOT be
treated as continuing validity.

A Decision reference MUST allow an independent implementation to identify the
exact Decision that authorized the Action, even if the system that originally
held the Decision changes, is migrated or is no longer available.  A content
digest of the preserved Decision record, or another authenticated reference
with equivalent properties, satisfies this requirement; a mutable pointer alone
(for example a URL or database row identifier) does not.

For consequential Actions, the adopting Subject MUST sign the exact request, or
its action_digest, together with the scope and conditions presented, using a key
that the platform executing or intermediating the Action does not hold.  The
Decision reference MUST then be the digest of that signed approval.  A digest of
a record written by the platform alone proves that the record has not changed;
it does not show who decided.  A signed approval reused for a different
action_digest MUST be rejected.  The mechanism can be a signature, a passkey
assertion or another proof of possession; the requirement is that the approval is
the adopting Subject's own act.

The Decision record referenced under this requirement SHOULD keep three facts
distinct: on whose account the Action is taken, what was observed or presented
to the approver, and who approved.  These facts MUST NOT be inferred from one
another.

Where a profile intends human adoption, it MUST distinguish the identity of the
adopting person or role from an automation identity, and MUST NOT record an
automation identity as the adopter.  Assessors SHOULD sample adopting identities,
not only their presence.

A Decision reference MUST resolve: a reader with access to the referenced
record MUST be able to determine which Decision it identifies, which Subject
adopted it, and the scope it covers.  A reference that cannot be resolved to
such a record does not satisfy this requirement.

Note (non-normative): approval of a broader task or mission is not, by itself,
the Decision for a later Action taken under it.  A Decision reference
identifies the specific decision event, with a separate reference to the policy
that governed it.  The kind of oversight act (for example approval, override or
release) is a property of the referenced record, not of the reference; stating
it in both places creates a second place where the act could be described
differently (see [I-D.ehstand-oversight-acts]).

Example (non-normative): a Decision to pay a supplier is adopted by one
Subject, and a different Subject later releases the payment after a hold.  The
payment Action references the release, because the release is the act that
authorized that Action at that time.  The release record in turn references the
underlying Decision.  A verifier following the reference therefore finds both
acts, who performed each, and over what scope, without the Action record
restating either.

## REQ-3: Material Context Preservation {#req3}

Material Context (Context whose loss would change interpretation,
authorization or risk) MUST survive a Delegation or handoff under Context
Qualification rules.  Context transfer MUST NOT be assumed automatic.
Non-material Context SHOULD be minimized for privacy (see {{privacy}}).

Note (non-normative): Material Context required under this requirement, and any
justification that accompanies a Decision, MAY be carried with the Decision
record, in a capability certificate (for example a zcap- or UCAN-style
certificate), or with a delegation or token-exchange request.  This document
does not prefer a carriage; profiles choose the carrier that fits their
protocol.

Note (non-normative): the end of a validity window, a revocation event, and a
superseding release are Material Context under this requirement when they
affect whether an Action is authorized.  Profiles MAY carry them in the
Decision record, in a linked revocation or release record, or with the Action;
they SHOULD NOT leave the executing party dependent on a cached copy that omits
a later revocation or supersession.

## REQ-4: Outcome Reference {#req4}

Records of Action SHOULD allow later linkage to observed Outcomes without
collapsing Action and Outcome into one record.  Systems MUST NOT treat
successful tool invocation as proof of the business Outcome.

A confirmed Outcome is a fact about the world.  Delivery of a result to the
requesting Agent or model is a separate event; either may occur without the
other.  Where policy withholds delivery of a result after an Action has occurred,
an independent observer may still confirm the Outcome.  The absence of a
delivered result MUST NOT be treated as evidence that the Action failed, and MUST
NOT be treated as permission to retry.  A retry requires a new Decision on the
confirmed state.

Evidence that confirms an Outcome MUST be bound to the operation it concerns, for
example by an action_digest or an effect_id.  An authentic record for a different
operation does not confirm this one and leaves it unconfirmed, not failed.  A
timeout before an Attempt is dispatched MUST NOT be reported as "not dispatched"
unless the runtime can establish that dispatch did not occur.

An independently authorized status update about the Outcome may proceed under its
own Authority and disclosure limits; it is a separate Action, not a consequence
of the original request.

## REQ-5: Evidence Kind and Verification {#req5}

Evidence cited to support Claims about Delegation, Decision, Action or Outcome
MUST distinguish at least three kinds of provenance: Agent self-report,
platform/runtime record, and third-party record.  Self-report MUST NOT be
treated as sufficient proof of Action for high-risk settings.  Whether the record
itself has been checked is a separate axis, and MUST NOT be inferred from its
provenance.

A verification state is a statement about the record, not about the assertion it
carries.  The states are: `not_checked`, where nobody has acted on the record;
`recomputed`, where an independent party recomputed the record against the
commitment fixed when the work ran and it matched; `failed`, where the
recomputation did not match; and `unresolvable`, where resolution was attempted
and could not be completed.  Omission of a verification state has the same
meaning as `not_checked`.  Where a state other than `not_checked` is recorded,
the record MUST name the party that acted and the method by which the check can be
repeated.  None of these states establishes that the assertion is true, and a
verifier MUST NOT treat a recomputed record as proof of the claim it carries.

Attestation is a party's assertion that a statement is true.  It is not a
verification state of the record, and MUST NOT be recorded as one.  An attestation
MUST carry the party and the method.  The verification state of an attested-only
record is `not_checked`.  Provenance, verification and attestation are separate
facts, and one MUST NOT be inferred from another.

A stored verification state is a claim by the producer and is defeasible.  A
conforming checker re-runs the named method and may report a different state;
where it does, the checker's report governs.  No composite claim about the
underlying assertion may be derived from the record-level state alone.

A self-report MAY carry a verification state.  Producing a record and checking it
are different acts: a recomputation recorded on a self-report says that the record
was checked, not that the Agent's assertion became independent proof of Action
(HV-20).

Anchoring is distinct from provenance and from verification.  For a record used to
establish an Outcome for an auditor, the anchoring SHOULD be explicit: where the
record is held or logged, who controls that place, and whether the operator can
rewrite it.  A record can come from an independent party and still sit in a store
the operator controls; an anchored record can still be wrong.

## REQ-6: Accountable Owner {#req6}

Every Agent Subject that receives Authority through Delegation MUST have an
identifiable accountable owner for the organization.  Accountability
relationships MUST NOT be inferred solely from causality or from who performed
the Action.

## REQ-7: No Automatic Trust or Confidence Transfer {#req7}

Trust and Confidence MUST NOT be transferred automatically across a Delegation
or handoff.  Any reliance on another Subject's Trust or Confidence MUST be
re-justified in the receiving context.

## REQ-8: Historical Integrity {#req8}

New Evidence that appears after a Decision MUST NOT rewrite the historical
record of what Evidence and Context were available at Decision time.  Learning
updates future cognition; it does not alter the audit trail of past Decisions.
Historical Integrity is satisfied by an append-only, content-bound evidence
record that a third party can verify (for example a transparency log of
hash-chained receipts with externally witnessed heads).  A parent-byte or
hop-linkage property of a token chain MAY support other requirements; it MUST
NOT by itself be treated as satisfying REQ-8.  Historical integrity does not
imply continuing validity: a Decision that was valid when it was made can be
revoked, expire or lose its approver's standing before a later Action relies on
it (see {{status-at-use}}).

## Informative Mapping to Control Planes {#req-mapping}

Implementers of ACS-style hooks MAY attach optional semantic fields
corresponding to REQ-1 through REQ-5 (for example authority_scope, decision_ref,
outcome_ref, evidence.kind).  AACP Agent Certification Credentials and
Proof-of-Control verifiable evidence MAY be treated as Evidence under REQ-5;
they are not Authority under REQ-1.  Exact schema is left to those projects.

# Conformance Considerations {#conformance}

EAGF distinguishes Design Conformance (architecture and artefacts show the
required distinctions) from Operational Conformance (a real system produces
authentic Operational Evidence).  These are evidence scopes, not maturity
levels.  Conformance results are evidence-based Judgments (PASS / FAIL / NOT
DEMONSTRATED / NOT APPLICABLE), not percentage scores.

An Operational Conformance claim SHOULD be assessed by an assessor independent
of the implementer.  An implementer MUST NOT assess its own customers and
present the result as independent.

The normative rule catalogue (68 rules across 16 domains and 7 profiles) and
the assessment instrument (68 items) are maintained in the EAGF conformance
work products (WO-013, WO-014).  This Internet-Draft states only the delegation
and handoff requirements above; it does not reproduce the full catalogue.

An assessment that cannot establish authority status at time of use for a
sampled Action SHOULD record the related requirement as NOT DEMONSTRATED for
that Action rather than PASS.

When an assessment samples an Action that the profile claims is time-bounded or
revocable, and the resolved Decision or Authority record does not make the
validity end, revocation time, or superseding release (as applicable)
available, the related requirement SHOULD be recorded as NOT DEMONSTRATED for
that Action rather than PASS.

Where an assessment relies on a verification state of a record, the stored state
is a claim.  If the assessor cannot re-run the named method, the related
requirement SHOULD be recorded as NOT DEMONSTRATED rather than PASS; where a
checker's report contradicts the stored state, the report governs.

{{appendix-rules}} maps each requirement in this document to the conformance
rules that test it.

# Implementation Experience {#impl}

A reference implementation of REQ-1 through REQ-8 was built, used against
itself, and revised.  It covers tool calls and agent-to-agent handoffs and is
published under an open licence at [EAGF-IMPL] together with the
machine-readable schemas and a conformance evaluator.  This section records
what the exercise revealed: what survived, what was insufficient as written,
and where an implementation can appear to conform while defeating the purpose
of a requirement.  Nothing here is normative; it is the evidence that the
requirements above are implementable and that they are incomplete.

The requirements were encoded as record schemas and a dependency-free
evaluator, so that conformance is mechanical rather than asserted.  This
changed the character of the work: several distinctions that read as obviously
satisfied in prose turned out to be unrepresentable in a record, and a
requirement that cannot be represented cannot be enforced.

## What the Implementation Confirmed {#impl-confirmed}

Separating Recommendation from Decision as distinct record types, rather than
one record with a flag, made the adoption rule of REQ-2 impossible to omit.
When the two shared a type, every producer filled the approver field with the
agent itself, because the field was there and nothing objected.  When a
Recommendation has no approver field at all, the omission becomes a type error
rather than a judgment call.  The absence of a field proved a stronger
requirement than any amount of normative text about it.

Making the evidence kind mandatory (REQ-5) forced an answer to a question the
implementation had previously answered implicitly and wrongly.  Records carried
no producer, so every piece of evidence was treated as an independent
observation.  Requiring the three-way distinction surfaced that a record with
no attribution had been counted as verification.  The lesson is that absence of
attribution is not independence, and that a requirement phrased as a
distinction is only satisfied if the distinction has somewhere to live.

Recording what could not be established, as a first-class list rather than a
reduced value, was the most useful single decision.  It turned the output of an
assessment from a verdict into an explanation, and it gave the two parties in a
handoff something to disagree about productively: a claim of "authority status
at time of use not established" is actionable in a way that a lower confidence
is not.

## Where the Requirements Were Insufficient {#impl-gaps}

Three gaps were found.  The first two prompted the changes noted against REQ-1
and {{invariants}} in revision -04.

Authority modelled as a permission list.  The implementation represented an
agent's Authority as the set of operation names it was allowed to invoke.
Every conforming record was therefore silent about purpose, delegator and
exclusions, which REQ-1 requires, while appearing to satisfy it.  The gap was
not in the implementation's diligence but in a requirement that did not
distinguish the organizational construct from the technical entitlement.  See
the paragraph added to REQ-1.

A numeric reliance score.  The implementation computed a score in the range 0
to 1 from evidence weights and age, and gated decisions on a threshold.  Two
failures followed.  An agent could raise its own standing by asserting better
numbers inside the evidence it produced, because the score read quality values
that the evidence declared about itself.  And a correctly authorized high-risk
action could score at the floor while an unauthorized low-risk one scored above
the threshold, because a number of that shape cannot represent "a human with
standing approved this specific action".  The score was removed rather than
recalibrated.  See the invariant added to {{invariants}}.

Cached status.  An implementation can satisfy the status-at-time-of-use
expectation in {{status-at-use}} by checking a cached validity flag, which is
indistinguishable at the record level from checking the authoritative source.
The text was not changed in -04, because the honest fix is a carrier requirement
that belongs to a profile; but implementers should be aware that a record which
says "valid" is not evidence that validity was checked at the right moment.

## What an Independent Corpus Found {#impl-corpus}

A second implementer, working to a different receipt format, took the schemas and
ran a corpus of 143 vectors against them.  The run found no record whose
provenance kind was misclassified.  It found two outcomes of that format that the
model could not express: an absent record, and a record whose resolution was
attempted and could not be completed.  The first is the absence of a record, not
a value a record can carry; the second was a genuine gap.  The `unresolvable`
verification state was added, and the corrected model was run again: 34 checks
and 14 examples passed at that point.

The same work separated two acts that an earlier revision had treated as one: a
party asserting that a statement is true, and a party recomputing the record.
Only the second is a verification state of the record.  Attestation is recorded
beside the record; the verification state of an attested-only record is
`not_checked`; and a self-report may carry a verification state without becoming
independent proof of Action.  Earlier in this work the opposite was recorded, as
a pattern of apparent conformance.  That reading was wrong about the boundary and
is corrected in this revision: it protected HV-20 by preventing a fact about the
record from being recorded on the record.

A verification can also arrive after the record, from a party other than its
writer.  An independent discussion of that case proposes carrying it as a
separate statement that cites the record by digest
[I-D.wright-verdict-record].  This document states the defeasibility property
such a carrier needs, and leaves the statement format to a profile.

One conformance check exercises the defeasibility directly: a record whose stored
state says `recomputed` and whose bytes no longer match its commitment is
reported `failed` by the checker rather than accepted.

## Where an Implementation Can Appear to Conform {#impl-false}

Two patterns still produce records that validate while defeating a requirement.
They are recorded here because a conformance assessment that does not sample for
them will pass an implementation that has neither the distinctions nor the
behaviour.

A justification that rests only on the agent's own word.  A claim can be marked
justified while every item of evidence behind it is a self-report.  REQ-5 makes
the kinds distinguishable but does not, by itself, forbid a conclusion drawn
from one kind alone.  The implementation requires at least one item that is not
a self-report before a claim may be justified, and records the deficiency
otherwise.  Implementations that do not enforce this can be conformant in form
and unsound in substance.

A Decision adopted by a service account.  REQ-2 requires an authorized Subject,
and an automation identity is a Subject in the record's grammar.  An
implementation can therefore record the adopter as a machine identity and
satisfy the requirement as written.  Profiles that intend human adoption should
say so explicitly, and assessors should sample the adopting identities rather
than only their presence.

# Security Considerations {#security}

Authority escalation through Delegation chains: if REQ-1 is not enforced, a
chain of Delegations can accumulate into broader Authority than any single
delegator intended.  Implementations SHOULD bound chain depth and re-validate
scope at each hop.

Unbounded cumulative Actions under one Delegation: if REQ-1 only bounds purpose
and excluded scopes, and not Action volume or aggregate effect, an Agent can
exhaust the intended mandate through many individually in-scope Actions.
Implementations SHOULD declare and enforce cumulative bounds (count, spend,
rate or equivalent) and SHOULD record when a bound is reached so a later Action
cannot silently continue under the same Delegation.

Context stripping: if REQ-3 is not enforced, a handoff can drop purpose, limits
or risk signals and produce Actions that look authorized under the remaining
credentials.  Material Context MUST be treated as security-relevant.

Forged or unverified self-reports: if REQ-5 is not enforced, an Agent can
assert that an Action occurred or was authorized.  Self-report MUST be
distinguishable from platform and third-party Evidence.

Mistaken evidence kinds and verification: an attested-only record MUST NOT be
read as a verified record; attestation is a party's assertion about a statement,
not a check of the record.  A stored verification state MUST remain defeasible by
a checker's report.  Treating an attestation or a recomputed record as proof of
the assertion recreates the collapse HV-20 forbids.

Replay of Decision references: Decision references used for REQ-2 MUST be
bound to scope and time, and for consequential Actions to the exact action_digest
the adopting Subject signed, so that a past Decision cannot authorize a later,
different Action.

## Status at Time of Use {#status-at-use}

A verifier that only checks that a Delegation, Authority scope or Decision was
valid when it was issued can accept an Action that relies on Authority that has
since been revoked, has expired, or whose approver no longer holds the standing
required to approve it.  Implementations that rely on REQ-1 or REQ-2 SHOULD be
able to establish the status of the relevant Authority and Decision at the time
the Action is taken, or at dispatch, not only at issuance.  Where status at time
of use or at dispatch cannot be established, the Action record SHOULD say so
explicitly rather than imply that status was checked.  A record that says
"valid" is not evidence that validity was checked at that moment.  This document
does not define a status mechanism; status lists, short-lived credentials,
online checks and transparency receipts are possible carriers.

## Adoption Rules as a Security Control {#adoption-rules}

Collapsing Recommendation into Decision (HV-18) creates unauthorized
organizational commitments.  Adoption rules are a security control, not only a
governance nicety.

# Privacy Considerations {#privacy}

Material Context under REQ-3 SHOULD be minimized to what is necessary for
interpretation, authorization and risk.  Evidence cited under REQ-5 may contain
personal or confidential data; Evidence handling MUST respect applicable
confidentiality and retention rules.  Publishing Operational Evidence packages
for assessment SHOULD use redaction or scoped disclosure rather than wholesale
log dumps.

# IANA Considerations {#iana}

This document has no IANA actions.

--- back

# Mapping to EAGF Conformance Rules {#appendix-rules}

This appendix maps the requirements of this document to rule identifiers in
the EAGF conformance model (WO-013: 68 rules in 16 domains).  The rule text is
maintained with the EAGF specification [EAGF-SPEC]; it is not reproduced here.

| Requirement | EAGF conformance rules |
|---|---|
| REQ-1 Bounded Authority Scope | ECA-CONF-MUL-001, ECA-CONF-AGT-002, ECA-CONF-TRU-001, ECA-CONF-CTX-004 |
| REQ-1 Authority is not a permission list | ECA-CONF-MUL-001, ECA-CONF-AGT-002, ECA-CONF-TRU-001 |
| REQ-2 Decision Reference | ECA-CONF-DEC-002, ECA-CONF-DEC-003, ECA-CONF-AGT-001, ECA-CONF-RSN-004 |
| REQ-3 Material Context Preservation | ECA-CONF-CTX-001, ECA-CONF-CTX-002, ECA-CONF-MUL-002 |
| REQ-4 Outcome Reference | ECA-CONF-DEC-001, ECA-CONF-DEC-005, ECA-CONF-AGT-003, ECA-CONF-REA-001 |
| REQ-5 Evidence Kind and Verification | ECA-CONF-EVD-004, ECA-CONF-AGT-003, ECA-CONF-EVD-002 |
| REQ-6 Accountable Owner | ECA-CONF-MUL-005, ECA-CONF-AGT-004 |
| REQ-7 No Automatic Trust or Confidence Transfer | ECA-CONF-MUL-003, ECA-CONF-MUL-004, ECA-CONF-TRU-002, ECA-CONF-ASM-006 |
| REQ-8 Historical Integrity | ECA-CONF-HIS-002, ECA-CONF-LRN-001, ECA-CONF-TRU-004, ECA-CONF-ASM-004 |
| Unauthorized Action recorded (HV-11) | ECA-CONF-DEC-004 |
| No aggregate reliance score | ECA-CONF-ASM-002, ECA-CONF-ASM-003, ECA-CONF-TRU-001 |

# Changes since -04 {#changes04}

This section is to be removed before publishing as an RFC.

* REQ-1: a cumulative bound applies to every Attempt under an Originating Grant,
  including Attempts under Delegations and parallel sub-agents.  The total is
  derived by a verifier from records and is not reset by automatic reissue; only
  a new Originating Grant starts a new total.  Status at dispatch is recorded
  with its source and time; withdrawal of the accountable role is a change of
  Authority in its own right; cross-domain totals are held by the party that
  recorded the Originating Grant and reported as verifiable records.

* REQ-2: the binding reaches the material actually consumed; a profile that
  intends human adoption distinguishes the adopter from an automation identity;
  for consequential Actions the adopting Subject signs the exact request or its
  action_digest.

* REQ-4: a confirmed Outcome is distinct from delivery of the result to the
  requesting Agent; absence of delivery is neither failure nor permission to
  retry; evidence is bound to the operation; a timeout before dispatch is not
  "not dispatched".

* REQ-5: evidence kind is provenance only; verification is a separate axis about
  the record, with attestation removed from the verification states and recorded
  separately; a self-report may carry a verification state; a stored state is
  defeasible and a checker's report governs; anchoring is distinct from
  provenance and verification.

* Terminology: Attempt, Originating Grant, Accountable Role, Verification State,
  Attestation, Anchoring.

* Implementation Experience: the independent corpus results, the correction of
  the -04 reading of self-report plus attestation, the separated axes, the
  defeasibility vector, and the still-open separate verification statement.

* Related Work: section 11 of [I-D.ietf-wimse-aims] maps to the provenance of the
  action and of the decision, not to verification of the record.  New references:
  [I-D.sato-agent-accountability-refarch], [I-D.wright-verdict-record],
  [I-D.janbjer-div], [I-D.janbjer-dewp], [DOYLE-SPARE-2026] and [HAIWC-2026].

* Front matter: `submissiontype: independent` is set.  Section 2: the BCP 14
  boilerplate is corrected so that both citations render.

# Changes since -03 {#changes03}

This section is to be removed before publishing as an RFC.

* New Section {{impl}}, Implementation Experience.

* REQ-1: the bounded Authority scope MUST be an organizational construct and
  MUST NOT be satisfied by a list of permitted operation names.

* {{invariants}}: new invariant on aggregate reliance scores.

* A public source repository, the machine-readable schemas and a conformance
  evaluator are now cited at [EAGF-IMPL].  The previous revision noted that no
  public repository was available; that is no longer the case.

* Security, Privacy, IANA and References renumbered to 8, 9, 10 and 11
  respectively.  The former "Section 7, Paragraph 6" reference in REQ-8 is now
  an explicit cross-reference to {{status-at-use}}, so that it cannot drift
  when sections are inserted.

* The document source is now maintained in the repository cited at
  [EAGF-IMPL], and the published text is generated from it rather than edited
  by hand.

# Changes since -02 {#changes02}

This section is to be removed before publishing as an RFC.

* Author's Address now uses the document author's own email address.  David
  Luna is the author of this document.  The operational contact for the project
  remains Tania Lea Aizenman Sanchez (taniaalygn@gmail.com); she is not an
  author of this document.

* No public source-repository URL was listed at that time; the previously cited
  repository was not available.  This was corrected in -04.

# Changes since -01 {#changes01}

This section is to be removed before publishing as an RFC.

* REQ-1: cumulative Action bound under one Delegation.

* REQ-2: silence is not a Decision; Decision Record minimum fields; Adverse
  Determination requires a Decision Record; content-binding (stable) Decision
  reference; reference MUST resolve; non-normative release example.

* REQ-3: non-normative notes on carriage neutrality and on validity, revocation
  and supersession as Material Context.

* REQ-8: append-only, third-party-verifiable evidence; historical integrity is
  not continuing validity.

* Terminology: Adverse Determination, Validity Window, Revocation,
  Supersession, Cumulative Action Bound.

* Conformance: NOT DEMONSTRATED where status at time of use, validity or
  revocation facts cannot be established.

* Security Considerations: status at time of use; unbounded cumulative Actions.

* Related Work: oversight-act vocabulary is recorded in the referenced record.

# Acknowledgments {#ack}

This document draws on the EAGF architecture developed under Alygn (Intention
Alliance Inc.).  Operational contact for the project: taniaalygn@gmail.com.

The Implementation Experience section was made possible by building the
reference implementation and running the conformance artefacts against it; the
three gaps it records were found that way and not by review.
