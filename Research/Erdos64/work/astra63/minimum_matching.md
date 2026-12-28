# A fixed pairing at a minimum four-port linkage

The [every feasible pairing theorem](every_feasible_steps.md) strengthens this finite statement. The matching is fixed in the conclusion. Its proof uses [the one-fixed, one-movable lemma](movable_gcd.md) and [the two-spare theorem](fixed_two_spare_step.md). It modifies the [paired shore proof](paired_shore.md), in which the congruence could use either matching of a split. The new proof does not require a lower bound for a comparison minimum.

Let K be a finite simple 2-connected graph with four bivalent vertices, called ports, and all other vertices cubic. Suppose K has no square or octagon, and every nonempty set avoiding the four ports has at least three edges to its complement. A linkage for a pairing of the ports consists of two **vertex-disjoint** simple paths between its respective pairs. Its price is the sum of the two lengths. Call a pairing good if it has at least two prices and the gcd of all its price differences is one or two. A missing pairing is not good.

**Minimum matching theorem.** Partition the four ports into two left and two right. Minimize total length over both possible linkages between the left and the right. The actual pairing of **any** minimizer is good on its own.

Consequently at least two of the three pairings are good. Indeed any two pairings are the two allowed choices of some split, and at least one of these is realized by 2-connectivity and Menger's theorem. In particular, given a fixed pairing of exterior returns, one can choose a *different* good pairing and then vary its total without changing it. No conclusion is required for the third pairing.

## Minimum rails

Fix a minimizer P,Q oriented from left to right, numbering vertices on each rail by distance from its beginning. Suppose some integer \(g\ge3\) divides every difference of prices on its **own** pairing. A constant menu is included. Each rail vertex has exactly one further incidence, also at its end vertices. For a path between two sites on one rail, disjoint internally from both rails and using no rail edge, let h be its length and x the absolute coordinate gap. Then
\[
             1\le x\le h,\qquad g\mid h-x,\qquad
             h+x\notin\{4,8\}.                                      \tag{1}
\]
Indeed it may replace its interval with the other rail unchanged, or close to that interval. There is no same-rail chord. An off-rail site with two neighbors on one rail would have \(h=2\), forcing \(x=2\), a square.

A rung joins the two rails with no interior rail site. Two disjoint rungs, of combined length H and sum of the two absolute rail gaps D, give
\[
 H+D\notin\{4,8\},\qquad
 D\le H\quad\hbox{when the two orders are opposite}.                \tag{2}
\]
In the latter case route each initial rail segment along its selected rung, then along the final segment of the other rail. These paths are disjoint and give the *other* pairing. We use only minimality across the split here. There is **no divisibility test** on \(H-D\).

### Off-rail cycles

Take a component F outside the two rails, and remove its bridges. Each nonsingleton remaining component B is 2-connected by the degree bound three. It has at least three bivalents by the cut hypothesis, each corresponding to an edge from B to a rail or to a bridge of F.

Three direct contacts to one rail are impossible. In order \(i<j<k\), write their sites of B as u,v,w. Every simple u,v path in B has length \(j-i-2\bmod g\), and similarly for the other pairs by (1). A simple u,w path in B through v exists by 2-connectivity, giving
\[
        k-i-2\equiv(j-i-2)+(k-j-2)\pmod g,
\]
a contradiction. If F itself is a nonbridge block, it therefore has three or four bivalents. Some two meet the same rail, and their path prices cannot have one residue by the two-spare theorem, since B is square-free.

If F has bridges, each side of every bridge reaches **both** rails. Indeed each such side contains a leaf of the tree of its bridge components. A singleton leaf sees both rails by the preceding square test. A nonsingleton leaf has at least two direct rail contacts. If all are on the same rail then there must be exactly two, and the two-spare theorem at these contacts applies again with just the bridge site spare.

