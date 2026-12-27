# Comparing the two rungs on either side of a unit

This is a finite addition to the [maximum-passage argument](cut_clock.md#a-separate-finite-restriction-on-inactive-runs). Its purpose is to use a pair of **different** physical shores where the two-price test on a single shore leaves only one usable even length. No bound on the order of a shore is needed.

## Geometry and a local comparison

Consider n aligned positions on two disjoint unit paths. At position i, numbered from zero, the two rail vertices are joined either by a unit edge or by a connected private region \(K_i\), using one edge into each of two distinct ports. The regions miss both rails and each other. They have degree two at each port and at least three elsewhere, counting only edges inside the region. Let \(A_i\) be the set of physical crossing lengths including both attaching edges, or \(\{1\}\) at a unit. Different choices at one position are alternatives. Dyadic exclusion implies
\[
        p+q+2(j-i)\notin\mathcal D
        \quad(i<j,\ p\in A_i,\ q\in A_j),                      \tag{1}
\]
where \(\mathcal D=\{4,8,\ldots\}\) consists of powers of two. The two selected paths and the two rail segments form one simple cycle. No assumption about other edges is needed.

At an order minimum among unrestricted counterexamples or at the [one-defect minimum](terminal_comparison.md#exact-reduction), a unit with two neighbors has two nonunit neighbors by square exclusion. If these are at i and \(i+2\), then
\[
                     (A_i+A_{i+2}-4)\cap\mathcal D\ne\varnothing.       \tag{2}
\]
Identify the first ports of the two regions, and separately their second ports. Keep no other sites. This reduces order strictly since the regions are disjoint and the rails are omitted. The only possible duplicate is the edge between the two identified points. Delete one copy if necessary. Both merged sites have degree at least three even then, since their initial degrees add to four. There are no loops and all remaining degrees are unchanged. A dyadic must switch between the regions, using both merged sites. It gives precisely two simple port paths with total length a power, since a cycle confined to either original piece was already forbidden. A direct edge between the merged sites can be taken from a piece supplying it. The removed four attaching edges explain the shift.

For later use, in a nonunit region write \(M_i=A_i-2\) for its internal lengths. At either order minimum \(M_i\) contains a power at least four, except possibly at one position for the unrestricted comparison. Identify the two ports, removing a loop and collapsing duplicate edges. With no adjacency or common neighbor this gives one site of degree four. With a common neighbor, unique by square exclusion, the merged site has degree three and that neighbor loses one incidence. With adjacency the merger has degree two if the ports have no common neighbor. If adjacent ports share a neighbor, a simpler comparison works at the same size. Delete both ports. Their common neighbor retains degree at least one since it had degree at least three. If it becomes a leaf remove it too. Only its remaining neighbor could then be bivalent, and there is a remaining vertex since the piece had no other deficiency. With the ports deleted the entire remainder cannot have been just their common neighbor, by its original degree. Thus this case already gives a smaller one-defect graph. The resulting graph has at most one bivalent. To use unrestricted minimality, double it at that bivalent when needed. There is no crossing simple cycle through a single identified point of two copies. As the tested regions are disjoint, all but at most one fit this strict order test. The forced dyadic opens between the old ports because any same-side choice gives an old dyadic. In the duplicate case lift the merged edge from whichever end is needed, or obtain an old cycle.

Similarly every nonunit offers a power in \(A_i\), with at most one exceptional region at the unrestricted comparison, by adding a bivalent adjacent to both ports and if needed doubling at it. There are enough omitted vertices at the one-defect comparison since both rails are omitted. At the unrestricted comparison the stricter size test \(2|K_i|+1<|H|\) covers both operations, and can fail at most once for \(n\ge2\). If either comparison at a licensed size had no required path, the resulting simple dyadic-free graph would be a strict descent. The counting arguments below state their own exact menu assumptions and do not need minimality.

## When reverse distances give distinct integer positions

The next observation works separately on either parity. For a price q at j define
\[
                      Z(j,q)=j-\lfloor q/2\rfloor.
\]
For this observation take finite sets of prices satisfying (1). Suppose there is a witness \(i\le j,\ p\in A_i\) with
\[
                         p+q-2(j-i)\in\mathcal D .              \tag{3}
\]
The two prices have the same parity. If its image equals that of an earlier price r of this parity at k then \(r=q-2(j-k)\). **It is impossible that \(k<i\)**. In fact (1) for k and i would give the very power in (3), using r and p. Hence to know that an image is new among all earlier prices of this parity one only needs
\[
                    q-2(j-k)\notin A_k\qquad (i\le k<j).       \tag{4}
\]
Conversely these exclusions are necessary. This is a test on actual prices on short intervals, applicable even when the regions have unbounded size. At the same site different prices of a fixed parity have distinct images.

Now use even prices. Write
\[
             E_i=\{p\in A_i:p\text{ even},\ (p+A_i)\cap\mathcal D\ne\varnothing\}.
\]
All these local prices give different images across and within positions, taking \(i=j\) in (3). At an internal unit \(i+1\) also accept the following witness across it:
\[
 \begin{aligned}
 p\in A_i,\quad q\in A_{i+2},\quad
 p,q\text{ even},\quad p+q-4\in\mathcal D,\qquad
 q\notin E_{i+2},\quad q-4\notin A_i .                       \tag{5}
 \end{aligned}
\]
This gives a further image \(i+2-q/2\). The check at the intermediate position is automatic since its only price is odd. The check at i explicitly prevents the possible collision that would rely on using the same region twice. The exclusion at the right endpoint prevents double counting one local price there. All these added images can be used **simultaneously in the count**, including at units two positions apart. Indeed (4) excludes every earlier occurrence, and each right endpoint is associated to just one unit. They are not being traversed simultaneously on a cycle.

An easy sufficient condition in (5) is a common power \(D\ge4\) in \(M_i\cap M_{i+2}\) when both neighboring E sets are singletons, each a power. Take \(p=q=D+2\), which is not a power. If \(q-4=D-2\) were in the first set of physical prices, it would be a companion of \(D+2\) there, impossible. More generally it suffices to have any even witness for (2) with both prices outside the respective E sets. Failure of the last exclusion would give p a companion.

## A finite bound with unbounded crossing prices

Assume \(q\le2i+C\) for all \(q\in A_i\), \(C\ge1\) an integer. Assume all but at most one nonunit give a power of two in \(A_i\). This is the situation of the [initial ladder](cut_clock.md#a-separate-finite-restriction-on-inactive-runs) in the maximum-passage comparison. Choose one such primary price per nonexceptional nonunit. Assign the images of these prices to their own positions.

* Assign one image from (5) to every unit where it is possible.
* Match remaining units to unused **local** prices in the E sets at either adjacent position. Each price at a position has capacity one. Write h for the number of unmatched units after a maximum matching. An exceptional nonunit with no primary can still supply any of its local prices to this matching.

Then
\[
                      n\le2560\bigl(h+1+\lceil C/2\rceil\bigr).            \tag{6}
\]
In particular small growth offset and small matching loss cannot coexist on long ladders. This improves the earlier test of the preceding rung only. The shifted witnesses in (5) use information from two separate physical regions.

To prove (6) put \(c=\lceil C/2\rceil\). All assigned images are distinct in \([-c,n-1]\). They do not exceed the positions to which they were assigned. Indeed an assignment from the right uses a nonunit even price at least four and moves the image back by at least two. At a primary site the displacement is exactly half its price. For m assigned positions the difference of their sum and that of their distinct images is at most \(m(n-m+c)\), by using the largest possible positions and smallest possible images. This is at most \(n(h+1+c)\).

Suppose \(n\ge512\), since smaller n satisfy (6). Let S be the largest power of two at most \(n/32\). Let t count the primary prices whose value is at least S. Keep all smaller primaries and units, leaving at most \(t+1\) holes. The [aligned estimate](mixed_aligned.md#counting-lemma), also proved in [the marker argument](marker_lift.md#a-self-contained-bound-for-inactive-runs), gives
\[
                          n\le14(t+1)+8S+6.
\]
Hence \(t\ge n/20\). Since \(S>n/64\), the primary displacements alone sum to more than \(n^2/2560\). This proves (6).

## Scope and controls

The following three-position menus distinguish the tests. Use a unit in the middle and \(\{4,7,9,10\}\) on both sides. Each E set is just \(\{4\}\). The old single-rung test cannot fill the middle. The two copies of 10 satisfy (5). If the right menu is changed to \(\{4,9,31,34\}\), the paired even sets are unchanged and (2) still holds via 4,4, but (5) fails. Both examples satisfy (1). For a collision if (4) were omitted, take the singleton menus 8, 1, 12. The outer comparison gives 16 after subtracting four, but the two even prices have the same image. Counting them both would reuse the left region. These are arithmetic controls only. They do not exhibit full cubic regions.

The remaining issue is to force (5) or another usable additional price often enough. The comparison (2) alone does not give the required parity or protect against coincident images. The lemma gives no upper bound on the initial offset in an arbitrary finite minimum.

[Checker](check_reverse_rungs.py) and [receipt](check_reverse_rungs.txt). The tests use both parities, including collisions at overlapping intervals. The general argument is written.

~~~sh
python -B check_reverse_rungs.py
~~~
