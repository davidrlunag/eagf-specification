# Tom Sato's Section 4.1.1 vectors and draft-04 changes

**Status (17 December 2026):** Tom Sato's `draft-04` working branch implements
the rules below. The independent Python implementation was updated to that
branch and matches all 12 vectors present there (01–11 and 18). Cases 12, 14 and
17 are still pending; Tom accepted cases 13, 15 and 16 for a pull request. Two
implementation questions and one EAGF consistency note remain from the EAGF
review.

## Source

| Field | Value |
| --- | --- |
| From | Tom Sato |
| To | Tania, David |
| Channel | Private email; no public archive link supplied |
| Date | 17 December 2026 (exact time not recorded) |
| Branch | [`draft-04` at commit 7370dd8](https://github.com/TomSatoGH/agent-audit-refarch/commit/7370dd81189b95491fe6ae78eca1511067b86c12) |
| Reference verifier | [`verifier/src/verify.ts`](https://github.com/TomSatoGH/agent-audit-refarch/blob/7370dd81189b95491fe6ae78eca1511067b86c12/verifier/src/verify.ts) |

The message records the cross-language result:

> Agreement on all 11 vectors, digests included, from an implementation in
> another language is exactly what the vectors were for.

It also states that cases 13, 15 and 16 match on both digest and expected
results and should be sent as a pull request, and asks that cases 12, 14 and 17
be sent against the branch.

## The six positions in the `-04` working copy

1. **Status obtained after dispatch.** A status check made after dispatch does
   not establish status at dispatch. The result is `not_evaluated`, with the
   finding `status_after_dispatch`. The verifier now also reports that finding
   when the status timestamp is later than dispatch.
2. **Unresolvable authority.** For each Originating Grant the unresolved attempt
   could belong to, a verifier asks whether counting it would change the
   grant's result. If counting it would take the grant over its bound, the
   result is `indeterminate`; if the grant stays within its bound with it
   counted, the result stays `pass`. The `unresolvable_authority` finding
   remains in both cases.
3. **Conflicting observed effects.** An attempt stays counted while any recorded
   observed effect shows that it had an effect. A later `no_effect` does not
   release it, and the conflict is a finding.
4. **Effect without a recorded attempt.** This is now a finding in the text and
   in the README table.
5. **Spend bound with a missing amount.** This is a finding, `amount_missing`.
   The result is `fail` if the known amounts already exceed the bound; only
   when the known amounts are within the bound is the result `not_evaluated`.
6. **Maximum status age.** The maximum age is declared, either in the Mandate or
   in the verifier's published policy, and a verifier's report states which
   value it applied. The report now carries a `policy` field.

Consequence for the vectors: the records and digest of vector 11 are unchanged,
but its expected result for grant `g1` moved from `pass` to `indeterminate` when
the unresolved attempt could take the grant over its bound.

## Verification

The independent Python implementation in the working area
(`tom-vectors/verify_sato_411.py`) was updated for the branch and now matches all
12 vectors present at commit `7370dd8` (01–11 and 18), including the changed
vector 11 and the new vector 18 (`status_at_dispatch.state == "unverified"` →
`fail` and finding `dispatched_while_unverified`). The digest comparison also
passes for all 12.

The branch contains 01–11 and 18 at this commit; cases 12–17 are not present.

## Open points

- **Rule 2 and failure kinds.** The reference verifier adds an attempt to the
  unresolved set only when the failure kind is `unresolvable_authority`;
  `no_originating_grant` and `authority_cycle` also do not resolve to an
  Originating Grant. Should those attempts also be weighed against grants?
- **Rule 5 and released attempts.** The draft says "a counted attempt carries no
  amount", but the verifier computes the weight before checking `releasedAt`.
  An attempt confirmed as `no_effect` with no amount still produces
  `amount_missing` and leaves the grant `not_evaluated`. Should a released
  attempt be excluded before the amount check?
- **EAGF consistency.** EAGF `-05` REQ-1 says that a status obtained earlier from
  a cache is not evidence that status was checked at dispatch. Tom's rule 6
  accepts a status within a declared maximum age. This may be a profile-policy
  choice, but the two texts should say how they relate.
- **Cases to send.** Cases 12, 14 and 17 need their expected results aligned with
  the branch rules; cases 13, 15 and 16 were accepted for a pull request. The
  JSON files are not in this repository.

## What this establishes

- A second implementation in another language agrees with Tom's 12 vectors,
  including their records digests.
- Tom's draft now incorporates EAGF `-05` in its references and maps Cumulative
  Bound to EAGF's Cumulative Action Bound.
- Tom said he will add EAGF as a candidate in the Authority row of Appendix A of
  `draft-sato-s2a-trust-chain-00`, as a governance-requirements entry beside the
  token specifications.

## What this does not establish

- That the changes are merged or that a new draft revision has been published.
- That cases 12–17 are settled or that the open implementation questions have
  been answered.
- That WIMSE, the IETF, or Tom's draft endorses EAGF as a standard. EAGF remains
  an individual Internet-Draft.

## Next checkpoints

- Send cases 13, 15 and 16 as the pull request Tom offered to merge.
- Send cases 12, 14 and 17 against the `draft-04` branch with the updated
  expected results.
- Re-run the independent implementation after those cases are added and after
  Tom resolves the open points.