For a remaining nonsingleton B choose a bridge site u of B. For each other bivalent v choose a rail foot on its outgoing edge or branch, and choose a foot on that same rail via the bridge at u. The approach branches are disjoint by the tree structure and the feet distinct by the single spare incidence. Thus all u,v paths in B have a single length residue by (1). This holds with u fixed for every v, contrary to the one-fixed, one-movable lemma. Consequently every F is a tree, and not a singleton since that would require two contacts to the same rail.

### Tree calculation with no modulus on reversed pairings

A leaf of F has one contact to each rail. A tree site of degree two has one contact to one rail, and a fork of degree three has none. On a path in F starting at a leaf put both its rail coordinates at zero. Sites separated by t tree edges and contacting one rail have \(h=t+2\) in (1). Descriptions of coordinates below use distances or a reflected rail for (1). Whenever (2) is used for its order condition, both possible signs in the **actual** oriented rails must be respected.

There cannot be four consecutive degree-two sites after a leaf.

* At position 1 a contact, say to P, must have absolute coordinate 3. At position 2 a P contact would be at distance 3 from that one, hence at zero or absolute coordinate 6, impossible. A Q contact has absolute coordinate 1 and \(g=3\) by (1) at \(h=4\).
* At position 3 a P contact must have absolute coordinate 2, by comparison with the leaf and position 1. The rung between the contacts at positions 2 and 3 has cost 3. With the leaf rung of cost 2 the gaps sum to 3, an octagon. Thus a contact at position 3 is on Q. Its coordinate is twice the negative of the position-2 coordinate by the gap 3 and comparison with zero.
* At position 4 a contact has absolute coordinate 3 or 6. This cannot be at the requisite gap 2 or 5 from the P contact at position 1, nor at gap 3 from the Q contact at position 3.

These tests prohibit a second leaf at positions 2, 3, 4 after degree-two intermediates, since each leaf must supply both contacts. Thus a path component has exactly two sites.

If F has a fork, choose one having two pendant branches, rooting at any leaf and taking a final fork. Let r and s count the degree-two sites of the branches, \(0\le s\le r\le3\). The distance between the leaves is \(d=r+s+2\). Put the first leaf at the two origins.

If \(r\ge1\), normalize the first P contact to coordinate 3 by simultaneous reversal of the rail coordinates if necessary. Let x,y be the opposite leaf coordinates on P,Q. Equation (1) gives
\[
      |x|-|x-3|\equiv1\pmod g.
\]
As \(x\ne0,3\), either \(x=2\), or \(x<0,\ g=4\).

* If \(r\ge2\) then \(g=3,\ x=2\) and \(d\equiv0\bmod3\), hence \(d=6\). Reverse the Q coordinate alone for the following same-rail calculations if needed, so the position-2 Q coordinate is 1. Then \(|y|-|y-1|\equiv2\bmod3\), forcing \(y<0\). For \(r=3\) the next contact is at \(-2\), giving \(|y|-|y+2|\equiv0\bmod3\). This requires \(y=-1\), impossible since \(|y|\equiv d+2\bmod3\). Thus \(r=s=2\). At the opposite leaf the first contact is at distance 3 toward and past the first leaf's coordinate on its rail, because the far-leaf coordinate relative to that origin must be 2 after orienting that first contact positively, by the same x calculation. If this contact uses P it is at \(-1\), at gap 4 from 3 when h is 6. This violates (1). If it uses Q then \(y=-2\), and its coordinate is 1, already occupied.
* If \(r=1\) and \(s=1\), then \(d=4\). The choice \(x=2\) closes an octagon with \(h=6\). The negative case has \(g=4\) and \(|x|+3\le5\), so \(|x|=2\) by (1), again impossible.
* If \(r=1,\ s=0\), then \(d=3\). A negative x has \(|x|+3\le4\), so \(x=-1\), closing an octagon with the first P contact at 3. Thus \(x=2,\ g=3\) and \(|y|\in\{2,5\}\). At 2 the two leaf rungs give an octagon. In the actual orientation with first contact 3, \(y=-5\) violates minimality on the two leaf rungs, of cost 4 against gap sum 7. For \(y=5\) use the rung from P coordinate 3 to Q coordinate zero via the first branch and leaf, and the opposite leaf rung. They are disjoint with reversed orders and cost 5 against gap sum 6.

