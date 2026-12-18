# Brennan Zambo's recheck of the `-05`

**Status (17 December 2026):** Brennan Zambo rechecked the published `-05` and
the repository at `57d598a` on 16 December 2026. He found the five agreed
verification-model items present in the text, the defeasibility vector behaving
as described, and no divergence between the draft and the repository. Two
editorial notes remain for `-06`: the draft's run counts are older than the run
he reproduced, and AER-1 is still only cited as related work rather than as an
interoperability target. No model change is requested.

## Source

| Field | Value |
| --- | --- |
| From | Brennan Zambo (`zambodotdev`) |
| Channel | GitHub issue #1, recheck comment |
| Date | 16 December 2026, 19:26 UTC |
| Comment | <https://github.com/davidrlunag/eagf-specification/issues/1#issuecomment-7783002834> |
| Draft checked | `draft-luna-eagf-agent-delegation-semantics-05` |
| Repository checked | `57d598a` |
| Recheck statement | "ran the recheck against -05, draft text and repo both." |

The issue is the interoperability-mapping thread opened on 27 November 2026.

## The five items in the text

Zambo's recheck records five findings. They match the changes agreed earlier in
the issue:

1. **Record-focused verification.** The text states that verification state is
   "a statement about the record, not about whether the assertion the record
   carries is true," and REQ-5 bars treating a recomputed record as proof of the
   claim it carries.
2. **Attestation separate.** The text says attestation is "not a verification
   state of the record, and MUST NOT be recorded as one." An attested-only
   record stays `not_checked`.
3. **Self-report.** A self-report may carry a verification state; HV-20 stands:
   a self-report MUST NOT be treated as proof of Action.
4. **Defeasible stored state.** The text says a stored verification state is "a
   claim by the producer and is defeasible," and where a conforming checker's
   recomputation differs, "the checker's report governs."
5. **Defeasibility vector.** The vector is described in the draft and named in
   the changes appendix, and behaves as described in the repository.

**Model result.** Zambo reports no divergence between the draft and the
repository: the schemas, builders and selftest implement the REQ-5 split as
agreed.

## Counts

At repository head `57d598a`, Zambo ran the selftest and counted independently:

- 39 checks run, 0 failed;
- 18 examples checked, 0 unexpected;
- 39 test functions, 10 valid examples and 8 invalid examples.

Those figures match the repository and David's announcement at that head. The
draft text still says "34 checks and 14 examples passed at that point." That
figure is historical—it describes the earlier run after `unresolvable` was
added—but it reads as if it were the current package count. `-05` is published
and was not changed.

The repository has since moved again: at the time of this record the tree is at
`8ffabe6`, with 45 checks and 18 examples. That is not part of Zambo's recheck;
it is later work in the repository.

## AER-1 citation

Zambo notes that AER-1 is pinned correctly as `draft-zambo-aer1-26` but sits in
Related Work, among "decision and action records such as...", not as an
interoperability target. The word "interoperability" does not appear in the
draft. This matters because on 27–28 November 2026, in the same issue, David
offered to cite AER-1 as an interoperability target in the next revision rather
than only as related work:

> happy to cite AER-1 as an interoperability target in the next revision rather
> than only as related work.

Zambo accepted:

> The offer to cite AER-1 as an interoperability target in the next revision
> rather than only as related work is accepted, gladly.

That citation did not make `-05`. The mapping itself is implemented; the
interoperability-target citation is still owed for `-06`.

## Follow-up

Recorded as G1 and G2 in the [`-06` backlog](../delegation/06-changes-backlog.md):

- **G1:** add the explicit AER-1 interoperability-target note in `-06`, tied to
  the corpus mapping.
- **G2:** make the implementation-experience run count identify the revision,
  commit or run it reports, instead of presenting an older count as current.

Issue #1 remains open for the interoperability-target citation. No model change
is needed.

## Limits

This is a consistency recheck by an implementer, not a Working Group or IETF
statement. AER-1 is an individual Internet-Draft, as is EAGF; neither carries
IETF adoption or endorsement. The recheck covers the five items, the
defeasibility vector and the repository snapshot at `57d598a`; it is not a
general interoperability certification.
