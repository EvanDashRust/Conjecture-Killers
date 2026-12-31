# Arbitrary many contact bins by the last separating vertex

31 December 2026 UTC. This handles the large number of contacts remaining after vertex fragmentation, including arbitrary connections to the deleted vertices. The separate cases of one and two occupied bins are left out here. All variation arguments in this note use the **sparse alternative** of [simultaneous changes](simultaneous_changes.md#2-physical-setup) or the exact alternative at a modulus larger than the small tests.

## 1. Scope and reduction

Use G, F, n, \(\beta\) and the final cycle \(C^*\) of [simultaneous changes](simultaneous_changes.md). Assume the sparse alternative. The proof also works in the exact alternative with \(e>100B\) below. Choose fixed
\[
    0<\nu<\min(10^{-8},\beta/1000),\qquad
    0<\theta\le\nu/10^9,\qquad B=\lceil n^\nu\rceil,\quad
         T=\lceil n^\theta\rceil.
\]
Use consecutive bins of B sites on the ring, with possibly one last shorter bin. In applications one can require \(|C^*|=n^{1-o(1)}\); otherwise an error below in powers of n can be large relative to the ring.

There is a set Y with \(O(n^{1-\theta/2000})\) sites containing all protected regions, all initially deficient sites, all damage sites (including owners of erased edges), and all sites of original degree above T. Every component W of
\[
                              G-(Y\cup V(C^*))
\]
has order at most T and is **full counting all its real external incidences**. Call its neighbors on \(C^*-Y\) fresh. Its other neighbors are in Y. A bin of W means a bin containing at least one of its fresh sites.

* Except for components accounting for \(O(n^{1-c})\) fresh sites in all, each bin of W has at most two fresh sites of W. Every proper passage in W between two such sites has length equal to their separation inside that bin.
* At each site served by one or more W with at least three bins select one such W. Except for \(O(n^{1-c})\) sites in all, these positions can be supplied with actual **power arms to Y**. An arm meets the ring and Y only at its base and final site, respectively, allowing the final site itself to lie on the ring. It is contained in the corresponding W between those ends. Powers include 1 and 2. The open parts are private except in groups of at most \(\lceil\log^3(2n)\rceil\) arms, where all intersections are at one site per group and each group has at most **two bases in each bin**. Total arm length is \(O(n\log^3(2n))\).

Here c is some fixed positive number and the sets counted by the two error terms can differ. Service to Y uses G. The variations in channels away from Y use F. A family meant to use the arms should take any other choices from separate W, for instance from components with at most two bins.

For Y first apply [polynomial fragmentation](polynomial_fragmentation.md#1-result) in G with \(R=\lceil n^{\theta/2000}\rceil\), taking the original low sites as Z there. Every local witness is impossible since \(R<N\), where N is the one-defect minimum and \(n\le 2N\). The remaining components have size \(O(R^{1000})\le T\) for large n. Add the other indicated sites to Y. The high sites cost \(O(n/T)\) by [the linear edge bound](hub_links.md#packing-paths-of-a-given-number-of-links). Each W now sees at most \(T^2\) distinct fresh sites and each fresh site is used by at most T components. These bounds suffice even when the sites in Y have arbitrary degree.

By [microscopic transfer](microscopic_transfer.md#1-data-and-claim) there are at most \(O(n^{1-\beta/50})\) vertex-disjoint universally variable tests of the types used below. In the stated exact case, **on the final cycle away from the reservations**, each individual test below already has order below \(100B\) and gives a nonzero change in a fixed pairing of magnitude below e, impossible. Omit any W with a fresh foot in a bin meeting protected arcs, or in the shorter last bin. The number of fresh positions in the indicated bins is \(O(n^{1-\beta/50}+B(n^{\beta/8}+1))\); charging T components and \(T^2\) sites apiece still gives a power saving.

A nonexact proper same-bin passage gives a universally variable one-interval test. It substitutes for the arc between its feet, regardless of its sign. Take one such witness from each offending W. Greedily select distinct bins, losing a factor at most \(O(BT)\). This gives disjoint tests since each open passage lies in its own W. Again paying for all \(T^2\) sites per rejected W loses only \(O(n^{1-c})\) positions. Three fresh sites of one bin cannot now belong to W, since attaching the three by single edges to a spanning tree of W gives a tripod with positive middle leg. The sum of the two prices via the middle site exceeds the outer price, impossible for their ordered separations.

## 2. Two types of branching record

Among the remaining components with at least three bins we first exclude, at a cost of \(O(n^{1-c})\) fresh sites, two kinds of records described here. A record uses only one W with its actual edges to listed fresh sites. Its routes are internally off the cycle. A leg called good either has power length or has two possible prices differing by one, with both choices giving the specified disjointness. A leg to a terminal has positive length.

1. Three distinct bins A,B',C' have a tripod on fresh sites \(x,b,c\), one per bin, with the leg to x good. Here B' is a bin name, independent of the numerical B.
2. A has two fresh sites x,z and the other two distinct bins have b,c as above. There are three tripods on the respective triples \(x,z,b\), \(x,z,c\) and \(x,b,c\). On each of the first two the leg to x is good. No common arm prices across the three tests are needed. Indeed only one path in W is used at a time. In this case the leg to x in either of the first two tests must offer a power since a unit variation would vary the x,z price, contrary to §1.

Take one record in each W where possible. In each kind separately, greedily thin to disjoint recorded tips and, for the second kind, disjoint closed spans of x,z within bins A. This loses at most \(O(T^2)\), because all multiplicities are at most T and each such span has length at most \(T+1\) by §1. All the retained records are now private. Pair prices in a W are at most \(T+1\). We show a power saving in the number of these records sufficient even after paying \(O(T^4)\) for thinning and counting all fresh sites.

Use the three bin names of each record. Call a bin pair thin if its multiplicity is at most \(B^{.95}\), counting over the retained records, and heavy otherwise.

* In kind 1 take records with at least two thin pairs. If the good leg supplies a power, twice that price is the appropriate signed expression of the three pair prices. Use [two thin pairs](TwoThinPairs.md#1-saving-with-one-unrestricted-pair). If the leg varies by one, at least one thin pair involves x. That pair alone has a unit change, so [menu projection](menu_projection.md#1-a-projection-for-private-link-menus) applies. Together these tests cost \(O(n B^{-.00005})\) records.
* In kind 2, if either pair involving A is thin, use that pair and the corresponding tripod with the two tips in A. First separate the role of A by a bipartition of the bins retaining a fixed fraction with A in one class and the other selected bin in the other. Group by the three actual prices and x,z separation, at cost \(O(T^4)\). The closed local spans are disjoint, and twice the selected leg is a power. Thus [two-bin projection](CloseTripodProjection.md#statement) gives \(O(n T^4 B^{-.00005})\) records.

In these projections the number of bins is at most \(1+n/B\), the power ratio in the hypotheses at least \(B^{.05}\). The required logarithmic condition holds for sufficiently large n. The true pair routes avoid the unused tips.

Every remaining triple has two heavy pairs. At a common bin of these pairs there are \(O(B^{.05})\) possible heavy neighbors since the recorded tips are disjoint. This gives \(O(n B^{-.9})\) triples. Those carrying fewer than \(B^{1/2}\) records use only \(O(n B^{-.4})\) records. In each other triple, take the tripod on three separate bins (in kind 2 omit z). Sort by the first bin and use the monotone subsequence theorem twice. There are eleven records in a common order along the three individually oriented intervals, for large n.

These three intervals give a **universally variable** support of order at most \(3B+11T\). Use them as the whole three bins with the eleven resources. By [the cap rule](three_lane_reserve.md#2-cap-operations) choose a co-oriented pair of bins f in the present tour. Use f caps on rows 1,2 and 10,11. To vary a middle cap L use its two other letters immediately before and after on rows 3,4 and 8,9, omitting a guard if it is f. This permits omission of L or any of the L caps on 5,6,7, all in the same pairing and without an internal closed circuit. In fact the savings of the three middle caps satisfy
\[
                        S_{57}-S_{56}-S_{67}=2p_6>0
\]
where \(p_6\) is the actual turn price at row 6. Thus some middle choice differs from omission. Neither the sign of a saving nor the gcd assumption for a *near-power* use of the cap rule is needed here. The topology and this identity suffice.

Greedily taking triples with no bin in common loses at most \(3B\) retained records per chosen triple. Hence this part contributes at most \(O(B n^{1-\beta/50})\) by the universal support test. After paying the earlier factors we have at most
\[
      O\left(n T^8 B^{-.00005}+n T^4 B^{-.4}
                        +T^4 B n^{1-\beta/50}\right)
\]
fresh sites to omit. Every term has a fixed power saving by the choice of exponents. This finishes the two exclusions.

## 3. A terminal branch private from the other assigned sites

Fix such a W with at least three fresh bins and no record above. Give it one assignment at each site x assigned to W, choosing any of its neighbors v in W. We use *all* other fresh sites of W as destinations, including any unused assignment and a possible second site in the bin A of x. A route to them stops on reaching its destination. No fresh site is internal. Sites of Y are not available in this routing calculation.

From v consider a fan of two paths to distinct such destinations disjoint apart from v. If it exists take \(p=v\), so x has a unit leg into p. Otherwise by Menger some single vertex other than v separates v from all destinations. It lies in W since at least two distinct absorbing destinations can be reached. Take the last such vertex p toward the destinations on any fixed v-to-destination path. From p there are two disjoint approaches to distinct destinations. Otherwise a further separator, on the suffix of that same path, also separates v from all destinations. Write \(D_x\) for the component of \(W-p\) at v in this latter case \(p\ne v\). It has no fresh contact other than x. The two approaches from p miss \(D_x\), since returning via p is impossible. An x-to-p leg through \(D_x\) can be used with either.

We verify that **a good x leg at p forces one of the excluded records**. First seek disjoint approaches from p to two distinct bins other than A. Represent each such bin as an absorbing destination adjacent at every site seeing a fresh contact in that bin. Restore the actual final edges in a successful fan. This gives kind 1.

If it fails, there is a single vertex u other than p of W separating p from all bins other than A. The two earlier approaches to distinct sites include one to the only other possible site z in A, avoiding u, and one to a different bin via u. Take the prefix of the latter up to u. The approach to z and the open prefix are in the p component of \(W-u\), which has no contact to a different bin. From u we can reach any two desired other bins separately without that component. For each, our x leg, the z approach and the route continuing through u give the required good tripod. We also have some tripod on x and the two other chosen feet, using just a tree in W with the three sites added as leaves. This is kind 2, which proves the assertion. In particular \(p=v\) is impossible and \(D_x\) is always defined. No proper power passage from x to p through \(D_x\) is possible.

For different assignments in W, the sets \(D_x\) are disjoint and contain none of the selected p sites. Indeed each p has disjoint approaches to **three distinct fresh sites**, including the x leg. If it lay in some \(D_{x'}\), two of those approaches would have to pass through its one outside joint. This is impossible. Meeting open parts would now give a path inside W from an assigned inward neighbor to another assignment's fresh foot avoiding its separator. Across different W the privacy is automatic.

## 4. Every branch pays or supplies a power

Use all edges of \(D_x\) and all its real incidences to x,p,Y. Write a,b,c for their counts to x,p,Y respectively, \(a,b\ge1\). All internal sites are full in this graph, of order at most \(1+T+T^2+2<N\) for large n. In the comparisons below no edges **between** outside vertices are added before identification. A duplicate gives price two. A forced dyadic after identification opens between different original labels, since a cycle using only one preimage would be real. The required orders for these identifications are smaller still.

First take a power from x to Y through \(D_x\) alone if available. For the remaining assignments there is no such power and no power to p as proved above. Write \(\Lambda=\lceil\log^3(2n)\rceil\).

If some p has more than \(\Lambda\) remaining assignments, mark this p temporarily. For each such assignment identify **all** ends x,p,Y of the incidences into its \(D_x\) at one vertex. The new vertex has degree at least two unless there is a duplicate. Thus we obtain a power between p and Y or between distinct members of Y, since x cannot be used. If w is the total number of assignments in these large groups, their projections have at most \(|Y|+w/\Lambda\) vertices. At each fixed power, their paths have disjoint interiors, so projection is simple by doubling and dyadic-free by lifting. The vertex count is below N for large n and there are at most twice that many edges, by the order comparison. There are \(O(\log n)\) powers. Thus
\[
              w\ll (|Y|+w/\Lambda)\log n,
             \qquad w=O(|Y|\log n).
\]
Omit these assignments. The temporary marks are not added to the service label set.

For groups of size at most \(\Lambda\), the following cases suffice.

* If \(c=0\), merge x and p. This forces the prohibited power to p.
* If \(a+c\ge3\) and \(b\ge2\), identify x and the incident Y labels together, keeping p. The merger is full unless there is a duplicate, and p is the only possible bivalent. The resulting power has ends x and Y or two different Y sites. It can visit p internally.
* If \(a+c\ge3\) and \(b=1\), omit p and identify x and the incident Y labels together. Only the old neighbor of p may fall to degree two. We obtain the same alternatives.
* If \(a=c=1\) and \(b\ge2\), omit the one Y incidence and merge x with p. At most one internal site falls to degree two and the merger is full unless there is a duplicate. The prohibited power to p follows.
* For \(a=b=c=1\), let \(x',p',y'\) be the inward neighbors. If \(x'\) equals either other neighbor there is a prohibited price two. Otherwise x-to-p has a unit variation. When all three are distinct apply [the one-spare unit theorem](spare_unit.md) in \(D_x\) between \(x',p'\). When \(p'=y'\), that site has degree at least one in \(D_x\). If it has degree at least two the same proof works. If it is a leaf, remove it. Its neighbor cannot be \(x'\), for then the remaining part is full except perhaps at \(x'\), giving a smaller one-defect contradiction after pruning a possible leaf. There is a remaining edge in that case since \(x'\) had degree at least two. If the neighbor is different, its degree remains at least two. Use the unit theorem on the remaining graph between that neighbor and \(x'\), and restore the leaf edge. In all unit cases the leg is good, forbidden by §3.

Keep the resulting x-to-Y offers. All residual Y-to-Y powers cost \(O(\Lambda|Y|\log n)\) assignments by the projection above, this time first separating uses at a common p into at most \(\Lambda\) families. Hence the total loss has a fixed power saving. Distinct arms can share ordinary sites only at their common p in the small groups. At most two in such a group can be based in the same bin by §1. The order charge on arm lengths follows even counting overlaps at their largest multiplicity.

Two independent reviews checked the separators, retained powers and label projections. The [local controls](check_many_fresh_bins.txt) concern the separator, contact assignments, actual powers, unit tests and coverage bounds. These arguments only reduce the case of three or more **fresh bins** to service at Y. They neither assert that a general high-modulus case is exact on these bins nor eliminate components concentrated in two of them.
