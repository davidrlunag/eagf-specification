# Open questions for delegation and handoff research

The public research edition uses the [individual Internet-Draft](../docs/delegation/internet-draft.md) and [synthetic cases](../examples/delegation-cases.md) to frame the questions below. Proposed answers can identify assumptions and show cases where the model works or fails.

| Question | Suggested comparison |
| --- | --- |
| How can systems preserve authority boundaries across several delegations when one limit applies per action and another applies to the aggregate effect? | Compare two systems that interpret the same action count or aggregate limit differently, including simultaneous operations. |
| What makes an organizational Decision reference independently resolvable across organizations? | Compare versioned references, partial disclosure, and references that resolve after an organizational change. |
| Which context is material when the receiving system uses different taxonomies and policy identifiers? | Show a handoff in which one omitted qualification changes the reviewer’s interpretation. |
| How can an evaluator assess provenance and completeness while seeing only a selective disclosure of Evidence? | Compare an agent's report, a tool receipt, and an independent observation under the same criterion. |
| How should separate organizations represent accountability for one handoff? | Compare cases where the delegating organization and recipient disagree about an accountable owner. |
| Under what conditions can earlier Trust reasoning inform a new assessment of another subject? | Change the recipient, purpose, or scope individually and identify what can still be justified. |
| How should a reviewer reason about revocation when clocks disagree and the action takes effect asynchronously? | Compare records of authorization, enqueue time, execution, effect, and later revocation. |
| What minimum evidence and criteria allow two independent reviewers to reproduce an assessment? | Give both reviewers identical fixtures and criteria and record where findings diverge. |

For a critique, name the relevant document version and passage. For an interoperability scenario, include the sender and receiver's assumptions, what they exchange, and how an evaluator can distinguish the outcomes. An alternative model should identify how it maps to existing concepts and where it diverges. Attach reproducible tests with synthetic fixtures, explicit expected observations, and repeatable steps. See the [contribution guide](../CONTRIBUTING.md).
