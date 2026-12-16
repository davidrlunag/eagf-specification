# Enterprise Agent Governance Framework (EAGF)

*An Open Research Initiative for Accountable, Evidence-Driven Governance of Autonomous AI Agents*

EAGF is a research framework for understanding how AI agents act on behalf of organizations. It gives researchers and implementers a vocabulary for asking who authorized an action, what limits applied, what actually happened, and what evidence supports that account. The framework is independent of AI models, vendors, runtimes, and protocols.

Enterprise agents can act through tools and hand work to other agents. A tool credential can permit an operation while the organization's authority covers only a narrower purpose, subject, time window, or set of actions. A tool response can record a request or an attempt, while an independent observation can support a claim about execution or an outcome. When these meanings are lost during a handoff, reviewers can struggle to reconstruct whether the action was authorized, whether it occurred, and who remains answerable for it.

## What the framework studies

Organizational Authority concerns the scope and conditions under which an agent may act for an organization. Technical permissions are enforced by systems such as identity providers, policy engines, and tools. An assessment needs to account for both. Delegation makes the relationship between them especially important because the receiver needs enough context to interpret the delegated work, its boundaries, and its relationship to an organizational Decision.

EAGF distinguishes a Recommendation, its adoption as a Decision, an Action, and an Outcome. It also distinguishes Claims about those events from the Evidence that supports them, and from the Judgment an evaluator reaches. Trust concerns justified reliance in a particular context. Confidence concerns an identified evaluator's appraisal for a particular purpose. Accountability identifies who is answerable under organizational governance across the handoff.

Independent assessment requires a bounded subject, explicit criteria and versions, attributable evidence, and enough traceability for another reviewer to reconstruct the reasoning and identify gaps. The included examples let readers compare manual assessments using fixed synthetic facts.

## Research architecture and reading order

| Start here | What it covers |
| --- | --- |
| [Foundations](docs/foundations/organizational-cognition.md) | Why agent governance needs durable identity, authoritative records, and a trace from observations to decisions and effects. |
| [Semantic relationships](docs/semantics/relationship-boundaries.md) | What relationship assertions can support and where inference needs independent justification. |
| [Reference model landscape](docs/reference-models/landscape.md) | How Agent Core, Governance Knowledge, Trust, and Assessment divide responsibility. |
| [Delegation and handoff](docs/delegation/internet-draft.md) | The individual Internet-Draft and a reading guide for authority, context, evidence, and accountability. |
| [Synthetic cases](examples/delegation-cases.md) | Five cases with fixed inputs, manual review criteria, and expected observations. |

The [document catalog](governance/document-status.md) explains source status and the scope of each reading note. The [publication manifest](governance/publication-manifest.md) records exact source versions, provenance, and proposed release contents. The [assessment note](docs/assessment/evidence-and-judgment.md) is a starting point for readers interested in independent review.

## Defined in source and open to research

The source includes an approved reference model landscape and approved portions of the Trust series. The foundation, relationship catalog, Agent Core, and Assessment materials in this edition draw on drafts. The reading notes are informative and preserve source IDs and status. Wire representations, cross-system interoperability, evidence sufficiency thresholds, and reliable revocation timing remain research questions in this edition. See the [open research questions](research/open-questions.md).

The [IETF Datatracker](https://datatracker.ietf.org/doc/draft-luna-eagf-agent-delegation-semantics/) records *Semantic Governance Requirements for AI Agent Delegation and Handoff* as an individual Internet-Draft. Revision 04 is the latest published version; the schemas and examples here track the working revision preparing its successor. Its presence in the Datatracker conveys no IETF endorsement or standards status. The repository presents EAGF research and makes no certification or legal compliance claims.


## Conformance artefacts

The schemas, examples and a dependency-free conformance evaluator live in
[`eagf/`](eagf/). Run them with:

    python -m eagf.validate_cli --selftest

See [docs/CONFORMANCE.md](docs/CONFORMANCE.md).


## Alygn and independent research

EAGF is an independent research initiative. David Luna is its original author and technical lead. Alygn (Intention Alliance Inc.) supports the initiative as its institutional supporter, project steward, and commercial development partner. The commercial Alygn implementation remains private. Researchers can review the models and reproduce the synthetic assessments using the material in this repository.

## Contribute

External researchers, architects, security specialists, standards contributors, and implementers can submit critiques, compare alternative models, propose interoperability scenarios, and attach reproducible tests using synthetic inputs. Start with the [contribution guide](CONTRIBUTING.md), [code of conduct](CODE_OF_CONDUCT.md), and [security reporting guidance](SECURITY.md).

## License

Creative Commons Attribution 4.0 International (CC BY 4.0) covers the original research prose and synthetic examples expressly listed in the [licensing and attribution notice](governance/licensing-proposal.md). The [LICENSE](LICENSE) contains the terms. The separately licensed Internet-Draft retains its own rights and notices at the Datatracker.
