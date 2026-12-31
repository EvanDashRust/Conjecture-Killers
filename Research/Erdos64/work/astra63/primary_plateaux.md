# Neighboring primary powers must usually be equal

31 December 2026 UTC. This is a two-step comparison on [the residual plain row](half_linear_prices.md#5-a-single-nearly-uninterrupted-segment). It uses the mandatory [nearest-neighbor imitation](plain_parity_images.md#4-adjacent-choices-in-reverse) and an additional test on **both ends of a translated primary pair**.

## 1. An even horizontal translation

Use the parity-frame coordinates x of [plain parity images](plain_parity_images.md) with the same hypotheses, and write \(P_i\) for the primary power at its retained sites. Thus there are \(n-o(n)\) such sites in a coordinate interval of length \(2n+o(n)\), the powers are uniformly \(o(n)\), and
\[
                      F_i=x_i+P_i,\qquad G_i=x_i-P_i
\]
are injective separately. Write \(L_i\) for the inclusive length of i's parity block, with blocks separated at the interruptions where an odd price is forced. The reference there always permits a reduction by two. We do **not** require simultaneous reductions on different pair tests.

Fix an even integer d. The shifted sets \(F+d\) and \(G+d\) differ from the respective originals on just \(o(n)\) sites, by [the three translates](power_chains.md#3-finding-the-two-maps). That part of the argument uses no fixed odd shift: \(F\cap(G+S)=F\cap(G+2S)=F\cap(G+S+2)=\varnothing\) for a sufficiently large dyadic \(S=o(n)\) above ten times the largest power and the largest block. In the last test the intervening distance exceeds a block length, so the two-unit correction is available. Counting the images gives the shift by two and hence the claimed fixed even translation.

Thus for all but \(o(n)\) sites i there are unique retained origins j,k for which
\[
                  x_j+P_j=x_i+P_i+d,\qquad
                  x_k-P_k=x_i-P_i+d.                           \tag{1}
\]
If one of \(P_j,P_k\) equals \(P_i\), its origin is \(x_i+d\), giving that equality for both powers and both origins. Otherwise they cannot both be smaller, since that would give \(x_j>x_k\) and
\[
                       x_j-x_k+P_j+P_k=2P_i .
\]
These are genuine choices on the two separate levels j,k.

In fact, except at another \(o(n)\) sites, either both powers tie or **exactly one is smaller and one larger**. To check this count the two single matching relations of (1) separately. The total number of small-to-large matches for d is the total number of large-to-small matches for \(-d\). A match at d with a tie reverses to a tie at \(-d\) and conversely, even if we count the two signs separately. Apart from \(o(n)\) missing simultaneous tests, the total number of nontie matches at d is twice its number of nontie sites, and this site count is the same for \(-d\) up to \(o(n)\). Each of d and \(-d\) has at most one downward match per nontie site, so both are at equality up to \(o(n)\).

## 2. An imitated power must agree with the recipient's power

Take \(d=2,-2\). Suppose \(x_l=x_i+d\) is the next uninterrupted neighbor on the indicated side and \(P_i>4L_i\). If \(A_l\) offers \(P_i+2\), then, at every site passing the simultaneous test above,
\[
                                    P_l=P_i .                  \tag{2}
\]
Otherwise one of j,k in (1) has power q strictly below \(P_i\). Its distance from l is \(P_i-q\ge P_i/2>L_i\). At least one forced odd interruption occurs between them, since i and l are in the same block. The reference cost of their two cap choices, using \(P_i+2\) at l and q at this matched site, is
\[
                           (P_i-q)+P_i+2+q=2P_i+2 .
\]
The intervening two-unit reduction closes to \(2P_i\). The imitated price and q belong to different physical caps. The original i power is needed only in the numerical matching, not as a third passage.

Consequently apart from \(o(n)\) adjacent uninterrupted pairs, a change of primary powers must have a participant with \(P_i\le4L_i\), by the nearest-neighbor imitation law. In the [two-menu odd-step regime](power_chains.md#1-the-obstruction) both primary powers are larger than this bound for almost every pair. There are therefore only \(o(n)\) adjacent changes on that row. By deleting \(o(n)\) sites one may require that every remaining site lie in a consecutive uninterrupted constant-power segment of length tending uniformly to infinity. Indeed the number of interruptions and the number of missing sites are both \(o(n)\). After cutting there and at the changes, discard segments shorter than a sufficiently slowly growing threshold.

At a site of such a segment with at least r sites on either one of its sides, the prices \(P_i-2,\ldots,P_i-2r\) at steps two are excluded whenever positive: each would close to \(2P_i\) using the corresponding other site. At least one of each consecutive pair subject to the imitation law offers \(P_i+2\). The statement does not compare the constant-power segment length with its whole parity block.
