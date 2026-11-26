# Semantic relationship boundaries

Informative reading note on SEM-002 v1.2, Reconciled Draft. See the [publication manifest](../../governance/publication-manifest.md).

SEM-002 assigns itself responsibility for universal relationship meanings. SEM-001 owns concept identity, and SEM-003 owns constraint expression. A relationship type, an assertion that it holds in a particular case, a record of that assertion, and Evidence for it each have distinct roles.

| Relationship | What a reviewer can examine |
| --- | --- |
| `AUTHORIZES` | Identify the organizational basis and its scope. Look for separate observations when evaluating execution. |
| `DELEGATES_TO` | Identify the delegator, recipient, and bounded work or authority. Examine which qualifications apply to the recipient. |
| `ACCOUNTABLE_FOR` | Identify which subject is answerable under governance. Evaluate causal involvement separately. |
| `TRACEABLE_TO` | Check whether the target can be reached and reconstructed. Evaluate any claimed causal link on its own evidence. |

SEM-002 defaults against inferring an inverse, transitivity, or causation without explicit semantics. The Context Qualification Pattern specifies how material conditions qualify a subject for a defined purpose. SEM-002 governs the meanings of the relationships used to express that qualification. Applying a qualifier to another subject takes an explicit, justified assertion.

When reviewing a handoff, ask what context was available, which parts could be shared or reused under the applicable constraints, and which were material to the recipient’s interpretation, authorization, or risk. Check which material conditions were preserved for the recipient, whether carried directly or available through an authorized reference, and what Evidence supports that account.

The note is based on SEM-002 §§2–5 and §§7–11. See the [handoff research guide](../delegation/internet-draft.md) for the work-in-progress treatment of these distinctions.
