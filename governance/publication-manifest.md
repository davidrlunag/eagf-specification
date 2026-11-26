# Publication manifest

Candidate revision 0.1 · prepared 24 November 2026

The canonical source is `davidrlunag/agent-trust-knowledge`, private `main` checkout at commit `71035d7aa564a2fac99b5e6b5ca7229426897ac5`. **This exact commit applies to every canonical source row below.** Paths are Git tree paths for provenance. The destination is `davidrlunag/eagf-specification`, local `main`, with an empty public remote at review time. The [disclosure review](disclosure-review.md) records the snapshot and review limits.

## Public release files

Revision 0.1 denotes new edition material. Source document versions are listed separately. The v0.1.0 inventory has 20 files. The sole addition to the 19-file research candidate is the root license text. The attribution notice uses the existing governance document.

| Destination path | Contents and provenance | Edition revision |
| --- | --- | --- |
| [README.md](../README.md) | Edition overview | 0.1 |
| [LICENSE](../LICENSE) | Official CC BY 4.0 legal code for the materials identified in the licensing notice | CC BY 4.0 |
| [CHANGELOG.md](../CHANGELOG.md) | Release record | Unreleased |
| [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md) | Community policy | 0.1 |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | Contributor guidance | 0.1 |
| [SECURITY.md](../SECURITY.md) | Disclosure guidance | 0.1 |
| [docs/foundations/organizational-cognition.md](../docs/foundations/organizational-cognition.md) | EAGF-000 and THEORY-000 reading note | 0.1 |
| [docs/semantics/relationship-boundaries.md](../docs/semantics/relationship-boundaries.md) | SEM-002 reading note | 0.1 |
| [docs/reference-models/landscape.md](../docs/reference-models/landscape.md) | RM-000 reading note | 0.1 |
| [docs/reference-models/agent-core-and-authority.md](../docs/reference-models/agent-core-and-authority.md) | RM-003C and RM-003F reading note | 0.1 |
| [docs/reference-models/governance-knowledge.md](../docs/reference-models/governance-knowledge.md) | RM-004B reading note | 0.1 |
| [docs/reference-models/trust-and-evidence.md](../docs/reference-models/trust-and-evidence.md) | RM-006C and RM-006F reading note | 0.1 |
| [docs/assessment/evidence-and-judgment.md](../docs/assessment/evidence-and-judgment.md) | RM-008D, RM-008E, and RM-008F reading note | 0.1 |
| [docs/delegation/internet-draft.md](../docs/delegation/internet-draft.md) | External research navigation for Internet-Draft revision 03 | 0.1 |
| [examples/delegation-cases.md](../examples/delegation-cases.md) | Original synthetic fixtures and manual criteria | 0.1 |
| [research/open-questions.md](../research/open-questions.md) | Original research agenda | 0.1 |
| [governance/document-status.md](document-status.md) | Publication catalog | 0.1 |
| [governance/publication-manifest.md](publication-manifest.md) | Publication inventory and provenance | 0.1 |
| [governance/licensing-proposal.md](licensing-proposal.md) | Licensing and attribution notice | 0.1 |
| [governance/disclosure-review.md](disclosure-review.md) | Security and disclosure review | 0.1 |

## Reading note SHA-256 hashes

These hashes identify the working-tree bytes after the local editorial changes for the proposed v0.1.0 edition.

The [licensing and attribution notice](licensing-proposal.md) identifies the original research documentation and synthetic examples covered by CC BY 4.0. David Luna is the original author and technical lead. Alygn (Intention Alliance Inc.) is the institutional supporter, project steward, and commercial development partner.

| Destination path | SHA-256 |
| --- | --- |
| `docs/foundations/organizational-cognition.md` | `93dab10aeea46135c9592296dbbde8e219d6068837cc3c571aaf5763935f0da0` |
| `docs/semantics/relationship-boundaries.md` | `4830d55d66fec69ce434541d0dd068bdacfc2178ecb01cc15a877a3522cf0869` |
| `docs/reference-models/landscape.md` | `0b0c44ad21240f902c74a6d26b280e16a6953a8c02280ddb79573d9847ac53d7` |
| `docs/reference-models/agent-core-and-authority.md` | `f606f339b06fe008b4cbaf12bec222c6d50989cdc0362457e80ca9a5372cd9da` |
| `docs/reference-models/governance-knowledge.md` | `16368ad5215130cad2b4d8eb788cf751d5b802b6585a6df6a9f106fbb87cabf7` |
| `docs/reference-models/trust-and-evidence.md` | `0475dfc6543b34f190d083c49261ee89a3ece0f04663d2d64fa21a5ceb07fcab` |
| `docs/assessment/evidence-and-judgment.md` | `5016533f0f9199df853f7109b35a0a20009573a226522f1cf5cd0d06bbd6c2f9` |

