# Logical diameter at bounded degree and a matching obstruction

31 December 2026 UTC. Written proof under [the three-rail setup](three_rail_diameter.md), [the rung traversal](almost_linear_rungs.md) and [marked slot loss](marked_slot_loss.md). The counting in §3 treats arbitrary interconnections between the interiors of the chosen rungs. In particular it needs no initial distinction of the off-fan components.

## 1. Result

Let \(R-e=G\) be a rigid opening in a genuine ordinary derivation strictly below the one-defect minimum N, with maximum opened marker-free logical circumference M in that derivation and longest starting consecutive physical width w. Increase M to three and w to one if needed. If the **logical degree in R** is bounded by fixed \(\Delta\), then for every fixed \(\eta>0\)
\[
 \operatorname{diam}(R-e)
      =O_{\eta,\Delta}\left(M^{1/2+\eta}
           +w\,2^{C\sqrt{\log(2+M)\log\log(4+M)}}\right).       \tag{1}
\]
Here C is absolute and the logarithms may be taken to base two. No bound on degrees or diameters inside slots is substituted for this logical assumption. A version allowing concentrated degrees away from the tested paths is given in §4.

We first exclude a sequence of such openings with maximum simple logical path length L, slot maxima at most B, and a site v at distance at least D from both marker ends in G, under
\[
 D\to\infty,\quad L\le D^{2-\epsilon},\quad \log(2+B)=D^{o(1)},
 \qquad w\le D\,2^{-C_0\sqrt{\log D\log\log D}}                 \tag{2}
\]
for fixed \(\epsilon>0\) and a sufficiently large absolute \(C_0\).

