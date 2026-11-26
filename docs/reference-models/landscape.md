# Reference model landscape

Informative reading note on RM-000 v2.0, Approved in the source. See the [publication manifest](../../governance/publication-manifest.md).

The landscape assigns architectural responsibilities and identifies dependencies. Its governance-domain families cover Enterprise Agent Core (RM-003), Governance Knowledge (RM-004), Capability (RM-005), Trust (RM-006), Governance Lifecycle (RM-007), and Assessment (RM-008). Enterprise Cognitive Architecture models supply shared concepts used across those domains. Each model retains the responsibility for the semantics it owns.

| Model or family | Responsibility in this edition |
| --- | --- |
| [RM-003F and RM-003C](agent-core-and-authority.md) | RM-003F integrates Agent Core. RM-003C defines the organizational Identity and Authority concern within that domain. |
| [RM-004B](governance-knowledge.md) | Describe governed Knowledge about organizational objects and their relationships. |
| [RM-006C and RM-006F](trust-and-evidence.md) | Explain how evidence and reasoning justify an organization's reliance in context and how that justification evolves. |
| [RM-008D, RM-008E, and RM-008F](../assessment/evidence-and-judgment.md) | Describe assessment-specific evidence use and the path from criteria and findings to judgment. |
| RM-016, RM-017, RM-018, RM-019, RM-020 | Own canonical Decision, Evidence, Outcome, Action, and Claim semantics, respectively. RM-000 places these models in the Enterprise Cognitive Architecture extension layer, outside the frozen RM-015 core. Their source files are outside this edition. |

A handoff can involve all these responsibilities. An agent record can identify the recipient and its owner. An organizational Decision can supply the basis for delegated Authority. Evidence can support a Claim about what occurred. Assessment uses that Evidence to reach a bounded Judgment. Trust can change as evidence and context change. The landscape explains why one model cannot establish the other models' conclusions simply by referencing their inputs.

This reading note covers RM-000 §§4–16 and §§22A–28.