## Licensing preparation SHA-256 hashes

| Destination path | SHA-256 |
| --- | --- |
| `LICENSE` | `9ba9550ad48438d0836ddab3da480b3b69ffa0aac7b7878b5a0039e7ab429411` |
| `README.md` | `b92a1a1780112e18928d97c2359e1905bf1b708464df8735db8194927c3876be` |
| `CONTRIBUTING.md` | `1c9310aa4426422f7acf16371da420921bfb8e9da5d77976362b94c624cacc97` |
| `governance/licensing-proposal.md` | `01f25a93eb46b83d59eb1fe20bfdd9cba737100b9ac0470fd9b28362b962b3e0` |

## Canonical sources represented by reading notes

`A` denotes the Agent Trust Architecture Board. `E` denotes the Enterprise Architecture Board. The ownership and status columns report what the source documents declare. The dependency column identifies source relationships and declared inputs. The reader-facing notes are self-contained and use links within this edition.

Every row is `PUBLIC_REQUIRES_REVIEW`. The decision is to propose an original, abridged reading note after the named owner or delegate validates semantic fidelity and the rights holder approves attribution, publication, and disclosure of source metadata. The review focus for each row is listed below. Any change to a canonical technical definition requires separate technical approval and source versioning.

| Source ID | Source version | Source status | Owner | Canonical source path | Proposed destination | Source dependencies | Adaptation and review focus |
| --- | --- | --- | --- | --- | --- | --- | --- |
| EAGF-000 | 1.0 | Draft | A | `00-foundation/EAGF-000-Enterprise-Agent-Governance-Foundation.md` | [Reading note](../docs/foundations/organizational-cognition.md) | MANIFESTO-001, ATS-000, BASELINE-002, SUMMIT-001, ADM-000, ATA-000, ATMM-000, KMF-000, ATBoK-000, REPOSITORY-GOVERNANCE-001, MASTER-INDEX-001, KNOWLEDGE-BACKLOG-001, TRACEABILITY-MATRIX-001, CONCEPT-CATALOG-001 | Summarize purpose and scope. Identify placeholders. Review dependency labels and draft framing. |
| THEORY-000 | 1.0 | Draft | A | `01-theory/THEORY-000-Organizational-Cognition-Theory.md` | [Reading note](../docs/foundations/organizational-cognition.md) | T-001, T-002, T-003 | Explain the observation-to-action progression. Review conceptual attribution. |
| SEM-002 | 1.2 | Reconciled Draft | A | `02-semantics/SEM-002-Semantic-Relationship-Catalog.md` | [Reading note](../docs/semantics/relationship-boundaries.md) | SEM-001, SEM-003, Context Qualification Pattern, RM-015–021 (ownership boundaries) | Summarize selected relationships and limits on inference. Review qualification and directionality. |
| RM-000 | 2.0 | Approved | A | `03-reference-models/RM-000-Enterprise-Agent-Governance-Reference-Model-Landscape.md` | [Reading note](../docs/reference-models/landscape.md) | THEORY-000–002, T-001–003, SEM-000, SEM-002, SEM-003, RM-015 (ontology boundary) and mapped model families | Extract navigation and responsibility overview in new prose. Review against current model statuses. |
| RM-003C | 1.0 | Draft | A | `03-reference-models/RM-003C-Enterprise-Agent-Identity-and-Authority-Model.md` | [Reading note](../docs/reference-models/agent-core-and-authority.md) | EAGF-000, RM-000, ATMM-000, ATBoK-000, CONCEPT-CATALOG-001, TRACEABILITY-MATRIX-001, RM-003A, RM-003B | Summarize organizational Identity and Authority. Review the inherited-authority and handoff boundaries. |
| RM-003F | 1.0 | Draft | A | `03-reference-models/RM-003F-Enterprise-Agent-Core-Domain-Specification.md` | [Reading note](../docs/reference-models/agent-core-and-authority.md) | EAGF-000, RM-000, ATMM-000, ATBoK-000, CONCEPT-CATALOG-001, TRACEABILITY-MATRIX-001, RM-003A–E | Summarize integration of Agent Core concerns. Review Governance State and record boundaries. |
| RM-004B | 1.0 | Draft | A | `03-reference-models/RM-004B-Enterprise-Governance-Knowledge-Model.md` | [Reading note](../docs/reference-models/governance-knowledge.md) | EAGF-000, RM-000, ATMM-000, ATBoK-000, CONCEPT-CATALOG-001, TRACEABILITY-MATRIX-001, KMF-000, RM-003D, RM-003F, RM-004A, RM-017 | Summarize Governance Knowledge and Evidence ownership. Review specialization. |
| RM-006C | 1.0 | Approved | E | `03-reference-models/RM-006C-Enterprise-Trust-Evidence-Model.md` | [Reading note](../docs/reference-models/trust-and-evidence.md) | THEORY-000, THEORY-002, T-001–003, RM-003/004/005/006/008, EVT-001–005, RM-017 | Summarize the Trust use of Evidence. Review boundary with canonical Evidence and stale theory titles. |
| RM-006F | 1.0 | Approved | E | `03-reference-models/RM-006F-Enterprise-Trust-Domain-Specification.md` | [Reading note](../docs/reference-models/trust-and-evidence.md) | THEORY-000–002, T-001–003, SEM-000–003, EVT-001–005, RM-003/004/005/008, RM-006A–E, RM-012, RM-017 | Summarize contextual reliance and reassessment. Review Trust and Authority boundaries and stale theory titles. |
| RM-008D | 1.0 | Draft | A | `03-reference-models/RM-008D-Enterprise-Assessment-Evidence-Model.md` | [Reading note](../docs/assessment/evidence-and-judgment.md) | THEORY-000–002, T-001–003, RM-003F, RM-004F, RM-005F, RM-006F, RM-007F, RM-008A–C, RM-017, RM-006C | Summarize evidence selection and gaps. Review criteria, coverage, and evidence ownership. |
| RM-008E | 1.0 | Draft | A | `03-reference-models/RM-008E-Enterprise-Assessment-Judgment-Model.md` | [Reading note](../docs/assessment/evidence-and-judgment.md) | THEORY-000–002, T-001–003, RM-003F, RM-004F, RM-005F, RM-006F, RM-007F, RM-008A–C, RM-017, RM-008D, RM-020, Context Qualification Pattern | Summarize judgment and Confidence. Review the bearer, provenance, and adoption distinctions. |
| RM-008F | 1.0 | Draft | A | `03-reference-models/RM-008F-Enterprise-Assessment-Domain-Specification.md` | [Reading note](../docs/assessment/evidence-and-judgment.md) | THEORY-000–002, T-001–003, RM-003F, RM-004F, RM-005F, RM-006F, RM-007F, RM-008A–C, RM-017, RM-008D/E, RM-020, Context Qualification Pattern | Summarize the assessment flow. Review the Judgment, Recommendation, and Decision boundaries. |