Indeed in a denial of (1) take a site with distance from the first marker end at least half the diameter. The distance between the two marker ends is \(O_\eta(w+M^{1/2+\eta})\) by [near-quadratic length](distance_nearly_quadratic.md). Thus we may take D comparable with the diameter. Use \(L=O(M+w+1)\) by [width rank §5](width_rank_budget.md#5-even-an-unqualified-root-now-has-a-linear-logical-bound-in-mw) and B polynomial in M by [circuit pricing](nearly_linear_prices.md). In such a denial \(w=o(D)\) implies \(D=O(M)\) and \(D/M^{1/2+\eta}\to\infty\), so (2) applies with \(\epsilon\) small enough and \(C>C_0\).

Let C now denote the cycle consisting of e and a shortest logical path in G between its ends. Then \(|C|=o(D)\) by the same distance theorem and (2). Choose a minimum-total three-fan to v from C as in [the rank test](three_rail_diameter.md#1-the-fan-and-the-rank-that-would-suffice). Write t for the longest arm length and A for the union of C and the three arms. Thus \(D-o(D)\le t\le L\). The one-source rank preceding §2 of that proof yields \(\Omega(t)\) paths from the longest arm to the two other open arms or C, disjoint except for possible repetitions at their final sites. The total degree of C is \(o(t)\), so after omitting those and thinning to distinct final sites there is a single pair of arms X,Y with \(\Omega(t)\) **vertex-disjoint** crossings. Let Z be the remaining arm.

For **any** list of r vertex-disjoint X,Y crossings each containing a nonbare slot, the [prescribed-end traversal](almost_linear_rungs.md#1-statement) gives
\[
                r2^{-c\sqrt{\log(2+r)\log\log(4+r)}}\le w       \tag{3}
\]
with c absolute, allowing the trivial numerical estimate at \(r=1\). Indeed take X as the first path, with its C start and v, and use just the open Y rail as the second. The resulting route from that C start to v can be joined with Z and closed on C via e, then opened by omitting e. The traversed slots give independent unit changes on that very route. No physical visit to an already used site is needed. As \(r\le t\le D^2\), (2) with \(C_0\) sufficiently large makes every such r \(o(t/\log^2 t)\). Retain only bare crossings of the original list.

We record one elementary operation. From R delete a set E of vertices and retain a terminal set T in the remainder. The core on T consists of T and all edges and sites on simple paths between distinct T sites, with internal T hits allowed. A component outside this core that touches it has just one joint. Indeed in a component containing at least two terminals the block of a new site joined to all its terminals gives precisely the core on deleting the new site. The case of one terminal is immediate. Each omitted part with a joint contains a site which lost a neighbor in E, provided \(|T|\ge4\). Otherwise the joint would separate it in R. Thus after the operation full stars in the core are missing at no more than \(2|N_R(E)\setminus E|\) sites. One charge is for direct losses, the other for joints, with a distinct missing-neighbor site inside each omitted part. We always put the marker ends in E.

## 2. Clearing even one list of short crossings

In the present degree setting, a linear list of bare crossings of fixed bounded length between **any one pair** is impossible. Use the spacing, inversion and triple calculation of [the short-crossing argument](three_rail_diameter.md#2-short-crossings-on-two-different-pairs-cannot-both-have-large-rank), with the scale t. It applies since \(w=o(t)\) and \(L\le t^{2-\epsilon/2}\). To recall the calculation, take increasing ordered crossings at a common price p and group them in consecutive triples. A shortcut from one rail via two crossings i,j and the opposite rail changes the price by
\[
                     g_{ij}=2p+\Delta_{\rm other}-\Delta_{\rm first}.
\]
Then \(g_{12}+g_{23}-g_{13}=2p\). The closed hulls of a triple can be limited to summed physical price \(t^{1-\epsilon/4}\) outside negligible losses by the list bound and L. Thus after keeping any linear sublist with one hull visited and the other free we have only \(o(t)\) different first or second entries. Disjoint triple matching as in the cited proof gives \(\Omega(t)\) independent changes of \(2p\).

To obtain a reserve set \(E=V(C)\), losing only \(o(t)\) neighbors. Use as terminals T all remaining arm sites and all interior sites of the chosen bare crossings. The core on T has order at least \(t-1\) and \(o(t)\) stars missing by §1. It must contain a slot of diverging maximum by [marked slot loss](marked_slot_loss.md). This gives [a run](cheap_consecutive_prices.md) of at least \(2p\) consecutive prices. If on an arm simply use it there. Otherwise split a path through that slot at T hits to get a passage meeting T only at its two ends. If either end is on an open crossing, extend it along the crossing to a rail tip. Use different rail sites and disjoint extensions. This is always possible since a crossing has two distinct tips and if both ends lie on one crossing the two outward portions suffice. Discard the affected triples, at most two, and those with a reserve contact in their hull, at most constantly many.

The reserve now has no contact with C. The [actual layouts](three_rail_diameter.md#actual-lifts-with-that-reserve) therefore give one unchanged hull and one free hull on a linear sublist. Only an end at the C start of the third arm could have obstructed those layouts. This reserve fills the step \(2p\) and contradicts \(w=o(t)\). Thus for every fixed cutoff the number of remaining crossings up to that cutoff is \(o(t)\).

## 3. Unbounded lengths, even inside a single open component

Keep a linear list with lengths tending uniformly to infinity by a diagonal choice. Group by dyadic length \([r,2r)\). We may choose a group of n satisfying
\[
                      n\ge t/\log^2 t,\qquad nr/t\to\infty.     \tag{4}
\]
Indeed the smaller groups cost \(o(t)\) together since there are \(O(\log t)\) groups. If \(nr/t\) were bounded on the others along a subsequence, their summed count would also be \(o(t)\) by summing \(O(t/r)\) from a diverging lower bound. Take a group maximizing \(nr/t\) among the remaining ones.

Write \(P_i\) for the **open** part of each crossing of the chosen group, considered as a path after removing its two rail tips. First delete all of A. Temporarily contract each \(P_i\) to a terminal \(q_i\), discarding loops but retaining every intersite edge with its original attachment. Mark an edge if its slot was nonbare. Assign distinct independent binary coordinates to marked edges, zero to the others.

A disjoint packing of terminal paths of nonzero group sum has size \(o(n)\). Indeed split at intermediate terminal visits and use a passage containing a marked edge. For different real indices i,j at its ends, open it as a crossing from the original X tip of i to the Y tip of j by the proper portions of \(P_i,P_j\) and the old tip edges. The open passage missed every \(P_k\). Different packed paths give disjoint crossings with distinct terminal incidences, each traversing a nonbare slot. Thus (3) and (4) apply.

The [nonzero terminal path theorem used in the excursion cut](width_distance_power.md#2-the-cut-for-long-excursions) gives a hitting set of \(o(n)\) vertices. If needed subdivide each edge once, putting its coordinate on one half. A deleted subdivision site can be charged to an original end. In the actual graph delete each ordinary hit and **the whole \(P_i\)** for every terminal hit. This costs \(o(nr)\) sites in addition to A. No passage between two distinct surviving \(P_i\)'s with interior off their union can now contain a nonbare slot.

Call a surviving index affected if a passage between two different sites of its own \(P_i\), internally off the entire union of surviving paths, contains a nonbare slot. This includes a direct chord. Such passages for two different affected indices cannot intersect. If they do, follow one up to its first hit on the other, then follow the direction of the other containing a nonbare slot. This gives a forbidden passage between two surviving paths. Thus choose one per affected index and substitute them independently into their original crossings. The resulting crossings are disjoint with nonbare slots, so (3) gives only \(o(n)\) affected indices. Delete also their entire \(P_i\)'s.

Take E to consist of A and all actual deletions. Then \(|E|=o(nr)\) by (4), hence \(|N_R(E)\setminus E|=o(nr)\) by bounded degree. Keep as terminals T all sites in the remaining paths \(P_i\), at least \((1-o(1))n(r-1)\) sites. The core on T is **entirely bare**. In fact any nonbare edge on a terminal path would lie between two consecutive T hits. No deleted path site is available even internally. Distinct indices were excluded by the cut and equal ones by the affected-index test. Since all edges of the original \(P_i\)'s are bare as well, this proves the assertion.

By §1 the core has \(o(nr)\) damaged sites. Full unmarked stars give the three-neighbor hypothesis by R. [Marked slot loss](marked_slot_loss.md), here only needed for bare edges, now contradicts its order. This proves (1).

## 4. What degree is used

The following sequential conditions instead of a degree bound suffice to rule out (2), with the fan A and t as above. They allow unrestricted degrees away from the tested sites.

* Every \(o(t)\)-site subset of A has \(o(t)\) outside neighbors in R.
* A has \(O(t)\) outside neighbors.
* For any group as in (4), any further \(o(n)\) isolated sites together with the vertices on any \(o(n)\) of those crossings have \(o(nr)\) outside neighbors.

Indeed repeated last labels from an \(o(t)\)-site set support only \(o(t)\) records, since the penultimate sites are distinct and at most \(o(t)\) of them lie inside the set. Thus C costs \(o(t)\), and a linear matching is obtained by keeping one per final label. These neighborhood bounds cover all deletions in §§2–3. No degree restrictions elsewhere are needed.

There is also a finite structural reading of §3. Write
\[
                  b=w\,2^{c\sqrt{\log(2+t)\log\log(4+t)}}
\]
using (3). If there are n disjoint bare crossings of lengths in \([r,2r)\), \(r\ge2\), delete A and at most \(2b\) isolated vertices together with at most \(3b\) of the **whole** crossings. This follows because the nonzero-path transversal costs at most twice the maximum packing and the bypasses cost at most b. If \(n\ge 6b+4\), the union E of these deletions has
\[
                        |N_R(E)\setminus E|\gtrsim nr-1 .
\]
Use just the core bound with the fixed bare coefficient from marked slot loss, absorbing a harmless constant at small order. This describes the required concentration even when the degree assumptions fail.

The [finite control](check_fan_degree_diameter.py) and [receipt](check_fan_degree_diameter.txt) enumerate marked passages on 5,000 synthetic small systems, reconstruct crossings from the packed contracted paths, and test the remaining bypass and core assertions. These checks concern the graph operations, not the limiting or slot comparisons.
