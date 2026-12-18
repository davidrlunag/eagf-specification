# Agentproto Q17: human adoption, service identity and execution evidence

**Status (17 December 2026):** a Q17 quote example was proposed on the
`agentproto` list by Andrii Akhtanin; Kayode Oluwole Elekula answered on human
adoption and authority. Later in the thread Orie asked that individual-draft
discussion leave `agentproto` and move to `agent2agent`. No Q17 thread was visible
on `agent2agent` at the time of this record.

## Source

| Message | Author | Date | Archive |
| --- | --- | --- | --- |
| Q17 proposal | Andrii Akhtanin | 17 December 2026, 10:45 UTC | <https://mailarchive.ietf.org/arch/msg/agentproto/evfO_EgcpWekxxRmxcbk489abFk/> |
| Human adoption and authority | Kayode Oluwole Elekula | 17 December 2026, 11:43 UTC | <https://mailarchive.ietf.org/arch/msg/agentproto/xDBd45nOUlAULTWS_IuNlwwpQcE/> |
| List-scope note | Orie | 17 December 2026, 14:11 UTC | <https://mailarchive.ietf.org/arch/msg/agentproto/ZuUjsshUW169ITkfXNSyUaU9qZA/> |

Orie's note closes the list discussion:

> Please do not discuss individual drafts on this mailing list. You may discuss
> them on agent2agent.

## The Q17 example

Andrii's paper exercise uses the Radik costing example: a $20 base plus two
support calls at $3 each (schedule v1) or $4 each (schedule v2) yields $26 or $28.
A pricing manager caps quote **Q17** at $25 and authorizes the service to issue
it only if it uses schedule v2. In both histories the service requests v2 and
the customer acknowledges Q17 for $25. An independent trace shows which schedule
the calculator actually applied:

- using v2 meets the condition;
- using v1 breaches it even though the final quote is $25.

Andrii proposed giving the same v2 case to two readers, withholding only the
signed Decision from one and only the trace from the other, then comparing their
findings after each missing record is revealed.

## Kayode's answer

Kayode separates the human adoption from the service that issues the quote:

- The record identifies the person who adopted the Decision separately from the
  issuing service, including the person's organizational role and the authority
  under which they acted. Identity and authority must be independently
  verifiable; a name or role alone is insufficient.
- The adopting person signs the exact request or its `action_digest` with the
  scope and conditions presented for approval: the $25 cap and the requirement
  to use schedule v2. The signing key must not be held by the platform executing
  or intermediating the Action.
- The Decision reference is the digest of that signed approval, so it identifies
  the specific approval and cannot be reused for a different request.
- Three facts remain distinct: on whose account the quote is issued, what was
  presented to the pricing manager, and who adopted the Decision.
- The service is identified separately as the executing automation identity. Its
  Action record references the Decision. Independent execution evidence
  establishes which schedule the calculator used.
- Successful issuance of the quote or the service's own identity cannot establish
  human adoption.

These points correspond to the current EAGF REQ-2 separation of Recommendation,
Decision, Action and execution evidence, but Kayode adds a stronger requirement:
the adopter's organizational role and authority must themselves be independently
verifiable, not merely named in the record or shown through control of a signing
key.

## EAGF relevance

- The example is a concrete joint REQ-2 use case: output correctness is not
  execution compliance; the trace and the signed Decision answer different
  questions.
- It also exercises the three facts in EAGF's Decision record: on whose account,
  what was presented, and who adopted.
- The service is a separate automation identity whose Action references the
  Decision.
- The independent-verification requirement for the adopter's role and authority
  is recorded as candidate **F4** in the
  [`-06` backlog](../delegation/06-changes-backlog.md).

## What this establishes

- A specific use case for the EAGF distinction between the human Decision, the
  automation service, the quote result and the execution trace.
- A contribution from Kayode Oluwole Elekula specifying what a signed record
  would need to show for a person acting as pricing manager.

## What this does not establish

- That the Q17 example is an EAGF conformance test or that any implementation was
  assessed.
- That the pricing manager's role and authority are verifiable by a mechanism
  already defined in EAGF. That mechanism remains an open question.
- That discussion on `agentproto` may continue. Orie asked for individual-draft
  discussion to stop there; `agent2agent` is the indicated venue.

## Next checkpoints

- Continue the Q17 discussion on `agent2agent` or privately, not on
  `agentproto`.
- Decide what evidence should make the pricing manager's organizational role and
  authority independently verifiable, and how it binds to the signing key and
  the time of adoption.
- If the -06 revision takes F4, use Q17 as the concrete example.
