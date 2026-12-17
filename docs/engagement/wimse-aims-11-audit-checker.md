# WIMSE AIMS §11 audit-record checker — Xinghua Zhao

**Status (17 December 2026):** received on the WIMSE list. David Luna, the EAGF
author, replied in the thread on 17 December 2026, 06:23 UTC. The archive shows
the source message, that reply, and no editor response. The checker was built
against EAGF `-04`; the current revision is `-05`. The run was reproduced by the
project maintainer: 30/30, always-ALLOW control 2/30, byte-identical on a second
run. The checker's scope and limits are its author's; the corrections below
concern its use against the current draft.

## Source

| Field | Value |
| --- | --- |
| Person | Xinghua Zhao (the mail archive displays the sender as Steven Zhao) |
| Channel | WIMSE mailing list |
| Subject | `[WIMSE] Luna delegation semantics and AIMS Section 11: what an audit record still cannot say` |
| Date | 17 December 2026, 02:25 UTC |
| Archive | <https://mailarchive.ietf.org/arch/msg/wimse/r5sQjABtcNgK0M8dvNTZOV37COk/> |
| Message-ID-Hash | `F4RZJDNQHJVPPMZVGM4LG7CASITOCNLQ` |
| Checker | [luna_aims_uc10_check.py at commit 65eedb2](https://github.com/SynomosAI/open-review-bench/blob/65eedb26b4ae8c300e80107febf7189a44f38ae0/luna-aims-uc10-check/luna_aims_uc10_check.py) |
| EAGF reply | [David Luna, 17 December 2026](https://mailarchive.ietf.org/arch/msg/wimse/NANctw4yyURWDzSBSm1QYs6wYDA/) |
| EAGF reply Message-ID-Hash | `NJEUX6LLKPBR735BYZOTHMY7YINCDCUR` |
| Cited primary texts | EAGF `-04` and `draft-ietf-wimse-aims-01` |

The message's opening frames the gap:

> A record can name who acted and what was decided, and still leave a reader
> unable to say whether anything happened, whether the decision was still in
> force when it was used, or whose word the evidence is.

## What the message proposes

The author describes a receiver-side checker with two suites: 18 cases against
EAGF and AIMS §11, and 12 cases against the W3C Memory Interop UC-10 citation
case. It reports four bench verdicts — ALLOW, REFUSE, NOT EVALUABLE and STALE —
with reason codes such as `effect_missing`, `decision_ref_unbound`,
`self_report_only`, `authority_unbounded`, `status_stale` and
`status_unreachable`.

The audit gap it identifies is real: AIMS §11 lists minimum audit contents but
does not name a content-binding Decision reference, an evidence provenance kind,
an observed effect/outcome separate from the Decision, or the status check relied
on at time of use. The message also notes that a retry should identify the
attempt that started the tool, so a reader does not have to guess whether an
effect belongs to the first try or a retry.

The proposed AIMS §11 addition is:

> In addition to the minimum contents above, an audit record SHOULD carry: (a) a
> content-binding reference to the Decision that authorized the action, or an
> explicit statement that no Decision was required; (b) the kind of evidence for
> the action, distinguishing agent self-report, platform or runtime record, and
> externally verifiable evidence; (c) a reference to the observed effect or
> outcome, recorded separately from the decision; and (d) the status check relied
> on at time of use, with its time and source. Where any of these cannot be
> established, the record SHOULD say so with a reason that distinguishes a
> missing effect, an unbound decision reference, self-report-only evidence, stale
> status, and unreachable status, rather than implying the check was made.

The author states that this is a same-operator model run against his own
expected values, with synthetic records, and is not a conformance claim about
any implementation; the §11 text is a proposal, not current draft text.

## Verification and corrections

The EAGF reply of 17 December 2026 records these findings and offers to compare
cases after the checker is updated.

The checker reproduces the reported results. Those results are self-consistency
against the author's expected values; they are not independent implementation or
conformance evidence.

**It is built against `-04`.** The current revision is `-05` (16 December
2026). One change matters directly to the code:

- The `-04` pattern "self-report carrying an attestation" was explicitly
  corrected in `-05`. In the current [REQ-5](../delegation/draft-luna-eagf-agent-delegation-semantics-05.md),
  provenance, verification and attestation are separate axes: a self-report may
  carry a verification state; an attestation is a separate assertion with party
  and method; an attested-only record has verification state `not_checked`; and
  a stored state is defeasible. The code's `evidence_kind_conflict` refusal for
  a self-report that names an attestor (case A06) therefore encodes a rule that
  `-05` no longer contains. The residual rule is that a high-risk action whose
  evidence is only the agent's self-report is not sufficient; attestation is not
  verification.
- The third provenance kind in `-05` is `third-party record`, not
  "externally verifiable evidence". The §11 proposal's item (b) needs that
  replacement, with verification and attestation kept separate.

**Code gaps.** The following are observations for the next version of the
checker, not claims about its author's read of the draft:

- Removing `status_at_use`, `evidence_kind`, or the historical digest fields
  from `BASE_A` still returns ALLOW in `check_a`. If missing evidence is not a
  pass, those omissions need cases and findings.
- The `self_adopted_decision` rule is unconditional, while `-05` D2 conditions
  the prohibition on recording an automation identity as adopter on a profile
  that intends human adoption.
- Several reason-code branches in `check_a` are not exercised by the 18-case
  suite.

## What this establishes

- An independent researcher found the AIMS §11 gap independently and built a
  reproducible bench to discuss it.
- The gap is complementary to EAGF: passing an AIMS-shaped record does not show
  that the Evidence, Decision, Action and Outcome distinctions were preserved.
- The reason-code split, especially stale-but-reachable versus
  stale-and-unreachable status, is a useful input to the discussion.
- The retry-attempt identifier is the same occurrence-binding problem recorded as
  F1/F2 in the `-06` backlog.

## What this does not establish

- A conformance claim for EAGF, AIMS, or any implementation. The author states
  that it is a same-operator model with synthetic records.
- That WIMSE, its AIMS editors, or the IETF have adopted the proposed §11 text.
  No editor response or adoption is recorded in the thread.
- That the checker was run against `-05`. It was built against `-04` and must be
  updated before its findings can be cited against the current revision.

## Follow-ups

- Update the checker to `-05`; replace A06's self-report/attestor refusal and the
  "externally verifiable evidence" wording.
- Add missing-field cases for status-at-use, evidence kind and historical
  integrity.
- Decide whether to propose the §11 additions to the AIMS editors or keep them as
  a profile.
