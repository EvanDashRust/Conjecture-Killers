# Bounded overlap of the actual price ranges between the largest gap and the maximum

1 January 2027 UTC. This gives a stronger price test on every private serial part of a minimum. A usual price band compares one maximum with another. Here the maxima may differ arbitrarily. The overlap bound uses actual cardinality, a unit change and the order comparison; it requires **no rate of decay for price gaps**.

## 1. Equalizing the short windows of unequal menus

Let \(0<c\le1\). Take integer menus \(A_i\subseteq[1,p_i]\) with \(\max A_i=p_i\), \(|A_i|-1\ge c p_i\), and a pair differing by one in each. Write \(d_i=\min A_i\) and \(g_i\) for the largest gap between successive prices. Suppose an integer T satisfies
\[
                            g_i\le T\le p_i
\]
for every menu. Fix \(0<\xi<1/2\). There is an integer B depending only on \(c,\xi\), **independent of T or of the ratio of the maxima**, such that for \(j\ge B\) menus, writing \(P=\sum_i p_i\), one has
\[
          [\,\sum_i d_i+\xi P,\quad P-\xi P\,]_{\mathbb Z}
                              \ \subseteq\ \sum_i A_i.          \tag{1}
\]

Here is a proof with loose constants. Put \(b=\lceil 2000/c^2\rceil,\ B=\lceil 2b/\xi\rceil+1\). Use the \(2b\) menus with smallest maxima for a first interval. Group them into pairs. In the first of each pair choose a most populated window on partitioning \([1,p_i]\) into consecutive sets of T integer positions, the last possibly shorter. The count is at least \(cp_i/\lceil p_i/T\rceil\ge cT/2\). In its partner use only one unit pair. The sum of these two choices has a unit change, diameter at most T, and cardinality minus one at least \(cT/2\), since translating a finite nonempty integer set by one adds at least one new price.

Each pair now has width at least \(cT/2\), while the sum W of the widths satisfies \(W\le bT\). Apply [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) to these b translated menus with height T. Their summed excess cardinality is at least \(bcT/2\), so they supply a genuine integer interval of width at least
\[
                  bcT/2-48T/c-2\ \ge\ T.
\]
Its position may be arbitrarily high on the scale T. Append the other entire menus by overlapping translates, using only \(g_i\le T\). The initial losses at the two ends are each bounded by the **sum of the first \(2b\) maxima**, at most \(2bP/j<\xi P\). Appending further terms does not increase either loss. This proves (1), even if its indicated trimmed interval happens to be empty. The seed positions were supplied by separate members of the actual sum.

## 2. One physical string

Use any actual private serial chain in either order minimum as in [the serial comparison](serial_neighborhood.md#1-the-two-charges), or all nonbridge blocks of a [maximal series ring](ring_receivers.md#2-the-actual-ring-and-all-legal-substitutions). Count genuine ordinary constituents of strict order below N, with full open stars. In the ring case one may have a defective or over-order constituent which is never selected. Let V be the order of a fixed genuine ordinary donor, and take \(c>0\) from [linear ordinary counting](../../astra63/linear_terminal_unbounded.md) and the [unit test](../../astra63/spare_unit.md). With \(\xi=1/(4V)\) one has
\[
 \boxed{\displaystyle
   \sup_{T\ge1}
    \#\{i:p_i\ge 16V(d_i+1),\quad g_i\le T\le p_i\}<B .}         \tag{2}
\]
The supremum may use reals by taking floors. For a single original string a connector at either outer pole is kept frozen.

Indeed replace every member of such a sublist by \(\lfloor p_i/(2V)\rfloor\) fresh copies of the donor joined in series with unit edges. As in the serial comparison this drops order strictly. Every resulting transit price is between \(d_i+\xi p_i\) and \(p_i-\xi p_i\). The donor copies are full off the two poles and supply two incidences there. Their own poles remain distinct and nonadjacent at the ends of the replacement. All paid joins and identifications outside the replacements stay fixed. Each simple cycle through a changed part must traverse every selected constituent, unless it stays internal to one unchanged piece or one donor. Thus (1) gives its old price, with every exterior choice frozen. The smaller graph would be dyadic-free, which is impossible in the appropriate minimum class. No two earlier witnesses of different lengths were combined into a cycle.

One may also read (2) as a restriction on how other independently variable positions can occur on the dyadic forced by a simultaneous replacement of many bodies in different strings. If only some of the replacements are crossed, these ones must be paid by the actual menu test on that cycle. The assertion for a whole predetermined list uses the private string or ring.

## 3. Spacing, order and the chosen regions

For any finite list of terms in (2) with \(p_i\le P\),
\[
             \sum_i \ln(p_i/g_i)\le B\ln P .                    \tag{3}
\]
This follows by integrating the overlap count against \(dT/T\). Every interval is nonempty, including endpoints. In particular if the jth and \((j+B-1)\)st selected maxima in increasing order are \(p\le p'\), some member of those B terms has a gap greater than p. The same conclusion uses any B choices of maximum at least p. Thus density of **many** such bodies in one range forces internal omitted intervals of that scale on all but a bounded number of them.

Use the [uniform detour comparison](radial_uniform_detour.md) to put all strict ordinary constituents of order above one absolute cap in the tested class, taking V bounded by the [leaf comparison](../../astra63/ratio_donors.md#fix-the-donor-before-the-gap-threshold). On any sequence where \(p_i\to\infty\) implies \(g_i/p_i\to0\) uniformly,
\[
                   \#\{i:D<p_i\le P\}=o(\log(2P))               \tag{4}
\]
for a sufficiently large fixed D. Here use the [independent vanishing-gap result](../../astra63/vanishing_gaps.md) **only with a uniform proof under the finite comparisons**, or take the indicated gap hypothesis separately. For each fixed L there are \(O_L(1)\) terms below the threshold giving \(\ln(p_i/g_i)\ge L\), using [the doubling-band count](serial_neighborhood.md#3-a-dichotomy-for-all-constituent-prices). The remaining count is at most \(B\ln(P)/L\). This proves (4). At an observed finite list (3) needs no such input at all. For instance a measured \(g_i\le p_i^{1-\eta}\) also implies just \(O_\eta(1+\log\log(3P))\) terms through P, by partitioning \(\ln p_i\) into successive bands growing by a factor less than \(1/(1-\eta)\).

Under the uniform gap premise, (4) improves the first term in [the volume count for small blocks](opposing_blocks.md#1-a-volume-estimate-for-small-blocks) from \(O(ZT\log(2T))\) to \(o(ZT\log(2T))\) along \(T\to\infty\). Thus in the [fixed-slope selection](opposing_blocks.md#4-orders-and-the-remaining-exponent-gap) the lower size can exceed \(R/\log(2R)\) by a factor tending to infinity. In fact at each fixed multiple of that quantity the loss in the retained fraction goes to zero in the small-block step, and one may diagonalize. This is not a power improvement. The exact order inequality (3) of [port exhaustion](port_exhaustion.md#3-the-price-consequences) has the analogous little-o version when A grows, by the same substitution. The lower selection at its earlier threshold needs no gap premise.

[Finite controls](union_check.py) and [receipt](union_check.txt) test assignments in real cuts, the incidence costs of suppressing actual paired nodes, and integer interval propagation after selecting the initial positions. The degree fixtures use diamond graphs with four-cycles to check the separate deletion implication. The interval fixtures use direct sums at small orders. None is claimed to realize all minimum hypotheses.
