# One hub, three offsets and four-terminal restrictions

2 January 2027 UTC. **Finite theorem, original minimum only.** This comparison is complementary to [V891's nonlocal matching](https://github.com/EvanDashRust/Conjecture-Killers/blob/8f512f870981377429b7d546f2f13ed662e860d4/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-891.md). A matching can force a complicated alternating system. A mixed identification and repair at **one** hub forces just one original simple path. This note does not assume the physical seam graph is free of its separate shifted internal witnesses.

## 1. Exact Boolean test

Take a finite simple dyadic-free graph F with a set S of at least three real sites of degree at least two, all other sites of degree at least three with at most one bivalent. Assume \(|F|+1<N\). No claim is made that F is itself a minimum. Choose \(b_x\in\{0,1\}\) independently on S. Put \(Z=\{x:b_x=0\}\). Identify the zero sites with one new hub h. For every one site retain that site and add its edge to h. All other edges are retained with their new endpoint labels. When Z is empty use a fresh h.

Before simplification, the new graph is simple precisely when
\[
                d_F(x,y)+b_x+b_y\ge3\qquad(x\ne y\in S).               \tag{1}
\]
A loop is an adjacent zero pair. A duplicate is a common foot of two zeros or an adjacency between a zero and a one. This accounts even for a common foot in S. The hub has degree at least \(2|Z|+|S-Z|\), every remaining selected site gains one, and the other stars are unchanged. The order is \(|F|+1-|Z|<N\).

A new simple dyadic uses h. In the case of a passage that opens at the same true zero site at both ends, it was an old dyadic and is impossible. A repeated edge to a one site cannot occur. Hence the exact witness criterion under (1) is
\[
 \exists x\ne y\in S,\quad
 P\text{ simple in F from x to y},\quad
 P^\circ\cap Z=\varnothing,\qquad |P|+b_x+b_y\in\{4,8,16,\ldots\}.        \tag{2}
\]
The converse uses the corresponding hub incidences and the indicated P. Interior visits to one sites are allowed. Thus every sign vector violating neither (1) nor the negation of (2) would give a forbidden smaller graph.

For each pair and each \(r=0,1,2\), collect the inclusion-minimal sets of interior S sites among paths with price plus r dyadic. If one such set is B, forbid the conjunction of \(b_x+b_y=r\) and \(b_z=1\) for all \(z\in B\). This is exact along with (1). It suffices to use inclusion-minimal sets because a path with more such visits gives a weaker clause. If all distances within S are at least three, uniform independent signs give the necessary covering inequality
\[
              \sum_{x<y}\sum_{r=0}^2
                    \sum_{B\ \text{minimal for }x,y,r}
                      \binom{2}{r}2^{-2-|B|}\ \ge 1 .              \tag{3}
\]
It is a union bound, not an independent probability model for the possible paths. For shorter distances, include the failure events from (1) or work directly with the clauses. [offsets.py](offsets.py) implements the exact bivalent version.

**Seams.** Use F equal to the base with the actual subdivided seam sites in V891. First settle the base question. If F itself is dyadic then the old internal shifted-cycle alternative applies. Otherwise take S to be all the subdivision sites. A sufficient guard here is deleted order at least \(2q+2\) when \(2q\) sites were introduced. If only one unit of slack is available, omit the all-one trial. Define a local path to join the two sites of one seam **without any other seam-site visit**. In the absence of conflicts between different seams, test each seam separately. Choose its two bits to meet (1) locally and avoid every local path at the resulting offset. If each seam has such a choice, the combined choice forces one path in (2) involving two or more seams. Its price is at least their minimum true distance T in F. If its endpoints lie in the same seam but it passes another, its price is at least \(2T\). Neither conclusion uses a uniform parity on the local menus. Failure of the individual choice is a local obstruction that must be kept.

## 2. Four actual feet and the six triple patterns

Suppose F has four distinguished vertices, each of degree at least two, and every other site is full. Still require \(|F|+1<N\) and dyadic avoidance. This applies to a genuine band left by removing two disjoint real seams when the four remaining attachment sites are distinct, all other ordinary incidences are retained, the interior contains no defect and the stated order and degrees are met. The four feet need not be mutually far.

Use the test on **any three** of these four. The remaining one may be the sole bivalent. For a pair of feet define a three-bit mask m. Bit r, of weight \(2^r\), is set if some actual simple path between them, plus r, has price \(1,2,4,8,\ldots\). Including one and two accounts for the conflicts of (1). This time allow **all** visits at the other feet. The masks are a necessary relaxation and can overcount witnesses by including a folded-away site.

On each triple every assignment must hit a flagged sum at one pair. Up to permuting its three edges the inclusion-minimal triples of masks are exactly
\[
                (0,0,7),\quad(0,3,6),\quad(1,2,6),\quad
                (2,2,5),\quad(2,3,4),\quad(5,5,5).
\]
Here inclusion means bitwise inclusion after some permutation. A numerical sort followed by coordinatewise inclusion is insufficient. For example (2,5,6) blocks although that quick test can reject it.

The simultaneous four-triple condition on the six edge masks has **28,717** solutions among the \(8^6\) labelled arrays. It has 429 inclusion-minimal labelled solutions and **30** orbits under permutations of the four actual sites. Their numbers by total flag count are

| Flags | 6 | 8 | 9 | 10 | 12 |
|---|---:|---:|---:|---:|---:|
| Minimal orbits | 1 | 4 | 12 | 11 | 2 |

A complete finite verification is in [check_four.py](check_four.py), with the 30 representatives in [the receipt](check_four.txt) in order 01,02,03,12,13,23. For each of 512 triple arrays test all eight assignments, then test the four restrictions of each six-edge array. Independently take the 32 possible triple/assignment requests and form the sets of three flags each requests. A failing array has complement containing one such set. Upward propagation on all 18-bit masks gives exactly the same labelled list. Minimality is tested by deleting one set bit and the orbit computation checks restoration of every minimal labelled array by all site permutations. This is an exhaustive theorem about the masks, not a claim that the arrays are graph-realizable.

In particular at least six flags are needed. With at most seven, a matching of two disjoint pairs carries **all three offsets on each**. The remaining flags can be absent. If the feet are named \(a,b\mid c,d\) and all four across pairs have mask zero, both return pairs ab and cd have mask seven. More strongly, each required return at every offset can avoid either one **prescribed** opposite foot separately. Apply the appropriate triple with the opposite foot merged. For a locally conflicting chosen return pair the price-one or price-two conflict path can involve the opposite foot only if it creates a forbidden across flag, and otherwise the assertion follows from (2). Do not infer a path avoiding both opposite sites together.

## 3. An independent simultaneous linkage test

Still assume all four across masks vanish. For a pairing M into two across pairs, close each pair by one of identification, a direct edge, or a fresh two-edge passage, with costs 0,1,2 respectively. Allow at most one two-edge passage. Every old distinguished end is repaired and at most one new bivalent occurs. Order is at most \(|F|+1<N\). A loop or duplicate within one pair is impossible by its zero mask. With both pairs identified, two previously different edges between the pairs can become parallel. This case records two disjoint actual unit paths in an alternate pairing, of total price two. In fact the only possible such edges are the two return edges ab and cd, as all cross adjacencies are excluded. All other choices are simple.

No simple dyadic can be explained by only one added turn, since that would give a flagged across path. A traversal aligned at an identified site counts as no turn. If only one turn is used, any aligned site of the other pair lifts to one old site on the path and does not change the price. Thus there must be two real turns. Opening gives **two vertex-disjoint actual paths** in F on the four ends, using the matching of returns or the other across pairing. No other exposed foot occurs internally. The sum of their prices plus the two connector costs is dyadic. This argument is valid although independent maxima at the two pairs might intersect.

Let B denote the sum menu of such simultaneous return paths and \(A_1,A_2\) the sum menus for the two across pairings. Then for each \(i=1,2\) and each \(r=0,1,2,3\),
\[
               ((B\cup A_i)+r)\cap\{2,4,8,16,\ldots\}\ne\varnothing .
\]
Use the opposite across repair matching. Price two is relevant only for the double identification. If one pairing cannot occur as disjoint paths, B alone must supply all four shifts. If the return pair cannot occur disjointly then both across pairings must supply the shifts. These alternatives are distinct from the separate count of pair menus.

At a common actual seam with two real edges between the corresponding pairs, paths in disjoint adjacent bands on opposite sides close at the sum of their prices plus two. Consequently for complementary offsets \(r,2-r\) the two actual return lists cannot hit the **same** power after those shifts. A matching exponent gives a simple cycle of twice the power. Different comparisons need not use the same exponent. This distinguishes a true disjoint overlap from an arbitrary coincidence in abstract lists.

## 4. Verification and scope

[check_offsets.py](check_offsets.py) compares exact path-mask feasibility to literal hub formation and cycle enumeration, including three cases where a blocked interior visit matters. [Its receipt](check_offsets.txt) is separate from the four-site mask enumeration. [check_four.py](check_four.py) also tests the alternate-pair lifts and duplicate-edge exception in explicit small graphs. Several use low-degree sites and test only the geometry.

None of these tests proves the local flags absent in a true receiver. The surviving case includes returns with complementary offsets realized at different powers and disjoint alternate pairings of very different costs.