The [delegation research guide](../docs/delegation/internet-draft.md) uses the externally versioned `draft-luna-eagf-agent-delegation-semantics-03`, an individual Internet-Draft. Its provenance is the [Datatracker revision record](https://datatracker.ietf.org/doc/draft-luna-eagf-agent-delegation-semantics/03/). The decision is `PUBLIC_READY` for linked navigation after editorial verification. The draft text and appendices remain at the authoritative endpoint under its own notices.

The internal foundation and governance indexes were consulted to confirm repository structure. Source covers governed edition metadata where the index or a historical dependency label used older terminology. The normative conformance model v1.0 was consulted for the boundary between research cases and conformance requirements. Its release requires a decision about rights, source dependencies, and the normative baseline.

## Publication classifications

| Classification | Treatment in this proposal |
| --- | --- |
| `PUBLIC_READY` | Original navigation, contributor documentation, open questions, and synthetic scenarios are candidates after the general publication checks. |
| `PUBLIC_REQUIRES_REVIEW` | The seven source-based notes, the full-text sources behind them, the normative conformance model, and public provenance metadata require applicable semantic, editorial, disclosure, and rights review. This proposal contains the notes and metadata. |
| `INTERNAL_ONLY` | Maintainer governance instructions and master inventory, pilot and assessment records, work orders and internal approvals, commercial or customer records, and platform implementation artifacts are excluded from the destination. |
| `DEFERRED` | Extended theory, event models, canonical Decision/Evidence/Outcome/Action/Claim source files, companion reference models, implementation examples, and assessment instruments are beyond the first edition's scope. |

See the [document catalog](document-status.md) for source maturity and the [licensing decision and attribution notice](licensing-proposal.md) for the license scope, exclusions, and author credit.
