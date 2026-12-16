# Changelog

## 2026-12-16
- Add the `-05` source of the delegation and handoff Internet-Draft: cumulative
  bound rules, status at dispatch, signed approval, result-delivery distinction,
  and the verification axis on the record.
- Split evidence attestation from verification, remove the self-report
  prohibition, add `unresolvable`, record anchoring explicitly, and add the
  checker that can contradict a stored verification state (`39` checks, `18`
  examples).

## Unreleased · initial research edition

- Introduces EAGF and its foundation, semantics, reference models, and assessment research through source-traceable reading notes.
- Adds navigation for revision 03 of the individual delegation and handoff Internet-Draft.
- Adds five synthetic, manually reproducible delegation cases and eight open research questions.
- Adds contribution, conduct, and security documentation, with public provenance and release inventory recorded in the [publication manifest](governance/publication-manifest.md).


## 2026-11-27
- Add the conformance artefacts: five record schemas, valid and invalid
  examples, and a dependency-free evaluator (`python -m eagf.validate_cli
  --selftest`).
