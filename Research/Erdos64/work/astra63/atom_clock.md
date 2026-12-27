# No descent of linear length at bounded atom order

Use [the bounded-atom model and its price estimate](atom_density.md). Take a maximizing route and follow any one nested chain of its selected children. Let M be the maximum charged price of the entire starting pole. For fixed atom bound B and \(M\to\infty\), the number of steps in any such chain is
\[
                               o(M).                            \tag{1}
\]
This statement has no ratio assumption between a pole's order and its maximum price. It uses [three reflections](atom_rail.md) and does not rely on a uniform bound on the physical volumes of the layers.

## Two arithmetic facts

### Even advances

A simple 3-connected cubic atom has an even cycle through any two distinct edges. Give all edges negative sign and apply [DeVos and Nurse, Theorem 1.1](https://arxiv.org/pdf/2306.05574#page=2). If cycles through both have different signs there is an even one. A parallel class of mixed signs is impossible here. If the edges share a vertex and deleting that vertex leaves a bipartite graph, its three missing incidences all lie in one part by the degree sums modulo three. Restoring the vertex preserves bipartiteness. In the remaining case of the theorem deleting the two edges leaves a bipartite graph. Its four missing incidences split two and two between the parts. Indeed the difference is even, at most four in absolute value and divisible by three. Thus either both deleted edges cross the bipartition or both are monochromatic. Any cycle containing both is even. At least one such cycle exists by 2-connectivity.

In a layer the advance menu U of the price proof always has an even option. If there is a nonempty flank or a compatible expanded slot, take a route using it and vary the charge of a child of that string, which has both parities. Otherwise all available tracks in the opened atom are bare and the preceding even cycle applies, or the marked digon in a dipole. The two joining edges preserve parity.

### Many terms of unequal sizes

For charged sets from the price estimate let R be the largest charged maximum in a nonempty list. The sum contains all integers between the sum of minima plus \(C_B R\) and the sum of maxima minus \(C_B R\), for a constant depending only on B. This is an integer-set assertion, to be used only with independent choices.

Here are details. Translate the minima to zero. Each set has difference gcd one and size at least \(m/[2(B+1)]\). Group into dyadic classes \(H\le m<2H\). For \(H\ge 32(B+1)\) take \(l=2H,\ a=\lfloor H/[2(B+1)]\rfloor\), and \(k=128(B+1)\). Any k members of the class have sum containing an interval of width at least \(2H\) by [Lev, Corollary 1](https://math.haifa.ac.il/seva/Papers/BLInts.pdf#page=4). Indeed each lies in \([0,l]\), its size is at least \(a>3\), it is not contained in a progression of step greater than one, \(k>2\lceil(l-1)/(a-2)\rceil\), and \(k(a-1)>2H+1\).

Use the largest such class with at least k members. Reserve k of them. The unused larger classes have total maxima at most \(4kR\), by geometric summation. Fix any price for each of these larger terms. All remaining terms have spread at most \(2H\) and can be added using their extremes without opening a gap. The loss at each end is at most the total maxima of the reserved and larger terms. If there is no such class, fix all the larger terms as before and use [the bounded-term sum calculation](unbounded_strings.md#the-cost-of-a-long-part-of-a-string) on the remaining bounded terms, which have a step of one or two and both parities. If even their number is too small the whole spread is \(O_B(R)\). Increasing \(C_B\) proves the assertion, including empty target intervals.

## The contrary chain

Suppose there are n steps with \(n\to\infty,\ M=O(n)\). Use indices in descending order. The maximum advances \(\Delta_i\) from parent to selected child satisfy \(\Delta_i\ge2,\ \sum\Delta_i\le M\). At a plain step the two tracks are trivial, the advance is two, and the opposite rung lies across them. At a nonplain step there are two advances differing by one or two.

Fix T and consider all indices with \(\Delta_i\le T\). Choose the smaller advance of such a pair at these nonplain steps and the maximum at all other steps. Use the corresponding tracks for the clock. Their total cost, counting two joining edges at every step, is \(O(n)\).

By [the bounded-increment description](atom_density.md#bounded-price-increments), each considered layer either has bounded order, or there is one possibly unbounded incompatible slot h. In the latter case the two bounded shores and flanks give caps using h with bounded approaching costs, by the construction there. Its actual slot menu is \(1+\sum X_a\) with maximum at most M because a terminal route in the parent can use h. By (1) of the price estimate its size is at least half this maximum minus \(o(n)\), uniformly. To see uniformity fix \(\alpha<1/2\), use the common constant and \(M=O(n)\), then increase \(\alpha\). In a bounded layer join the tracks at shortest distance, taking one fixed cap choice.

Use [the cap identity](atom_rail.md#using-actual-caps), shifting the incompatible menu by the bounded approach cost or using the singleton connecting cost in a bounded layer. This gives distinct integer positions in an interval of order \(O(n)\), with positive menu prices and exactly the two-position exclusion there. The approach inside a bounded layer can be a direct edge. For each fixed positive tolerance there are only \(o(n)\) considered positions whose maximum cap price exceeds the tolerance times n by the [reflection lemma](atom_rail.md). Taking tolerances to zero sufficiently slowly leaves all but \(o(n)\) considered positions with caps of cost uniformly \(o(n)\). At plain steps in particular their **entire** rung menus have maximum \(o(n)\).

If a positive fraction of all indices were nonplain with \(\Delta_i\le T\), take these cheap cap positions among them, choosing one physical joining route at each. Write \(F_i\) for the clock before the layer, t for a layer's reference advance minus two, and a,b for its caps at the entering and leaving ends. The two caps use the same joining route. Thus \(a+b-t\) is even. Retain a positive fraction with equal phase \(F_i+a_i\bmod 2\). At two such indices \(i<j\) take the actual cycle of length
\[
                       F_j-F_i+b_i-t_i+a_j .
\]
It is even. The error after the clock difference is \(o(n)\). The [dyadic subdivision](series_area.md#long-chains-with-bounded-mean-weight) at positive clock density supplies a pair with clock difference between \(D-5u\) and \(D-3u\) and at least \(6u\) strictly intervening selected positions. Here \(u=\Omega(n)\) since the number of subdivisions is bounded and the initial power interval has length \(\Theta(n)\). The attainable even increases hit D. This contradiction proves that the number of nonplain indices with advance at most T is \(o(n)\). Larger advances number \(O(n/T)\). Letting T increase gives
\[
  \#\{\text{nonplain steps}\}=o(n),\qquad
        \max\{\text{plain rung price}\}=o(n)
               \text{ off }o(n)\text{ further positions}.         \tag{2}
\]
The second statement uses just the fixed cutoff two. It is independent of later clock choices since plain advances are fixed. In particular (2) says nothing yet about the **sum** of the advances at the exceptional positions.

## Where the large advances go

For an index interval I write
\[
                        e(I)=\sum_{i\in I}(\Delta_i-2).
\]
Call intervals of length at least a fixed positive fraction of n proportional, allowing the fraction to depend on the sequence of intervals. Let \(\lambda\) be the infimum of all limiting ratios \(e(I)/|I|\) on proportional intervals, taking subsequences as necessary. This is finite and nonnegative. In any such sequence all ratios are bounded by the total cost divided by the lower length bound, so every liminf is at least \(\lambda\).

### Zero infimum

Choose a proportional interval of l indices with \(e(I)\le l/100\). Give each layer an even advance as above. In increasing half-clock positions the plain columns now lie in a window of at most \(l+e(I)/2\) consecutive integers, with at most \(e(I)/2+o(l)\) missing sites on discarding all nonplain and all exceptional plain columns. Each retained one offers a unit or a physical power of cost \(o(l)\), uniformly. Between two such rungs the intervening layer pairings, in either order, close the two caps to a simple cycle of cost the sum of the rung prices plus twice the half-clock distance. Hence the [aligned bound](mixed_aligned.md#counting-lemma) applies with a dyadic cutoff \(o(l)\) above all those prices. It would give \(l-o(l)\le 14l/200+o(l)\), impossible.

### Positive infimum

For every fixed small \(\eta>0\) there is a proportional interval I of l indices along a subsequence such that for **all** subintervals J of I,
\[
             |e(J)-\lambda |J||\le\eta l,\qquad
                            \max_{i\in I}\Delta_i\le 2\eta l .      \tag{3}
\]
Indeed choose an integer \(q>100(1+\lambda)/\eta\) and I of limiting ratio at most \(\lambda+\eta/(100q)\). Divide I into q nearly equal cells, taking further subsequences so all cell ratios converge. Their mean is the limiting ratio and each is at least \(\lambda\). Thus all are at most \(\lambda+\eta/100\). Sum over whole cells of J and bound the at most two end cells by their entire nonnegative excess, using the same length bound on the omitted \(\lambda\) contributions. This proves the first assertion eventually. Singletons give the second.

Choose a power D such that
\[
                      l/3\le d_0=\frac{D}{2+3\lambda/4}<2l/3 .
\]
Take two nonexceptional plain positions \(i<j\) in I with \(d=j-i=d_0+o(l)\), possible by (2), for example starting near the first tenth of I. Use their fixed unit or power prices as caps. With all original maximizing choices between them the cycle price Y satisfies
\[
            |Y-(2+\lambda)d|\le\eta l+o(l),\qquad
            |Y-D-\lambda d/4|\le\eta l+o(l).
\]
Indeed the two end prices are \(o(l)\), and the maximum clock difference is the sum on \([i,j)\).

In each intermediate layer keep its chosen skeleton route through the continuing child. Vary independently **all other selected children** on this route. The terms so available have total charged maximum
\[
                 \sum m_a=e([i,j))+O_B(\#\text{nonplain steps})
                                  =\lambda d\ \pm\eta l+o(l).
\]
This follows by (2) of the [route calculation](atom_density.md#routes-and-layers). At each step the through cost is the sum of these terms and \(1+\ell_i\). The plain steps have no such term and \(\ell_i=1\). In particular every individual term has \(m_a\le2\eta l\). The sum of the spreads is at least half their total maximum by the detour test.

By [the unequal size sum argument](atom_clock.md#many-terms-of-unequal-sizes) every integer saving from \(2C_B\eta l\) to the total spread minus \(2C_B\eta l\) occurs. The expansion choices in this sum are in disjoint slots or in separate poles of a series, with all ordinary joins fixed. None uses the continuing child a second time or changes the pairing of the two tracks. Choose \(\eta<\lambda/(1000(1+C_B))\) at the start. Since \(d\ge l/3-o(l)\), the integer \(Y-D\) belongs to that interval for large l. This realizes a physical dyadic, contradicting avoidance. Thus both possible values of the infimum are excluded and (1) follows.
