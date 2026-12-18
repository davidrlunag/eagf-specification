# Tom Sato's Section 4.1.1 vectors and draft-04 changes

**Status (17 December 2026):** Tom Sato's `draft-04` branch is at `199cbd9` and
has 13 vectors (01–11, 18 and 23). The independent Python implementation was
updated to that head and matches all 13. Tom answered the two implementation
questions from the EAGF review: an authority cycle is weighed against grants and
`no_originating_grant` is not; a confirmed no-effect attempt needs no amount.
The EAGF maximum-status-age consistency note remains open. Cases 12, 14 and 17
are still pending, while Tom accepted cases 13, 15 and 16 for a pull request.
Two further vectors (24 and 25) are prepared locally but are not in the branch.

## Source

| Field | Value |
| --- | --- |
| From | Tom Sato |
| To | Tania, David |
| Channel | Private email; no public archive link supplied |
| Date | 17 December 2026 (Costa Rica); branch commits dated 18 December 2026 JST |
| Branch | [`draft-04` at commit 199cbd9](https://github.com/TomSatoGH/agent-audit-refarch/commit/199cbd9b416dfd15ab6d92d5c1d203f19c8670d9) |
| Commit range | [`458092a`](https://github.com/TomSatoGH/agent-audit-refarch/commit/458092a70435b99c8214c09ad6ed6e559a6dbc02) and [`199cbd9`](https://github.com/TomSatoGH/agent-audit-refarch/commit/199cbd9b416dfd15ab6d92d5c1d203f19c8670d9) |
| Reference verifier | [`verifier/src/verify.ts`](https://github.com/TomSatoGH/agent-audit-refarch/blob/199cbd9b416dfd15ab6d92d5c1d203f19c8670d9/verifier/src/verify.ts) |

The earlier message records the cross-language result:

> Agreement on all 11 vectors, digests included, from an implementation in
> another language is exactly what the vectors were for.

It also states that cases 13, 15 and 16 match on both digest and expected
results and should be sent as a pull request, and asks that cases 12, 14 and 17
be sent against the branch.

## Tom's answers to the two open implementation questions

Tom's latest reply answers both questions and adds the corresponding changes to
the branch:

1. **Which unresolved attempts are weighed.** An authority cycle belongs with a
   missing authority record: the chain never reaches a grant, and the records do
   not say which grant it would have reached. Both are now weighed against the
   grants. `no_originating_grant` is different: the chain resolves fully and ends
   at an authority that is not a grant, so the attempt was not under any grant.
   It remains a finding in its own right and is not weighed. The text now says
   this explicitly in 4.1.1.
2. **Released attempts without an amount.** Only a counted attempt needs an
   amount. The text was already correct; the verifier now checks for a confirmed
   `no_effect` before it looks at the amount, so a released attempt with no
   amount produces no `amount_missing` finding and does not hold the grant at
   `not_evaluated`. The text now says this explicitly in 4.1.1.

The two fixes are in commit
[`458092a`](https://github.com/TomSatoGH/agent-audit-refarch/commit/458092a70435b99c8214c09ad6ed6e559a6dbc02).
A later commit,
[`199cbd9`](https://github.com/TomSatoGH/agent-audit-refarch/commit/199cbd9b416dfd15ab6d92d5c1d203f19c8670d9),
treats an established `FAILED` status like `UNVERIFIED`, reports a dispatch
under a person-approved override under that override, and adds vector 23. The
branch therefore has 13 vectors, not the 12 it had at the first review.
Tom also says the 12 vectors that existed before these changes still pass
unchanged.

## The six positions in the `-04` working copy

1. **Status obtained after dispatch.** A status check made after dispatch does
   not establish status at dispatch. The result is `not_evaluated`, with the
   finding `status_after_dispatch`. The verifier now also reports that finding
   when the status timestamp is later than dispatch.
2. **Unresolvable authority and cycles.** An attempt whose grant cannot be
   determined—because an authority record is missing or the chain loops—could
   belong to any Originating Grant. It is weighed against each grant: if
   counting it would take the grant over its bound, the result is
   `indeterminate`; if the grant stays within its bound with it counted, the
   result stays `pass`. `no_originating_grant` is different: the chain resolves
   fully but ends outside every grant, so it is a finding and is not weighed.
3. **Conflicting observed effects.** An attempt stays counted while any recorded
   observed effect shows that it had an effect. A later `no_effect` does not
   release it, and the conflict is a finding.
4. **Effect without a recorded attempt.** This is now a finding in the text and
   in the README table.
5. **Spend bound with a missing amount.** A counted attempt with no amount is a
   finding, `amount_missing`. The result is `fail` if the known amounts already
   exceed the bound; only when the known amounts are within the bound is the
   result `not_evaluated`. A confirmed no-effect attempt is not counted, so a
   missing amount on it does not matter and does not hold the grant at
   `not_evaluated`.
6. **Maximum status age.** The maximum age is declared, either in the Mandate or
   in the verifier's published policy, and a verifier's report states which
   value it applied. The report now carries a `policy` field.

Consequence for the vectors: the records and digest of vector 11 are unchanged,
but its expected result for grant `g1` moved from `pass` to `indeterminate` when
the unresolved attempt could take the grant over its bound.

## Verification

The independent Python implementation in the working area
(`tom-vectors/verify_sato_411.py`) was updated to branch head `199cbd9` and
matches all 13 vectors present there (01–11, 18 and 23), including their records
digests. It now weighs `authority_cycle` with `unresolvable_authority`, leaves
`no_originating_grant` unweighed, checks release before amount, treats an
established `failed` status as a failure, and reports a dispatch under a
person-approved override under that override.

Two additional local vectors are prepared in `tom-vectors/`:

- `24-authority-cycle-weighed.json` — a cycle is weighed against grants while a
  fully resolved chain ending outside every grant is a finding and is not
  weighed;
- `25-released-attempt-no-amount.json` — a released attempt with no amount
  produces no `amount_missing` and does not hold the grant at `not_evaluated`.

Both vectors match the independent implementation. They are not in Tom's branch
yet.

The branch contains 01–11, 18 and 23; cases 12–17 are not present.

## Resolved points

- **Rule 2 — unresolved attempts.** Resolved in commit `458092a`. An authority
  cycle is weighed with a missing authority; `no_originating_grant` is not. The
  text says so in 4.1.1.
- **Rule 5 — released attempts without an amount.** Resolved. Only a counted
  attempt needs an amount; the verifier checks `no_effect` before the amount,
  and the text says so in 4.1.1.

## Open points

- **EAGF consistency.** EAGF `-05` REQ-1 says that a status obtained earlier from
  a cache is not evidence that status was checked at dispatch. Tom's rule 6
  accepts a status within a declared maximum age. This may be a profile-policy
  choice, but the two texts should say how they relate.
- **Cases to send.** Cases 12, 14 and 17 need their expected results aligned with
  the branch rules; cases 13, 15 and 16 were accepted for a pull request. The
  JSON files are not in this repository.
- **Vectors 24 and 25.** They are prepared locally and have not been sent or
  added to the branch.

## What this establishes

- A second implementation in another language agrees with Tom's 13 vectors at
  `199cbd9`, including their records digests, and with the two prepared local
  vectors 24 and 25.
- Tom's draft now incorporates EAGF `-05` in its references and maps Cumulative
  Bound to EAGF's Cumulative Action Bound.
- Tom said he will add EAGF as a candidate in the Authority row of Appendix A of
  `draft-sato-s2a-trust-chain-00`, as a governance-requirements entry beside the
  token specifications.

## What this does not establish

- That the changes are merged or that a new draft revision has been published.
- That cases 12–17 are settled or that all open points are resolved; the EAGF
  maximum-status-age consistency question remains open.
- That vectors 24 and 25 have been submitted or accepted by Tom.
- That WIMSE, the IETF, or Tom's draft endorses EAGF as a standard. EAGF remains
  an individual Internet-Draft.

## Next checkpoints

- Send cases 13, 15 and 16 as the pull request Tom offered to merge.
- Send cases 12, 14 and 17 against the `draft-04` branch with the updated
  expected results.
- Send vectors 24 and 25 with Tania's pull request, as Tom invited.
- Follow up the maximum-status-age consistency between Tom's rule 6 and EAGF
  `-05`.
- Re-run the independent implementation after those cases and vectors are
  added.
