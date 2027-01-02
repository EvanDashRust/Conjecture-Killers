# Linear spans at linearly many positions of any expensive passage

2 January 2027 UTC. A stronger version of [the tiling test](expander_arm_plateau.md#5-a-linear-payment-on-every-genuine-tiling) dispenses with the saving and geodesic bounds altogether. Use the [guarded connected signed estimate](label_detour.md#1-statement-and-price-input), [ordinary cardinality](../../astra63/linear_terminal_unbounded.md#1-statement), [the through-core unit theorem](../../astra63/physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) and [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). All comparisons are on genuine subgraphs of strict order. The path under test need be neither longest nor shortest.

## 1. The statement

Let X be simple, connected and dyadic-free of order \(n\le 2N\) under strict numerical comparison, with z sites below degree three. Let s,t be two distinct terminals, M their maximum price, and E the largest excess \(u-2l\) over consecutive integer intervals \([l,u]\) of simple s,t prices. Fix **any** simple s,t path Q with d edges. For each position v of Q, an ear from v is a path to a different Q position with open interior entirely outside Q. Include chords. Let \(B(Q,r)\) count positions v with an ear whose other endpoint has Q-coordinate difference at least r. Write
\[
                                L=1+\ln(M/d).
\]
There is a fixed \(\epsilon>0\) such that for d sufficiently large
\[
        \boxed{\displaystyle
              E_++z\ge\epsilon d
                 \quad\text{or}\quad
                  B(Q,\epsilon d/L)\ge\epsilon d .}            \tag{1}
\]
Thus whenever \(M=O(d),\ z=o(d),\ E_+=o(d)\), every such path has linearly many positions with an ear of linear **span**. There is no lower bound here on the prices of those ears, and their open supports may intersect one another.

## 2. The tiling inequality

A tile is a connected subgraph \(X_j\subseteq X\) containing a positive-length Q segment of \(a_j\) edges and no other Q site. Take any vertex-disjoint list of h tiles, and write \(f=d-\sum_j a_j\) for the uncovered edge cost, \(z_j\) for the low count in the actual tile, \(T=\max_j a_j\) with zero for an empty list. Then
\[
             \boxed{\displaystyle
               d\ll E_++f+h+\sum_j z_j+TL .}                  \tag{2}
\]
It suffices to contradict a sequence on which the right side is \(o(d)\). In particular \(d\to\infty,\ T=o(d)\). Drop the at most two tiles of order reaching N, losing \(o(d)\) baseline edges. For each other tile let \(d_j,p_j\) be its minimum and maximum prices at the indicated ends. All choices concatenate independently on the single original path. In particular \(a_j\le p_j\le M\).

Retain tiles with \(1+z_j=o(a_j)\) uniformly, losing \(o(d)\) in the sum of the original \(a_j\). This follows by \(\sum_j(1+z_j)=o(d)\) at a slowly decreasing tolerance. Now take \(r\to\infty\) so slowly that
\[
                       r(L+\ln r)T=o(d).
\]
In dyadic classes of \(p_j\) beginning at \(d/r\), discard any class with fewer than r members, through the last class meeting M. There are \(O(L+\ln r)\) classes, so only \(o(d)\) more baseline edges are lost. Keep every price maximum below \(d/r\). On this final list write \(p_*=\sum p_j,\ d_*=\sum d_j\). We have
\[
                   p_*\ge d-o(d),\qquad \max p_j=o(p_*).
\]
Indeed if the largest price is at least \(d/r\) there are at least r prices within its factor-two class. No artificial cap on a physical menu was used.

Freeze every omitted part at its original Q price. Their total cost together with f is \(o(d)\). By the connected signed bound at every fixed \(\eta>0\), adding the retained intervals gives
\[
                 E\ge\gamma d_*-\eta p_*
                            -C_\eta\sum_j(1+z_j)-o(d).
\]
Consequently \(d_*=o(p_*)\), on letting \(\eta\downarrow0\). This step does not require any bound on the differences between \(d_j\) and \(a_j\).

On each retained tile the number of distinct terminal prices minus one is at least \(c_0p_j\) for an absolute positive \(c_0\), by ordinary cardinality. Each has a unit change by the through-core unit theorem: the terminal core already contains the indicated Q segment with \(a_j\) large relative to \(1+z_j\), counting both terminals as extra marks if necessary. Thus each translated menu has gcd one. On this list the summed widths are \((1-o(1))p_*\), and the summed excess cardinality is at least \(c_0\) times that width sum. The largest width is \(o(p_*)\). Uneven addition now gives a full integer interval from at most \(d_*+o(p_*)\) to at least \(p_*-o(p_*)\). After adding the frozen costs this is an actual s,t interval with bottom \(o(p_*)\) and top \((1-o(1))p_*\), contrary to \(E_+=o(d)\). This proves (2).

In particular if \(E_++f+h+\sum z_j\) is at most a sufficiently small fraction of d, a tiling of maximum span T requires \(M/d\ge\exp(c d/T-1)\). The payment is by **true maximum price**, irrespective of the orders of the tiles.

## 3. Counting actual positions

Suppose (1) fails on a sequence at \(\epsilon\downarrow0\), with \(d\to\infty\). In particular \(E_++z=o(d)\). If \(r=\epsilon d/L\le1\), almost every internal Q position has an ear to another Q position. Indeed a high-enough degree gives a chord or an attached component. Components having just one Q contact must contain a low site or have at least \(N-1\) sites, by strict comparison at their joint. Only \(O(z+1)\) positions can be accounted for that way. Thus we can assume \(r>1\).

Take \(T=\lfloor\sqrt\epsilon\, d/L\rfloor\), so \(T\to\infty,\ r/T\to0,\ TL=o(d)\). Partition Q in order into consecutive disjoint groups of \(T+1\) sites, allowing a short group at either end and choosing the shift uniformly among \(T+1\) choices. On each full group take the induced graph with every off-Q component whose entire nonempty contact set is in that group. The resulting tiles are connected and vertex-disjoint. The number and uncovered cost satisfy \(h+f=O(T+d/T)=o(d)\) at every shift.

All sites off Q retained in a tile have their whole X stars. At a Q site not counted by \(B(Q,r)\), every chord end and every contact of any incident off-path component lies within r coordinates of that site. Therefore, away from the two end portions of length \(O(T)\), the probability such a site lacks any incidence in its tile is at most \((2\lceil r\rceil+2)/(T+1)\). This is a charge on the site, **without** multiplying by its degree. On averaging, some shift gives
\[
             \sum_j z_j\le z+B(Q,r)+O(T+d(r+1)/T)=o(d),
\]
contradicting (2). This proves (1).

## 4. Consequences for real cycles and high arms

* In an arbitrary simple dyadic-free host of order at most \(2N\), let a simple cycle C have length m and let \(M_e\) be the greatest length of a simple cycle containing a particular edge e of C. Use the path \(C-e\) at the two ends of e, deleting e from the graph first. Take the component containing the path. Its low count is at most \(z+2\) and the price maximum is \(M_e-1\). Every interval of path prices has excess at most zero after accounting for the closing edge: if \([l,u]\) has \(u-2l\ge1\), then \([l+1,u+1]\) contains a dyadic. Thus \(E\le0\). In particular \(z=o(m)\) forces \(\Omega(m)\) different C positions with an ear at coordinate difference
\[
                            \Omega\big(m/(1+\ln(M_e/m))\big)
\]
on that opened cycle. To read this with the **shorter circular span**, remove positions within half the indicated threshold of either end, first reducing the threshold constant to less than half the position-count constant. All other positions retain at least that shortened threshold in either direction. The selected closing edge itself is never an ear. For a longest cycle this gives linear circular span with no price-gap assumption. In a disconnected graph the low count can be taken just in the component containing C.
* At each common-power station in [the actual arm conclusion](shared_same_power.md#1-statement), take X to be its true source \(E_i\). The fixed exterior costs \(u_i=o(m)\) and its menu \(A_i=u_i+\mathcal L(X)\) has only \(O(1)\) self-complementary members at powers. Its best excess is \(O(1)\) by [reflection](expander_arm_plateau.md#5-a-linear-payment-on-every-genuine-tiling), so \(E_+\le u_i+O(1)=o(m)\) before the exterior. Since \(P\asymp m\), every realization of \(P-u_i\) has \(\Omega(m)\) different positions with an ear of span \(\Omega(m)\) in that actual source. Across the linear list this counts \(\Omega(m^2)\) different starts after omitting shared endpoints. It does not yet force the same number of **different components** or long independent passages.
* More generally take any sequence of two-terminal physical graphs of strict order, bounded low count and through maxima tending to infinity, whose best positive interval excess is sublinear in that maximum. The conclusion applies to every path of any fixed positive fraction of that maximum, including paths not at either end of a gap.

The extra conclusions of [the plateau argument](expander_arm_plateau.md) about the absence of small shortenings or both signs of small variation are separate. Only the bounded complementary count, without reflected-step density or multiset bounds, was used for the station application here.

## 5. Checks

Run `python -B expander_arm_checks.py` with NetworkX. The [script](expander_arm_checks.py) covers 1,000 uneven price bins, 9,625 actual tiles, 2,421 shifted neighborhood charges, and the reflected-interval, pendant-triple and common-increment inputs of [the companion local test](expander_arm_plateau.md). [Receipt](expander_arm_checks.txt). The finite controls are independent of the guarded asymptotic estimates.