The remaining \(r=s=0\) gives \(h=4\) between leaf contacts on either rail, hence gap 1 and \(g=3\). From a third leaf via the remaining branch of the fork, the distances to the two indicated leaves are equal. On P the absolute gaps from its coordinate to those two consecutive coordinates differ by one, violating (1). This proves that every off-rail component is a single edge.

## Moving a two-leaf component

Every rail position now belongs to a direct rung of cost 1 or a leaf rung of cost 2. These rungs give a bijection between the positions of P and Q. For a two-leaf component the two P contacts have gap 3 by (1), as do the two Q contacts. Their two rungs cannot be reversed, as that would cost 4 against gap sum 6 by (2).

Use relative coordinates so these rungs have contacts \((0,0)\) and \((3,3)\). On P replace the length-three interval from 0 to 3 by the length-three path through both leaves and their edge. This is a new **minimum linkage of the same pairing**. Therefore the whole preceding component classification applies to it. The former P sites at 1 and 2 now form an off-rail edge. They must be the whole of their component. Hence both were direct rungs in the old linkage, and their Q coordinates have gap 3 by (1) in the new linkage. The analogous replacement on Q, made **separately** from the original linkage, shows that Q positions 1 and 2 also belonged to direct rungs in the original linkage.

Direct rungs have the same order on the two rails. Otherwise the sum of gaps is at most 2, giving a square. So the P positions 1,2 have direct images \(a,a+3\) on Q. Neither image equals 0 or 3. If \(a<0\), comparison with the rung at 0 gives \(1-a\le3\). If \(a>0\), comparison with the rung at 3 gives \(1+a\le3\). Thus \(a\in\{-2,-1,1,2\}\).

* For \(a=-1\) the direct Q position 1 is strictly between the images of consecutive direct P positions, impossible. For \(a=1\) use Q position 2.
* For \(a=-2\) there is a direct edge from P position 2 to Q position 1. Join it to P position 0 along P, then through the two leaves to Q position 3 and back along Q. The simple cycle has length \(1+2+3+2=8\). For \(a=2\) reflect both position sets about their midpoints.

Hence there is no two-leaf component. All rungs are direct, so the order-preserving bijection gives a square from any two consecutive rungs. Both rails have at least two vertices, as their terminal sets are disjoint. The contradiction proves the minimum matching theorem.

## Audit of the scope

* Minimum is over both pairings of one split. The congruence assumption is only for the actual pairing of the chosen minimizer. Even if minimizers tie across pairings, a rung reversal uses only the weak inequality in (2). The equal-price leaf exchange on one rail uses no reversed pairing and keeps all four prescribed endpoints.
* Every component argument is repeated only at a linkage which still minimizes over the same split. The two leaf exchanges never have to coexist. Other unselected edges of K may remain unused.
* All lengths are physical. An exterior pairing is forbidden because it would give two circuits with the exterior. It is never used as an actual single-circuit substitution. The claim says nothing about prescribed disjoint paths staying shortest after changing a second shore.
* The cut condition on port-free sets is used at the cyclic components. The [two-rail example without it](paired_shore.md#scope-and-controls) has only one total on the whole crossing split. Gcd two is possible for a bipartite shore. A cofacial planar four-port graph can entirely miss one pairing. See the independent controls in [the checker](check_minimum_matching.py) and [receipt](check_minimum_matching.txt).

The proof above is independent of the finite check. In particular its tree step neither assumes congruence of the two different pairing menus nor invokes a bounded order test for K.
