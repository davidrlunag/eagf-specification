# WIMSE AIMS §10.4 operation-applicability example

**Status (17 December 2026; 18 December 2026 UTC):** proposed for inclusion in
`draft-ietf-wimse-aims` §10.4. Kieran Sweeney, a WIMSE contributor, supported
taking it as the Section 10.4 informative example, and David Luna supported the
revised text. Songbo Bu supplied a patch against AIMS commit `4f0abcd` for the
editors, placing the example after the opening paragraph of §10.4 and formatting
the three cases as a list. As of this date, no AIMS editor response appears in
the thread. The current published revision is `-01`; the example is not yet in a
published revision.

## Context

Andrii Akhtanin (Radiolaria) raised this case on the WIMSE list on 30 November
2026: an authenticated payment confirmation for order A does not satisfy a
receiving service's policy requiring payment for order B, even when both orders
have identical contents and price. Songbo Bu turned the case into a three-row
table for Section 10.4. Kieran Sweeney supported taking it as the informative
example, and Songbo revised the third row after David Luna's wording point.

- [Thread start, Andrii Akhtanin, 30 November 2026](https://mailarchive.ietf.org/arch/msg/wimse/9807TppnXytiXtYlj37KNYxGF2s/)
- [David Luna, 15 December 2026](https://mailarchive.ietf.org/arch/msg/wimse/DgtEz_l7yGAOyPiHwj5WSuD78Ok/)
- [Kieran Sweeney, 16 December 2026](https://mailarchive.ietf.org/arch/msg/wimse/XevUW4_qLxMvDZcTEX1JzBsrSqg/)
- [Songbo Bu and attachment, 17 December 2026](https://mailarchive.ietf.org/arch/msg/wimse/XuOduXJ6nmOSJtdmJ0fpmcbHSm0/)
- [Attachment archive](https://mailarchive.ietf.org/arch/msg/wimse/XuOduXJ6nmOSJtdmJ0fpmcbHSm0/4/)
- [Songbo Bu, patch against 4f0abcd, 18 December 2026 02:40 UTC](https://mailarchive.ietf.org/arch/msg/wimse/Ryd-TlqdcVJPuk27_6TshJISwwM/)
- [Patch attachment](https://mailarchive.ietf.org/arch/msg/wimse/Ryd-TlqdcVJPuk27_6TshJISwwM/4/)
- [AIMS commit 4f0abcd](https://github.com/ietf-wg-wimse/draft-ietf-wimse-aims/commit/4f0abcd)

## The proposed text

Reproduced from Songbo Bu's patch against `4f0abcd` of 18 December 2026 UTC.
The patch inserts the example after the opening paragraph of §10.4; an earlier
version used a table, and this patch formats the three cases as a list. The
decision-time wording and the two paragraphs that follow are unchanged.

> A restaurant service receives a request to issue a kitchen ticket for order B.
> Its local policy requires an authenticated payment confirmation for that exact
> order before it may proceed. Orders A and B can have identical contents and
> amounts and still have different authoritative identifiers.
>
> * ESTABLISHED. The confirmation is authenticated and identifies order B. The
>   payment-confirmation prerequisite is met. The service evaluates the remaining
>   authorization checks before issuing any kitchen ticket.
> * MISMATCH. The confirmation is authenticated and identifies order A. This
>   confirmation does not meet B's prerequisite. The downstream action is
>   withheld under the example policy.
> * INDETERMINATE. The required confirmation is not available at decision time.
>   The prerequisite is unestablished. The downstream action is withheld while
>   the local policy determines whether to wait for evidence or refuse the
>   request.
>
> A mismatch or unavailable confirmation leaves B's upstream payment outcome
> unestablished on this evidence alone. Withholding the kitchen ticket also
> leaves the earlier payment outcome unresolved. When the prerequisite is met,
> neither that result nor a subsequent authorization decision records that a
> kitchen ticket was issued.
>
> An audit record can identify the expected operation reference, evidence issuer
> and reference when available, the applicability result and the receiving
> service's authorization decision. An observed downstream effect belongs in a
> separate record. The example leaves the confirmation format, recovery and
> business policy to the deployment.

## Late confirmation

Songbo also checked the late-confirmation case locally. If the confirmation for
order B arrives after the first decision, that decision remains `INDETERMINATE`.
A new decision can establish the prerequisite on the later evidence; the earlier
decision is not rewritten. The patch does not change the example for this case.
The final sentence of the example still applies: satisfying the prerequisite, or
a subsequent authorization decision, does not establish that a kitchen ticket
was issued; a separate observation is required for that effect.

## What this establishes

- The property under discussion is operation-bound evidence: the receiving
  service checks the evidence against the operation it actually admitted.
- An authenticated confirmation for another operation is a mismatch, not
  evidence that the required upstream action did not occur.
- An unavailable confirmation is indeterminate: the prerequisite is
  unestablished, not refuted, and local policy may wait or refuse.
- The example keeps authorization, the local prerequisite, the upstream payment
  outcome and the observed downstream effect as separate findings.
- A late confirmation does not retroactively change the earlier decision: that
  decision remains indeterminate, while a new decision can establish the
  prerequisite on the later evidence. A separate observation is still needed
  for the kitchen ticket itself.
- David Luna's editorial point—"cannot be obtained" conflicted with a remedy
  that permits waiting; "not available at decision time" keeps the third row
  time-scoped—was accepted by Songbo and supported by Kieran.

## What this does not establish

- That the editors have accepted the example for AIMS or applied the patch
  against `4f0abcd`. The editorial decision is pending.
- That the WIMSE Working Group or the IETF has endorsed EAGF.
- That the example cites or adopts EAGF. It is an independent WIMSE
  contribution by Songbo Bu, based on Andrii Akhtanin's recorded case. EAGF's
  REQ-4 and REQ-5 describe a similar operation-applicability distinction, but the
  example does not mention EAGF.

## Next checkpoint

The editors have the patch against `4f0abcd`. If they accept the example, it
should appear in a later revision of `draft-ietf-wimse-aims`. Update this record
with the revision number and the section location.
