# A strict saving on the product of the span and the replacement length

2 January 2027 UTC. This is the missing first-moment improvement to complement [the second-moment saving](expander_ap_returns.md#3-a-power-below-the-square-root). Individual returns can have polynomial length. The estimate needs a strict saving on the span or on the return length and a genuine disjointness condition. The critical observation is that the number of selected paths at the comparison scale can be bounded with an exponent **smaller than the already obtained span saving**. There is no need to choose the rail family anew.

## 1. Input

Use T, D, n, q and \(\ell\) from [the packing selection](ap_mass_returns.md#3-select-the-packing-and-its-geometric-price-together). Thus \(D\to\infty,\ n\le D^{O(1)},\ \ell=D^{1-o(1)}\), q is the maximum number of vertex-disjoint paths of \(\ell\) edges in T. Let \(A(t)\) be the packing maximum for t edges. Keep the full subsequence preparation of [the path-count margin](expander_ap_returns.md#3-a-power-below-the-square-root), in particular
\[
             \log_D q\to f,\qquad
             f=\lim_{j\to\infty}\lim\log_D A(\lceil D^{1-1/j}\rceil)
\]
for integers \(j>8\), where the inner limits are on our subsequence. Every further subsequence has the same limits. Hence for **any given fixed** \(\xi>0\) there is a fixed \(0<\lambda'<\min(\xi,1/8)\) with
\[
        t_*=\lceil D^{1-\lambda'}\rceil,\qquad
                            A(t_*)\le qD^{\xi/4}                 \tag{1}
\]
eventually. Choose j large with limiting exponent below \(f+\xi/8\). This can be done after the indicated cut and price margins are fixed. In particular (1) does not follow from just a numerical bound on the one earlier packing with exponent \(1/8\). We retain the whole profile from its original proof.

Take a laminar matching of pairs i on disjoint rails, each pair on one rail. There are \(qD^{o(1)}\) rails with \(m=(1-o(1))q(\ell+1)\) sites in all. Laminar means that closed spans are disjoint or strictly nested on each rail. Each pair has a simple T return of \(r_i\) edges meeting the family of rails exactly at the indicated tips, disjoint from other returns even at their tips. Write \(s_i\) for the span in rail edges. Assume \(s_i\le D^{1-\xi}\) for the fixed \(\xi>0\). Then
\[
                       \boxed{\ \sum_i s_i r_i
                                    \le q D^{2-\lambda'+o(1)}.\ } \tag{2}
\]
The returns are taken at real link counts. In particular an alternative made of bare links can use its physical maximum. A synthetic maximum on a nonbare link would not be counted.

## 2. Sampling at one scale

Partition the matching by dyadic \(S\le s_i<2S\). On each rail choose independently a uniformly shifted partition into intervals of \(8S\) sites, truncated at the ends. In each interval use the position of the original middle gap of its untruncated parent, ignoring that gap if absent. Keep a given row of the band if its tips lie on opposite sides of this gap in the **same** interval. The probability is \(s_i/(8S)\ge1/8\). Indeed there are \(s_i\) gaps between the tips, and a middle gap there guarantees containment in the interval since the distances to the tips are at most \(2S\). Truncation never cuts off a real tip.

All retained rows in that interval are strictly nested. Start at the outer left tip, take the first return to its other end, follow the right rail inward to the next right tip, take that return to the left, and alternate until the last selected return. This is one actual simple path, possibly ending in the interior of the original rail. The right segments are disjoint, as are the left ones, and all the right sites are beyond the chosen middle gap. The return interiors are private and miss the rails. Across intervals these paths are vertex-disjoint. Their count is at most \(O(m/S+qD^{o(1)})\). The [elementary path budget](expander_ap_returns.md#1-path-budgets) applied at \(t_*\) bounds their total order. Taking the expectation and multiplying by \(2S\) gives
\[
       \sum_{S\le s_i<2S}s_i r_i
         \ll \big(SqD^{\xi/4}+m+S qD^{o(1)}\big)(t_*+1)
         \le qD^{2-\lambda'+o(1)} .
\]
Summation over the logarithmically many bands proves (2). No alternating path has been used as though it retained both old endpoints. This is why the actual packing number at a **different** scale occurs here.

## 3. In the matched original family

Apply [the span bound](expander_ap_span.md) first and use [uncrossing](expander_ap_uncross.md) and [the antichain estimate](ap_antichain.md). For any fixed \(0<\rho<\min(\lambda'/2,\xi/2)\), all but \(o(m)\) rows surviving the span bound satisfy
\[
                            s_i r_i\le D^{1-\rho}.               \tag{3}
\]
Indeed exceptions number at most \(q D^{1-\lambda'+\rho+o(1)}=o(m)\). Independently one can retain \(r_i\le s_i/1000\) with \(O(m/\sqrt g)+o(m)\) omissions, by (2) of the antichain estimate. Every retained row has two distinct through prices. In particular \(r_i^2\le D^{1-\rho}\). The final aggregate omission can be made less than any fixed small fraction by choosing g first sufficiently large and then taking large order. The later \(\xi,\lambda',\rho\) need only be strictly positive at that choice of g.

[Controls](ap_antichain_check.py) and [receipt](ap_antichain_check.txt) cover each middle-gap test, the physical alternating paths, and the two simultaneous budgets. See [interpolation at the product scale](ap_grid.md) for the use of (3).
