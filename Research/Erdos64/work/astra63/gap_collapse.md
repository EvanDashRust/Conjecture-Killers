# A crossing at every proper contact in an extremal gap

29 December 2026 UTC. Written argument using [gap rank](gap_rank.md), [short-route persistence](short_route_coverage.md) and for the final metric consequence [the limit tree](gap_tree.md). A local restriction improves the **ratio to the maximum price** at a contact admitting no crossing. The geometric conclusion is that the extremal path collapses in the original metric even after sparse edge deletions.

## The comparison

Use the class of finite simple 2-connected dyadic-free physical graphs of order at most N with a specified pair of distinct terminals, maximum price p tending to infinity, and \(o(p)\) bivalents. Write \(\rho\) for the supremum of the limiting ratios of **one consecutive gap** g divided by p over sequences in this class, including zero. Suppose \(\rho>0\) and choose a sequence with
\[
                                g/p\to\rho .
\]
Such a sequence exists by diagonal choice, insisting also that the bivalent ratio tends to zero. This comparison uses arbitrary physical terminals, even if an initial sequence of interest had precisely two bivalent poles. We do not identify this extremum with one restricted to ordinary bodies.

Use P immediately above the gap, \(b=|P|\) in edges, \(b/g\to B\). Delete **any** \(o(p)\) edges outside P, and let G' be the remaining component of P. Its number of sites below degree three is \(o(p)\). All its cycles have length at most \(2p\) and its simple paths have length \(O(p^2)\), by the original graph's [cycle and path bounds](gap_rank.md#3-simultaneously-shortening-the-arms). The path P still has no terminal competitor with price strictly between \(b-g\) and b.

Take the compact set \(\mathcal E\) of limiting direct contacts in G' of vanishing relative price as in [the contact graph](gap_tree.md#4-the-graph-of-direct-contacts). Thus any pair in \(\mathcal E\) is attained by actual proper P-ears of price \(o(p)\) along the sequence. Conversely every limit of such pairs, taken on a subsequence with ends a fixed positive fraction of p apart, occurs in \(\mathcal E\). The choice is made **after deletion**. For this argument one may allow an empty relation; we do not assume that G' is 2-connected to obtain contact coverage.

**Claim.** Every \((u,v)\in\mathcal E\) other than \((0,B)\) has another pair in \(\mathcal E\) strictly interlaced with it. The same holds after taking any further subsequence realizing the stated limits.

## 1. Terminal chains after deletion

We will use this observation on any connected subgraph F with \(o(p)\) sites of degree below three and prescribed end sites. Its terminal lengths are a sum of the individual block passage sets on the chain of blocks between its ends, with bridges contributing units. In any block on this chain at most \(o(p)\) sites are bivalent, uniformly. Indeed a bivalent other than an original low site has an incident hanging component off the block, and each such component needs its own low site by the [one-defect comparison](short_generators.md).

The largest consecutive gap of the chain is at most the largest consecutive gap of a nonbridge block. One sees this by going from all minima to all maxima, raising choices one block at a time through their sorted prices. Hence any gap of size at least g and any total maximum at most p require a nonbridge block with maximum \(p_0=p-o(p)\) carrying at least that gap. Otherwise its \(o(p)=o(p_0)\) bivalents, \(p_0\ge g\) and smaller maximum would contradict the definition of \(\rho\) by taking a subsequence. In particular the other blocks then have total maxima \(o(p)\).

This applies to G' with the old terminal pair. A path on the low side survives by [short-route persistence](short_route_coverage.md#application-at-a-gap), since P survived. Thus even in G' the distance between the terminals is \(o(p)\), by [physical detour divergence](physical_detour_diverges.md) on the selected block and the estimate on the remaining blocks.

## 2. Keeping an interval with sparse loss

Suppose a proper contact \((u,v)\) has no crossing. For a small fixed \(r>0\), work with intervals of P in normalized coordinates
\[
                 J=[u+r,v-r],\qquad I=[u-r,v+r]\cap[0,B],
\]
using the actual path ends when clipped. Rounding errors are harmless. Let \(Y=V(P)-V(I)\). Every proper P-ear from J to Y has length at least \(\tau_r p\) for some \(\tau_r>0\), eventually. Otherwise its limiting pair would cross the contact.

Take paths from J to Y with no other P visits, disjoint except for their last sites in Y. The size of any such family is \(o(p)\), by the bounded-rank and short-prefix tests in [Sections 2 and 3 of the rank proof](gap_rank.md#2-bounded-rank-when-the-targets-are-distinct). Here are the checks on the application.

* We use A equal to J and the two P tails as the target intervals, with no exceptional hub. The lower bound above suffices for the two-rail count with distinct targets. The exceptional components meeting intervening P parts are bounded in number. For any two-contact crossing region in that argument, the short approaches to the two rails and the P interval provide its exterior path. Thus [the two-contact split](gap_isolation.md#1-distances-inside-a-region-with-boundedly-many-exits) still applies. Its separating second contact still prevents any simple cycle using both copies. No assumption on connectivity after deleting an arbitrary vertex of G' is needed.
* A hypothetical linear family is minimized at its prescribed starts and targets, with interiors off P. In the marked-prefix test take the graph off Y containing I. Disjoint closed intervals of I can be replaced together on P, whose endpoint maximum is at most p. The price test for disjoint spans applies even if I has more than g edges. A common one of the two P tails still connects the third ends off the tested ladder. Neither the short-prefix cut nor the ensuing marked fold needs geodesicity of I.
* After the prefix cut, the bound on distinct targets applies again to the incidence matching with starts in J. The power projection, fixed-end minimum and same-target interval tests are unchanged. They use only the \(O(p^2)\) path bound and the \(o(p)\) total number of original deficient sites for the many-disjoint-arms argument. They permit shortening a linear subfamily to prices below \(\tau_r p\), impossible.

For the cut we must allow further visits to I. Pay for the two buffers \(I-J\) themselves, costing \(O(rp+1)\) sites. In \(G'-(Y\cup(V(I)-V(J)))\), Menger gives a cut of size \(o(p)\) separating J from sites with a neighbor in Y, with endpoint cuts and zero-length paths allowed. Indeed any packing witnessing larger rank could be trimmed to last visits to J and extended by the respective final edges, giving as many prohibited arms. Use the two buffers and this cut as a single Z. In \(G'-(Y\cup Z)\) keep every component meeting \(I-Z\). Restore Z with all induced edges and retain the component of I. Every site retained outside Z still has all its G' incidences. We have the whole interval I and no P vertex outside it.

Restore the actual short ear approaching \((u,v)\), whose tips are in I. Count its \(o(p)\) vertices as additional losses. By taking \(r\downarrow0\) sufficiently slowly the total number of deficient sites in this whole connected graph F is \(o(p)\). In this diagonal choice take the convergence of the given contact fast enough relative to r to ensure containment. The ends of I are the new terminals. Every simple passage between them in F can replace I on P. There is no visit to any outside P site, and the lifted path is in G'.

The length of I itself is an option. The contact gives a strictly shorter one, so there is a consecutive gap of at least g ending at the length of I. Meanwhile the new maximum is at most
\[
                      p-(b-|E(I)|)=p-\Omega(p),
\]
since \(v-u<B\). Section 1 applied to F gives the contradiction. This proves the claim.

## 3. A regular level has only two visits

Apply the construction of [the limit tree](gap_tree.md) to distances on G' along P. The metric, area and tree arguments still work. The terminal images coincide by Section 1 here. The area estimate uses only [short generators](short_generators.md) for arbitrary graphs with \(o(p)\) low sites and circumference \(O(p)\). Equivalently use its fixed-\(\epsilon\) bounds normalized by p. Connectivity of the regular-level graph uses actual vanishing-length paths between equal images. No global coverage of the tips is needed.

We refine the choice of regular level on the projection to an arc from the root. For each closed rectangle with rational ends in the position coordinates take the two coordinate projections of its intersection with \(\mathcal E\). In each such compact set there are at most countably many sites isolated from either the left or the right, by the countable open gaps. Exclude levels at those positions for all the rectangles, in addition to the previous exclusions. Thus at a regular visit x every direct connection has arbitrarily close variants with the source on either side of x and the target arbitrarily close to its original value. Choose a small rectangle containing the contact in its interior and apply the projection property. All visits here are strictly internal to P.

In fact a visit has at most **one** direct partner at such a level. Suppose it has two different partners y and z. Take small disjoint windows at \(x,y,z\) of width less than \(1/20\) each. Choose two nearby contacts from the left side of x to one target window and two from the right side to the other, assigning the sides so the two group pairs interlace in P order. Explicitly, if the two targets are on one side of x, assign the left group to the earlier target. If x lies between the targets, assign the left group to the later target.

Within either pair choose distinct normalized starts and distinct normalized targets. This is possible even if some targets repeat in the original approximations. The starts can approach x with limiting contact coordinates all distinct. If their corresponding targets did not have infinitely many values, one could keep a single target on a subsequence. The projection values of the starts would then all equal the value at x, contrary to finiteness of the set of visits at that level. Choose the windows small enough that the intervals of each group consist of positions close to the corresponding sign crossing.

All four choices can now be realized at vanishing price. Their open interiors are pairwise disjoint by their positive small start separations. Within each of the two pairs the orders at the targets must reverse, or the two-jump reversal gives a positive saving below g. But this makes the [four-jump reversal](four_jump_interval.md) available. Its saving divided by g approaches the sum of the four within-group separations, strictly between zero and one. This proves the asserted degree bound.

By the connectivity in [the direct-contact argument](gap_tree.md#4-the-graph-of-direct-contacts), every such level on a nonconstant arc has just two visits. They form a contact \((u,v)\) with \(0<u<v<B\). The projection function is strictly above the level in \((u,v)\) and strictly below it elsewhere except at the two ends. Thus **no** other limiting contact can cross this one, by equality of the metric images at both ends of every contact. This contradicts Section 2.

## Consequence

For any choice of \(o(p)\) deleted edges outside P, on the extremal sequence
\[
                      \max_{x,y\in P}d_{G'}(x,y)=o(p).           \tag{1}
\]
Otherwise a subsequence with this quantity linearly large has a nontrivial limit tree, hence a nonconstant arc as above. In particular, for every fixed \(\epsilon>0\) there is some \(\delta>0\) such that deleting at most \(\delta p\) edges outside P still leaves all P distances below \(\epsilon p\) eventually on that sequence. This uniformity follows by a countersequence with \(\delta\downarrow0\).

The comparison gives no bound on distances after removing all edges at one vertex of arbitrarily high degree. This limitation matters for a path with many approaches to a shared hub. No assertion of graph-wide metric collapse or of an absolute price bound follows from (1).
