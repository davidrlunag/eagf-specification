# Enterprise Agent Core and organizational Authority

Informative reading note on RM-003F and RM-003C v1.0, Draft in the source. See the [publication manifest](../../governance/publication-manifest.md).

RM-003F integrates the concerns developed in RM-003A through RM-003E. They concern the Enterprise Agent, its authoritative record, its identity and Authority, organizational relationships, and Governance State. Together they let a reviewer identify a stable organizational subject across runtime or lifecycle changes.

RM-003C locates Identity and Authority within the organization. Identity situates the agent in organizational roles and responsibilities. Authority describes the powers and conditions under which it may act for the organization. Authentication verifies the technical identity presented in an interaction. Tool permissions constrain the operations that interaction can perform. An organization can grant an agent business Authority for one operation while a tool credential technically permits several.

RM-003C traces Authority to an identifiable, governed Enterprise Agent and treats inherited Authority as explicit and reviewable. It covers temporary delegation, revocation, expiration, and oversight. A handoff assessment can ask who held the Authority, what the recipient received, which limits still apply, and who remains accountable. RM-003E distinguishes Governance State from operational runtime state. A technically active agent can therefore have restricted organizational Authority.

Read the [delegation research guide](../delegation/internet-draft.md) for research scenarios across agent boundaries.
