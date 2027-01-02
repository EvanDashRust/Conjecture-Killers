# A narrow core cannot rely on distant arms with positive signed excess

2 January 2027 UTC. This removes the size-ratio restriction in [the complete-star result](path_receiver.md). The mechanism is different when the core price is much larger than the access deficit. The separation of the good joints makes them too sparse on the chosen path. On the resulting nested list, a small number of full alternative menus provides the initial interval for a count at one intermediate scale. The joining arms may have unbounded price. We use their signed excess in the calculation.

## 1. Finite-scale statement

Use a finite connected simple two-terminal graph F consisting of its through paths. Its distinct terminals are s,t. Write b for the maximum through length, \(b-h\) for the minimum. An internal bivalent means a vertex other than s,t having degree two in F. At all but k internal bivalents require a real private arm from that site to a common outside vertex x. The arm has full interior stars and misses F outside its base. Different arms are disjoint except at x. The whole graph with these arms must be simple, dyadic-free and of strict order below the numerical one-defect cutoff N. There is no bound on degree or on the number of sites in an arm.

For fixed \(\lambda,K>0\), suppose \(D\to\infty\), \(h\le K D\), and on every indicated arm there is a true price interval with upper endpoint minus twice lower endpoint at least \(\lambda D\). Then
\[
                           \boxed{b\ll_{\lambda,K} 1+h+k.}     \tag{1}
\]
This means a uniform bound for all sufficiently large D. In particular it applies when \(b/D\to\infty\). We use [the narrow-core splitting calculation](../../astra63/narrow_decorations.md#2-a-path-with-near-total-service), the [clean-strand theorem](../../astra63/clean_strands.md) and [uneven interpolation](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). No relative bound on an individual final arm maximum is imposed.

The sites supplied with those intervals, called good sites here, have pairwise F-distance **greater** than \(2\lambda D\). Otherwise a simple shortest connector and the two independent intervals would give actual cycles of nonnegative signed excess. Although this argument uses the same x in every comparison, exactly two arms are used in each. In particular good sites cannot be joined by a path of length two or six at large D.

## 2. A linear number of free decisions on one path

Suppose (1) fails along a sequence with \(b\to\infty\), \(h+k=o(b)\). Work down the block chain with k original marks, carrying them and marking internal sites losing incidences. At a nonbridge block U use its two chain ends and put
\[
     b_U=\text{maximum},\quad h_U=\text{spread},\quad
                 w_U=12h_U+k_U
\]
with \(k_U\) internal marks. Every internal bivalent that is unmarked is an original good site. In particular \(w_U=0\) is impossible. Indeed all its terminal lengths would agree modulo three and [clean strands](../../astra63/clean_strands.md) with no exceptional bivalents makes it just a path. We use that every through subgraph has a 2-connected completion by its terminal edge, apart from the allowed single edge, by taking the union of the through paths with the edge.

Stop a block with \(b_U\le100w_U\). Else apply [the two-rail split](../../astra63/rail_spread.md#induction-on-order) at a pair of internally disjoint terminal paths maximizing total length. This gives two smaller through sides V,W with maxima their respective rail lengths. For \(T_U=2b_U-b_V-b_W\),
\[
             h_V+h_W\le2h_U-T_U,\qquad k_V+k_W\le k_U+6T_U .
\]
These estimates use the rung count, not an assumption of 3-connectivity. Each new side has minimum at least the old minimum, so its spread is no larger than the parent's. In a series chain the spreads add. Thus throughout the construction \(h_U\le h\).

Choose one side fairly, retain all its bridges and continue through all its nonbridge blocks. Charge the marks at its internal joints once each. The expected weight on the new blocks and joint marks is at most \(w_U-k_U/2-3T_U\). Thus some realization pays \(o(b)\) for the stopped weights, marked joints, and **paid splits**, those with \(k_U+T_U>0\), each paying at least a half. This is the finite expectation argument of [the narrow decomposition](../../astra63/narrow_decorations.md#2-a-path-with-near-total-service). At stops choose through passages. The resulting single simple path P has length \(t'\in[b-h,b]\).

All other splits are free. At a free U the two sides have maximum \(b_U\), no rungs and no internal mark. Each side has at least two internal bivalents, by [the auxiliary bound](../../astra63/folded_spread.md#3-a-free-split-and-its-leads) \(b_U\le8(12h_U+j)+1\) with j counting **all** internal bivalents on that side. Indeed \(b_U>1200h_U,\ h_U\ge1\). These sites are good. Restoring their private arms on the two sides makes x full. No terminal of U can then have degree three or higher, since the other has degree at least two, giving a forbidden strict comparison. Thus each side has one incidence at each pole. In particular its first and last edges are compulsory. The endpoints of any subsequent free split inside this chosen side lie strictly inside these endpoints along P.

On P discard all sites in stops, ends of paid splits, marked joints and terminal sites. This costs \(o(b)\). Every remaining site is a free pole or a good site, by following the recursive chain to the first nonbridge end or a junction of consecutive bridges. The good sites contribute at most \(1+t'/(2\lambda D)=o(b)\). Thus at least a fixed positive multiple of b **different free splits** occur. There is no assumption that all good sites of F can be put on P.

## 3. Gain size and the width of an initial interval

For each free split use its actual P interval \([x_i,y_i]\), length \(l_i\), maximum \(b_i=b_U\), and \(r_i=b_i-l_i\). These intervals are laminar on edges, and \(l_i\ge b_i-h_U\ge0.99b_i\). Each of the two good sites in the unused side can reach its left pole by a through prefix of cost at most \(b_i\). Thus \(b_i>\lambda D\) by their separation. Moreover **every** unused through menu has difference gcd one or two. Its internal bivalents are good and their mutual distance is above six. [Clean strands](../../astra63/clean_strands.md) now rules out both a constant menu and every larger gcd because \(b_i\to\infty\).

Group the splits in dyadic bands \([L,2L)\) of their maxima. Maximal intervals in one band are disjoint on edges, and no one interval in it can have two incomparable descendants there, since the latter maxima add on the same traversal and would total at least \(2L\). Thus the band consists of \(O(b/L)\) chains. If every chain at every L had fewer than \(L^{9/10}\) members, the total would be at most
\[
                        O\left(b\sum_{L>\lambda D/2} L^{-1/10}\right)
                                      =o(b),
\]
where L runs over powers of two. Keep one chain of that many members. Its size w is also \(O(L)\) by strict nesting. The order is now from the outside inward.

At the two extreme members take one good internal bivalent apiece on their unused sides and approach each from its left pole by the indicated prefix. It avoids the right pole. Use their actual arm intervals to x. The prefixes and the straight left rail from \(x_1\) to \(x_w\) have total cost at most \(6L\). This gives an initial interval of simple cycle lengths of width at least \(2\lambda D\) and signed excess at least \(-6L\), however high the arm prices themselves may be.

Pair the intermediate members consecutively. At a pair \(i<j\) we can instead of going straight across the interval from \(x_i\) to \(x_j\) take the unused side at i at its maximum, follow the right rail from \(y_i\) to \(y_j\), then take the unused side at j at its maximum. Its gain is
\[
               G_{ij}=2(y_i-x_j)+r_i+r_j .                     \tag{2}
\]
It lies in \([L,6L]\) since \(y_i-x_j\ge l_j\) and \(0\le r_i\le b_i\). More directly the gain is at most \(b_i+b_j+(y_i-y_j)\le6L\). The gains strictly decrease, since \(r_i\ge r_j\) whenever j is further inside i. To check the last inequality, using the whole maximum at j in the chosen portion inside i costs \(l_i+r_j\le b_i\). Each pair has a disjoint left segment and a disjoint right segment, and the right segments miss the left ones. The used alternatives at the intermediate members and the prefixes at the extremes are private, with different attachment sites. This is precisely [the physical gain](../../astra63/narrow_decorations.md#5-actual-gains-and-closing-a-power). In particular arbitrary **subsets** of the pairs can be used on the same simple cycle. Inside a chosen pair we can also vary just its first unused side over the full through menu, keeping every other choice fixed.

We have \(n'\gtrsim L^{9/10}\) distinct gains. If \(D\ge L^{1/4}\), the initial interval already has width exceeding \(L^{1/5}\). Otherwise use \(m_0=\lceil L^{1/2}\rceil\) of these pairs. Select them with a common difference gcd d of the menus on the first side in each pair, possible since \(d=1\) or 2. Insist on the switch on every one of these pairs. The variable gains are nonnegative since even the greatest reduction of the first price is at most \(h\le KD=o(L)\). After translating each menu to zero and dividing by d, the maxima are at most \(KD\), and the gcd-one menus have summed excess at least \(m_0\). The [uneven filling bound](../../astra63/uneven_sumsets.md#an-uneven-sumset-test) loses a fraction at most \(12KD/m_0=o(1)\) of the summed width at either end. It gives a progression in the actual gains of step d and width at least \(m_0/2\). Adding this to the initial interval gives an interval of width exceeding \(L^{1/5}\), since d is at most two. The expense in signed excess is at most \(12m_0L\) by the ceiling on the gains.

## 4. Growing through the entire gain scale

In either case, \(n'-O(L^{1/2})\) gains remain. Every binary choice below is one of their actual paired switches, with the prices in (2). At any stage an interval of width W extends by \(b'-a'\) if we require exactly one of two fresh switches of prices \(a'<b'\) with \(b'-a'\le W+1\). The signed excess drops by at most \(6L\) because these prices are at most \(6L\).

Sort the remaining gains and pair adjacent values. At most \(6L^{4/5}\) pairs have difference above \(L^{1/5}\) since their gaps are disjoint. Thus we may impose \(\lceil L^{7/10}\rceil\) such choices at smaller positive differences. This raises the interval width to at least \(L^{7/10}\) by integrality.

Among the still unused gains, some interval of length \(L^{7/10}\) has at least a constant times \(L^{3/5}\) values by division of \([L,6L]\) into \(O(L^{3/10})\) intervals. Keep exactly \(\lfloor L^{11/20}\rfloor\) of those. Pair the extremes, second extremes and so forth, ignoring the middle singleton if necessary. Every difference now fits and they total at least \(\lfloor\lfloor L^{11/20}\rfloor^2/4\rfloor>6L\) for large L by distinctness. This builds an interval wider than every remaining gain.

The signed excess has so far stayed above \(-O(L^{17/10})\). Now let each remaining pair freely contribute zero or its gain. Every successive pair extends the full interval, increasing its excess by the whole gain. Their sum is \(\gtrsim L^{19/10}\). This gives a positive signed excess on actual simple cycles, impossible by dyadic avoidance. This proves (1).

The exact free-split charge, genuine cycle construction and strict degree tests are essential. An abstract list of long matching paths cannot supply the two initial arms or the small-gcd menus. [Controls](path_spread_check.py) and [receipt](path_spread_check.txt) test the lifting, dyadic-band losses and interval growth. See [the unrestricted scale transfer](path_star.md).

## 5. A second proof with an absolute excess threshold and no upper bound on h

In fact some **fixed** \(E_0\) suffices in place of \(\lambda D\), with no hypothesis on h. With this change,
\[
                           b\ll 1+h+k                           \tag{3}
\]
at absolute constants. Keep the strict host, disjoint real arms and their full stars from §1. This version uses one more local input, [the unit-pair through-core bound](../../astra63/physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short), or the [bounded private lemma](finite_private.md#1-local-lemma) at one unit. In particular the constant in (3) is independent of any desired detour ratio or access scale.

Here are the changes. Suppose the assertion for some fixed threshold and fixed coefficient is false. Take successive thresholds and coefficients tending to infinity along failures. Thus both the least guaranteed excess and the separation of good sites tend to infinity while \(h+k=o(b)\). This order of choices is essential. The constants are derived for the entire class, before the current scale is chosen. The case of no good sites is already excluded by the auxiliary inequality of §2 applied to the original chain with all bivalents exceptional.

Repeat §§2–3 through the nested selection. The two internal good sites in every free side force the least size of such a side to tend to infinity. On each of these sides the fraction of sites below degree three tends to zero, **uniformly**. Indeed every internal bivalent is good. Balls of a radius tending to infinity sufficiently slowly at the good sites within this side are disjoint. Each ball contains at least that radius in sites by following a shortest path to a different such site in the same side. Only the two terminals are additional possible low sites. Thus every free side supplies a unit pair of its own through prices by the indicated local input. All its edges are on through paths. These two prices need not be near its maximum.

At a selected band of scale L the initial interval still has excess at least \(-6L\). Take \(\lceil L^{1/2}\rceil\) of the intermediate pairs, make the switches on all of them, and on the first unused side of each take just its two actual unit-separated options. Keep the other side at maximum. Every gain is now between \(-2L\) and \(6L\) by the length formula, without restricting the through spread. There is an independent choice of changing each by one. The current interval has width at least \(L^{1/2}\) and excess at least \(-O(L^{3/2})\). Apply §4 unchanged to the other pairs. The final excess is positive, impossible. This proves (3). In particular one does not need a mesh estimate at a varying cap in this proof.
