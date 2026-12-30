# A width threshold removing the sparse-cardinality alternative

30 December 2026 UTC. This quantitative consequence of [hereditary width](hereditary_width.md#3-the-finite-test-on-a-width-bound) uses the [ordinary one-logarithm bound](ordinary_log.md) on every raw term. No assumption on relative raw interval excess or on an apex is needed.

Let A be an actual terminal chain as there, of true maximum P, below the one-defect minimum N, with longest consecutive interval width w. Set
\[
     L=\lceil\log_2(2P)\rceil,\qquad
     a=300+2\lceil\log_2 L\rceil,\qquad
     \alpha=2^{-a},\qquad E=10(a+20)^2.
\]
If
\[
                       P\ge2^{E+8},\qquad w\le P\,2^{-E},       \tag{1}
\]
then inside A, after at most \(2a+32\) simultaneous two-chain choices and serial restrictions, there is an actual ordinary block B with
\[
              p_B\ge P\,2^{-E/2},\qquad w(B)\le w ,
\]
having **no terminal route through two independently traversable chains of maximum at least \(2^{-a}p_B\) each**. This includes two portions of one slot or two distinct compatible slots. Its own opening has at most two slots at that scale. With two, the slots are opposite alternatives or form a three-edge cut with the marker. A proper descent is guaranteed if A is a single ordinary body already having the two simultaneous choices. The conclusion is stronger than the absence of particular restored fans.

Here are the finite checks. Use \(h=2a+32\), \(k=2^{a+5}\), \(\beta=2^{-a-16}\) and \(\theta=2^{-2a-16}\). Then
\[
   \sigma=\beta\theta^h=2^{-S},\qquad
   S=a+16+(2a+32)(2a+16)<E/2 .
\]
In particular \(2^h>k(2+S)\). Since \(L^2\le2^{a-300}\) and \(\ell(P)\le L+2\), (1) implies all three [finite width tests](hereditary_width.md#3-the-finite-test-on-a-width-bound) with room. At any raw maximum \(b\ge18\) in the calculation, the two genuine poles are the only defects. Thus
\[
                 |L(Y)|-1\ge\frac{b-9}{10^{86}L}
                         \ge \alpha b
\]
by the cited one-logarithm theorem, writing \(L(Y)\) for the through menu at that occurrence. Each selected raw term has \(b\ge\sigma P\). In a possible serial stop, (5)–(6) of the width descent would furnish a failing-cardinality term of price above
\(\lfloor 2^{-46}\theta^hP/\ell(P)\rfloor>18\), also impossible. Thus only failure of the simultaneous two-chain condition can stop the tree.

There is a simultaneous price consequence on **every** real terminal route in the opening of B. Unpack its slots, keeping all raw terms and unit steps. At most one raw term has maximum at least \(\alpha p_B\), by the same simultaneous test. Of the others the sum of maxima is at most
\[
                   2w+2H(\lceil\alpha p_B\rceil)
                          = O(p_B/L)
\]
by [the explicit endpoint loss](route_trim.md#an-explicit-interval-loss) H, since each raw diameter is at least half its maximum. Indeed their entire independent sum, translated by the other fixed prices, belongs to the true menu of B. The number of raw terms on the route is at most w by their independent unit steps. All true joins and leads of nonbare slots total at most twice that number. Thus, on a maximizing route, all but \(O(p_B/L)\) of the price consists of bare edges and at most one actual ordinary child. On a route omitting all large slots only the bare edges remain in this conclusion. This does not assert that the bare steps are consecutive or that the same child is available on all paths.

In particular (1) eventually holds for \(w=O(P^{1-\xi})\) at any fixed \(\xi>0\), and the output price then is \(P^{1-o(1)}\). This is a threshold for genuine **width**, not for the signed excess alone. It does not make the slow \(o(P)\) gap bound quantitative.
