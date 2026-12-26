# Exact power subdivisions by assigning spare spokes

This is a finite descent test. It applies at either the [order](terminal_comparison.md#exact-reduction) or [rank](rank_split.md#the-measure) minimum with one or two defects. Once a family of arms has been chosen, the permitted losses can be decided by a capacitated matching on its odd components. Finding a successful arm family at an unrestricted minimum remains open.

## Arms and midpoint choices

Take a simple graph G with no simple cycles of lengths \(l,2l\), where \(l\ge4\) is a power of two. Take a nonempty set A of branch sites, with \(m_a\ge2\) arms at each a. An arm at a is a path of length \(l/2-1\) starting at a and ending at its tip. The arms use no other branch site. Their vertex sets are pairwise disjoint except for their specified common starts. For every tip i allow a list \(D_i\) of at most two neighbors **off the union** of the arms. Each possible midpoint is on at most three lists.

At \(l=4\) the arms are individual spokes. In a subcubic physical graph the two list restrictions hold without trimming. For full stars at cubic branch sites, distinct branch sites must be at distance at least three. There is no requirement that tips be independent. At higher degrees one can prescribe which arms to keep and which candidate midpoint incidences to offer. Conversely, in searching for a physical subdivision one may always trim to the choices actually made, so the caps on list sizes do not intrinsically restrict what can be certified.

Make a graph J on the tips. Join two when their lists share a midpoint. A matching of J can use one common midpoint per pair. Two matched pairs cannot use the same midpoint since it occurs in at most three lists. Use the physical arms of each matched pair and the two edges to its midpoint. This gives paths of length exactly l, internally vertex-disjoint and with interiors avoiding A. Two arms at the same branch site could not have a common midpoint, since that would give a physical l-cycle. Two different matched links on the same branch pair would give a physical \(2l\)-cycle. Thus the graph on A represented by the matched links is simple. A dyadic cycle in that graph lifts to a simple physical cycle with its length multiplied by l.

## The exact cost of pairing

A component of J of even order can be matched perfectly. A component of odd order can be matched with exactly one exposed tip. For each odd component C write
\[
                E(C)=\{i\in C:J[C]-i\text{ has a perfect matching}\}.
\]
This set is nonempty. There is an elementary direct test for it.

Draw an auxiliary graph on the possible midpoint names with one ordinary edge for each two-choice tip, joining its two choices. Attach one stub at the unique choice of each one-choice tip. An empty-list tip is its own isolated component of J. The other components correspond precisely to connected groups of ordinary edges and stubs, counting only names with an incident item. Here an item is an ordinary edge or a stub.

Orient every ordinary edge toward its chosen end, with stubs assigned where they are. An even group can give even counts at all its names. Choose a spanning tree of its ordinary edges and orient edges outside it arbitrarily. Process nonroot sites from the leaves upward, orienting the parent edge to make the count even at each site. The root then has even count by the total. This includes a single site with stubs. Every even count is zero or two by the list condition, so it prescribes a pairing. Conversely a perfect pairing requires even group size.

In an odd group a tip belongs to \(E(C)\) exactly when **all** groups remaining after its removal have even size. There is always a choice. Take a stub if possible, else an edge of a cycle, else a leaf edge of a tree. The lone empty-list tip is exposable too.

## Quotas and the exact obstruction

Assign a nonnegative integer loss quota \(c_a\le m_a\) to each branch. An odd component C is adjacent to a in the assignment problem when \(E(C)\) contains a tip from a. There is a matching of J respecting every loss quota if and only if, for each family \(\mathcal X\) of odd components,
\[
             |\mathcal X|\le \sum_{a\in N(\mathcal X)}c_a .         \tag{1}
\]
Indeed a maximum matching uses a perfect matching in every even component and misses one tip per odd component. A quota-feasible matching can be augmented to a maximum one without ever uncovering a previously matched vertex. To see this directly, compare with a maximum matching. If smaller, the symmetric difference has an alternating path with one more edge of the maximum matching. Toggling it covers two more vertices and loses none. Thus it suffices to assign one exposed tip per odd component. The ordinary marriage theorem with \(c_a\) copies of a gives exactly (1), and the orientations above give a physical realization.

Equivalently for a set X of branch sites put \(f(X)\) equal to the number of odd components whose entire set of eligible branch sites lies in X. The condition is \(f(X)\le\sum_{a\in X}c_a\) for all X. This counts **forced** losses even when no particular arm is prescribed. The function f is supermodular, since each summand is the indicator of containing one fixed nonempty set.

## A finite alternative with no degree bound

Suppose all \(m_a\ge3\). Use the free quotas \(c_a=m_a-3\) and set
\[
                        \delta(X)=f(X)-\sum_{a\in X}c_a .
\]
At a one-defect minimum the following alternative holds for every such arm family.

* Some X has \(\delta(X)\ge3\), or
* there are two **disjoint** sets with strictly positive deficit.

In fact exactly when neither obstruction occurs, the free quotas can be met after increasing the quota at **one** site by two. Necessity is immediate. For sufficiency the only issue is whether all positive sets meet at one site. This is true here. Pairwise intersection alone for arbitrary set systems would not prove it.

Discard all but the inclusion-minimal positive sets. If none remain, use the free quotas. If just one remains, take any site in it. Otherwise two different minimal positives X and Y intersect properly. By supermodularity,
\[
    2\ \ge\ \delta(X\cup Y)
       \ \ge\ \delta(X)+\delta(Y)-\delta(X\cap Y)\ \ge\ 2 .
\]
Thus each has deficit one, their union has deficit two, and their intersection has deficit zero. Write \(W=X\cup Y\). Every other minimal positive Z lies in W, since \(\delta(Z\cap W)\ge1\) by supermodularity. The same argument with **any** pair shows that every pair has the same union W.

Index the minimal positives \(X_i\), and put \(D_i=W-X_i\). These sets are pairwise disjoint. Moreover no odd component counted in \(f(W)\) can have eligible branch set meeting both \(D_i,D_j\) for different i,j. Such a component would contribute a strict increase to supermodularity for \(X_i,X_j\), contradicting equality there. Hence the effect on f of removing any subcollection of the \(D_i\)'s from W is additive. The same holds for the quota sum. Each removal lowers the deficit by one. If the intersection of all \(X_i\) were empty, the resulting deficit zero would equal two minus the number of minimal positives. That would require exactly two, impossible since these intersect. Thus they have a common site. Put both additional loss units there and apply (1).

To justify descent, all other branches now have degree at least three and that one has degree at least one. A bivalent is allowed. If a leaf occurs, prune it. Its neighbor is left with degree at least two and there are other sites by the original degree-three requirement away from the leaf and simplicity. The nonempty surviving graph therefore meets the one-defect condition. Every cycle still expands at factor l. Its order is smaller than the order of G since there are actual interior sites. For rank comparison keep one connected component. Each remaining branch degree is at most the original physical degree, so its sum of degrees above two is at most the original sum. Rank cannot rise and order breaks a tie. This proves the alternative at a minimum. The same exclusion holds at a two-defect minimum, where more loss placements are also allowed.

For example at a two-defect minimum there is a further obstruction whenever \(\max_X\delta(X)\le2\). Add **two global slots** reached by all odd components as well as the original branch quotas. The marriage condition now holds by that maximum bound. The two extra losses can be placed at any eligible tips. The output has total deficit at most two. An isolated vertex would need at least three losses above its free quota, and a leaf can be pruned as above. Thus \(\max_X\delta(X)\ge3\) is necessary there. One can also use two named quota increases of two each if no spoke from one of those sites is compatible with a spoke from the other. Their two possible leaves cannot then be adjacent. Pruning leaves preserves a nonempty two-defect graph as in the [cover test](double_cover.md#projection-at-the-finite-threshold).

At full cubic stars the free quotas vanish. In the one-defect case at most one odd component always gives descent. With exactly two odd components descent also follows if a branch site has an exposable spoke in each. These conclusions concern a fixed set of stars. A spare arm omitted at the beginning may instead be removed from the physical footprint, which can enlarge other lists. In particular the full-star test is sufficient but not necessary for a subdivision allowing one bivalent branch.

## A genuine obstruction to using only lengths two and four

The following countermodel rules out an unrestricted argument based solely on finding either uniform length in every cubic graph that survives the square and octagon tests. Start with any simple cubic graph of girth at least five, for example the Petersen graph. Replace every vertex by a triangle with a different corner for each original incidence, joining the new corners by the original edges. Call the result H. Every cycle outside a single triangle traverses the visited triangles just once by the three-edge boundary. It projects to a simple cycle of length at least five and has physical length at least ten. Thus H has neither squares nor octagons.

There is **no** subdivision in H of a nonempty simple graph of minimum degree two with at most one bivalent in which all edges have length two, or all edges have length four. Let s be the number of branch sites, counting the possible bivalent branch. Then \(s\ge4\). Any trivalent branch uses all its edges. In its triangle each of the other two corners must therefore be an interior site, since branch-to-branch edges have length at least two. Each such corner must continue along its joining edge because closing the triangle would put a triangle inside the subdivision. Thus two of the three exits at every full branch spend an initial triangle edge.

No donor edge can pay for two of these initial edges. Otherwise it joins two full branches by an exit of this kind at each end. With just one joining edge the physical length is three. With at least two joining edges there is at least one additional triangle edge between them and the length is at least five. Neither case has length two or four. Hence the number of donor edges is at least \(2(s-b)\) where \(b\le1\) counts bivalent branches. This exceeds \((3s-b)/2\) since \(s>3b\), impossible.

Such H already has a different valid descent by collapsing every triangle and using one internal edge per visited triangle. The obstruction is to fixed paths representing each donor edge, not to choosing the internal passage depending on the two incident edges of the cycle. No example here avoids every physical power. A [separate three-connected triangle-free obstruction](uniform_obstruction.md) defeats all the uniform powers of two above one on 42 sites, while containing a sixteen-cycle.

## Testing what the four-edge condition adds

For comparison, in a square-free cubic graph the exact length-two version with one possible bivalent is equivalent to a nonempty independent set S with at most one site having an odd number of S-neighbors. Necessity follows since adjacent branches cannot use the edge between them, yet at least one would have to use all three incident edges. Thus the branches are independent, and all midpoint counts are zero or two after omitting at most one incident edge in total. Conversely drop one incidence at the possible odd site. Pairing the remaining neighbors there and elsewhere gives the claimed subdivision. The independence ensures that no midpoint is itself a branch. Square exclusion ensures simplicity.

The [50-site control](check_uniform_arms.py) is 3-connected, cubic, triangle-free, square-free and octagon-free. Its binary adjacency matrix is nonsingular. For each unit right side the unique binary solution has at least nine nonisolated sites in its induced support, so this graph has **no** eligible length-two subdivision. In contrast take full stars at \(0,1,5,28,31\). The tip components have orders \(1,2,2,2,2,2,4\). The single loss is at tip 49. The resulting donor has one bivalent and three squares, and the [receipt](check_uniform_arms.txt) lists its seven disjoint four-edge routes and one lifted sixteen-cycle.

Run the following with Python 3.10 or later and assertions enabled.

~~~sh
python -B check_uniform_arms.py
~~~

The checker uses the supplied edge list, eliminates over the binary field, checks each pair deletion for connectivity, constructs the physical links and checks all three square lifts. It also compares the parity rule with all 50,911 matchings on 6,373 list systems of one through six tips on four midpoint names, up to tip permutation. It tests the deficit alternative for multisets of up to five nonempty eligibility neighborhoods on four branches with zero or one free unit per branch. These are finite controls. They do not establish that some admissible choice always exists.

## Remaining problem

At a genuine minimum the obstruction applies to *every* arm packing, at *every* allowed power and for every admissible trim. The argument does not require upper bounds on maximum degree, the order of the ambient graph or the number of distinct branch sites. To get a general descent one would have to exploit the joint restrictions over all choices or obtain a different physical representation. In particular the absence of short cycles by itself does not supply the arm packing or validate identifications of midpoints.
