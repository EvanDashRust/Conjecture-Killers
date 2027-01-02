# An induced lower test at the circumference scale

2 January 2027 UTC. The [routing theorem](variation_routing.md) permits a small power loss in matching size. Taking that loss before taking the order limit gives the following two consequences. The first has no dyadic assumptions. The second uses the conditional cycle diameter estimate and the original comparison graph.

## 1. Extracting the physical region

Take a genuine 2-connected graph K of circumference p with \(h\ge p^\beta\) terminals satisfying the fixed retention condition of [the cycle selection](width_cycle.md#1-the-terminal-and-path-assertions), for \(\beta>0\) fixed. In particular we can use \(h=\lfloor(w-1)/2\rfloor\) at \(w=1+\operatorname{tw}(K)\). The following is valid with \(p^{o(1)}\) losses, meaning each prescribed fixed positive power can be used for sufficiently large p. There is a **connected induced** U in K satisfying
\[
       |U|\le p^{1+o(1)},\qquad
       1+\operatorname{tw}(U)\ge h p^{-o(1)},\qquad
       \operatorname{diam}_U U\le (p/h)p^{o(1)},\qquad
       \alpha(U)\ge (h/p)p^{-o(1)} .                             \tag{1}
\]
In addition, inside U one can take an **induced 2-connected** X of order u with
\[
       1+\operatorname{tw}(X)\ge h p^{-o(1)},\qquad
       h p^{-o(1)}\le u\le p^{1+o(1)},\qquad
                          \alpha(X)u\ge h p^{-o(1)}.             \tag{2}
\]
Both statements can be used in the induced closure on the same sites in a larger graph, measuring expansion inside the closure. The diameter of X in its own edges is not asserted to be that of U.

Use A of the routing theorem. For each balanced pair of the [partial matching construction](expander_balanced_paths.md#1-statement) take k disjoint paths with \(k\ge h p^{-o(1)}\), each of price at most \(d=(p/h)p^{o(1)}\). To be explicit, the two losses can be \(2p^\epsilon,p^\epsilon\) at any sufficiently small fixed positive \(\epsilon\), since \(|A|\asymp h\). There are \(\Lambda=O(h\ln^2(2h)/k)=p^{o(1)}\) rounds. In the resulting endpoint graph discard cheap edge cuts by [endpoint pruning](expander_wired_support.md#1-a-connected-physical-graph-with-specified-paths). That proof uses the number of crossings of each balanced partition, which is still at least \(3|A|/16\). It does not require constant matching density. On a remaining set of at least \(3|A|/4\) terminals there is edge expansion at least \(1/16\), and degree at most \(\Lambda\). An endpoint ball at most half the order thus gains at least \(1/(16\Lambda)\) times its size. Take U induced on the physical paths representing the surviving endpoint edges. Every site meets some lift, and at most \(\Lambda\) lifts including endpoints. This proves the order and diameter bounds, since the endpoint diameter is \(O(\Lambda\ln(2h))\). A centroid bag cuts a positive fraction of the terminal names or of the endpoint edges, giving the stated bag size.

For vertex expansion let \(S\subset U\) be nonempty with at most half the sites, and let B be its outside vertex boundary in U. Among S and its complement take the one with fewer endpoint names, say R. At most \(\Lambda |B|\) endpoint edges cross the cut, so R has at most \(16\Lambda |B|\) terminal names. Every site in R is on a lift with a terminal in R or on a lift meeting B: a lift with both ends outside R that enters R meets B in either choice of R. Thus
\[
               |S|\le |R|\le (d+1)(16\Lambda^2+\Lambda)|B|.
\]
This gives the last inequality in (1). Finally apply [the width descent](width_support.md#2-an-exponent-below-one-half-with-damage-still-open) inside U, using its guaranteed bag size and losing only an additional logarithm for the product of expansion and order. That descent itself has no upper exponent hypothesis. This proves (2).

## 2. The expansion exponent and the remaining losses

Suppose \(p\le h^{\kappa+o(1)}\) with \(1\le\kappa<2\). In (2) we can take
\[
               \boxed{\quad \alpha(X)\ge u^{-a}
                           \qquad (1-1/\kappa<a<1/2).\quad}      \tag{3}
\]
Indeed \(u^{1-a}\le h^{\kappa(1-a)+o(1)}\ll h p^{-o(1)}\) with strict power room. This extends [the earlier lower selection](width_short_support.md#2-a-lower-exponent-and-the-same-test-for-real-degree-loss) to every fixed \(\kappa<2\). At \(\kappa=1\) the admissible lower exponent can be arbitrarily close to zero. No bound on the ratio of the order of K to p is needed.

In a dyadic-free test of order through \(2N\), if X is the induced test in the original graph, [the sub-half estimate](expander_half.md#1-result) at a slightly larger fixed exponent implies
\[
                     d_X\gtrsim_a \alpha(X)u\ge h p^{-o(1)}
\]
for the **actual low-site count**. On the extra [block-ratio inputs](block_ratio.md#1-result), if \(d_X=o(u)\) then \(d_X/(\alpha(X)u)\) must diverge. The small-fraction hypothesis matters. A graph formed by subdividing each edge of an ordinary bounded-degree expander into three edges avoids dyadic cycles, inherits fixed positive expansion at bounded subdivision cost, and can have linear low count. It is a control for this inference only. Nothing above verifies that such a graph occurs as part of a minimum.

In particular the new geometric part reaches the desired strict expansion exponent whenever the available circumference is below the square of the width by a fixed power. The extraction does not establish that comparison in general. Even there the obstruction on real losses has to be overcome. The [extension charge](width_support.md#3-an-inequality-on-actual-disjoint-approaches) can be used with the retained endpoint names and loss coefficient \(O(\Lambda)\) in the giant calculation, with the corresponding subpower factors.

## 3. The short-deletion regime gives a linear degree exponent

Take a simple 2-connected physical X as in [the cycle diameter bound](expander_puncture_width.md#1-result) including the bounded private, price, rank, metric and strict numerical hypotheses. Use the second regime of [the puncture alternative](puncture_local.md#2-two-regimes). In particular at \(\Delta=\Delta(X)\) every polynomial-length simple cycle in X satisfies
\[
               |C|\le (1+\Delta)\operatorname{diam}_X(V(C)) n^{o(1)}.
\]
Then
\[
                     \boxed{w=1+\operatorname{tw}(X)
                               \le (1+\Delta)n^{o(1)}.}         \tag{4}
\]
Indeed suppose \(w\ge(1+\Delta)n^\sigma\) for fixed \(\sigma>0\). Start with a block K of width w in the bag convention, and let p be its circumference. As long as the bag size remains \(w n^{-o(1)}\), the circumference is polynomial by [the cycle selection](width_cycle.md#1-the-terminal-and-path-assertions), and the initial terminal count \(h\asymp w n^{-o(1)}\) is polynomial in p since \(p\le n\). Apply (1) and take one block \(K'\) of U of its full bag size. Its circumference \(p'\) is again polynomial. Use the preceding cycle comparison in the **original X** on a longest cycle of \(K'\), measuring diameter by the connecting paths in U. It gives
\[
                   p'\le(1+\Delta)(p/w)n^{o(1)}
                                     \le p n^{-\sigma/2}.
\]
All losses on the width are subpower. Repeating for at most \(\lceil 3/\sigma\rceil\) steps is impossible by the circumference decreases. The number of repetitions was fixed before the order limit, so every subpower estimate is licensed. Equivalently maximize the ratio of bag size to a small fixed power of circumference over actual blocks and apply the improvement once.

Thus in [the opposing descent](timed_descent.md#2-lower-regions-if-those-concentrations-do-not-occur) the coefficient on the degree exponent can be taken equal to **one** in this regime. With \(d=\limsup\ln(1+\Delta)/\ln n\), the sufficient nested condition becomes
\[
                     d<\sigma_0\mu(1-\mu)
\]
at order threshold \(n^{\sigma_0}\). The upper root is \((1+\sqrt{1-4d/\sigma_0})/2\) when \(4d<\sigma_0\). At subpower maximum degree the absence of polynomial turns already follows on the [turn inputs](radial_turn_scale.md). The order gap then approaches zero at a lower expansion exponent approaching **one**, outside (3). For unrestricted degree, failure of (4) by a fixed power requires a polynomial turn on a subsequence. This is distinct from an absolute order bound.

[Controls](variation_lower_check.py) and [receipt](variation_lower_check.txt) test the two-sided boundary inequality, matching budget and rate reductions.
