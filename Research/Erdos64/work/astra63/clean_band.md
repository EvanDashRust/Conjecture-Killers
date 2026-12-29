# Exact local linkages on clean height bands

29 December 2026 UTC. A local restriction on the two-rail problem in [narrow pricing](narrow_prices.md). We state the needed height and incidence premises explicitly. No comparison on an artificial graph built by contracting a slot to a bare edge is used.

Let R be a finite simple 3-connected skeleton with two disjoint marked edges e,g. A linkage in the remaining graph consists of two vertex-disjoint paths from the two e ends to the two g ends, in either pairing. Every unmarked skeleton edge is either a bare physical edge or has a nonconstant menu of positive integer prices. Choices on distinct edges of a simple linkage are independent. Assume the bare graph contains no square or octagon.

Choose a linkage P,Q realizing the greatest total physical price. Orient both rails from e to g. Consider a pair of interior subintervals, one per rail, on each of which all steps are bare. Suppose there is an integer height f on these sites and on every component off the two rails under discussion, satisfying the following.

* Every forward rail step in the intervals raises f by one.
* On each other edge used below between these sites, including a contact edge of a component, the absolute difference of f is at most one on a bare edge and zero on a nonbare edge.

The two intervals together form the band. A direct connection with both ends on rails is local if its ends are in the band and the height hypothesis holds. A component off the two rails is local if **all** its rail contacts are in the band and the height hypothesis holds throughout it, including its contact edges. Other connections and components are called exterior here, even when they just miss the specified height hypothesis. No claim is made that these intervals extend all the way to the ends of the two rails.

## 1. Exact returns

Every change within the band using local connections and preserving the two through paths, possibly exchanging their downstream tails, leaves the same total physical price. In fact the sum of endpoint heights minus start heights is unchanged, and lower bounds the cost even in a changed pairing. On the original rail pieces equality holds. Maximality thus gives equality in every step, so each substituted edge is bare and raises the height by exactly one. In particular a same-rail return between two different sites, internally in one local component, has every edge bare and has price equal to its span. There is no local same-rail chord.

If two vertex-disjoint P,Q rungs with interiors off both rails have P tips in increasing order but Q tips in decreasing order, we can cross on them and exchange suffixes. When the rungs are local, the sum of the two gaps therefore equals the sum of their lengths. In particular two direct local rungs cannot cross. They would be bare with both gaps one, giving a square.

## 2. Local components have only two internal vertices

Consider one local component C. It has at least three distinct contacts by 3-connectivity, since all four marker ends are on the rails. As in [the fixed pairing proof](unbounded_pairing.md#1-a-component-away-from-both-rails) there are at most two distinct contacts on each rail. Three tree distances between leaves cannot all agree with the corresponding distances on a line. In applying that argument, all paths whose lengths are compared have just been shown bare. No vertex off the rails has two neighbors on one rail, since that would give a two-step bare return closed by its two-step span.

### Two contacts on P and one on Q

Use the two P contacts as ends of the graph F consisting of C and its P incidences. Every vertex of F lies on a path between these ends. Otherwise a component hanging off the terminal block chain at one joint would have no other possible outside neighbor except the single Q contact q. All F edges are therefore bare and the heights rise by one on every terminal traversal. Any internal bivalent in F has an edge to q. This edge can be nonbare only at level \(f(q)\).

In a nonbridge block of F all passages between its chain contacts have equal length. The [constant-price observation](bipartite_pairing.md#no-nonbridge-block) yields two disjoint pairs of internal bivalents, with a common neighbor in F per pair. They are bivalents of F, since all its vertices are in the terminal chain and the exhibited bivalents are internal even to that block. They arise as first and last internal vertices of two constant passage branches of equal length at least three. Thus the heights agree within each pair, and are **different** for the two pairs. At least one pair reaches q by two bare edges, giving a square. Consequently F is a path. All internal heights on that path must be within one of \(f(q)\), so there are at most three internal sites. Lengths two and four give a bare square or octagon respectively. Thus C consists of one edge, with P contacts at gap three and both sites incident to q.

### Two contacts on each rail

Any incident edge from C to either rail now occurs in a same-rail return, so it is bare. Suppose C has a nonbridge block D. Project each rail contact to the sites of D reachable by entering C and stopping at the first hit of D. For each rail's pair, distinct chosen projections a,b force **all** a,b paths to have the same bare price, using disjoint approaches to these different sites. Moreover all edges of D then are bare since each lies on such a path. As in [the projection argument](bipartite_pairing.md#no-nonbridge-block), the union of the projection sets from that rail has size at most two. If both rails project each to just a singleton, the remainder of D and its hanging parts have only two possible neighbors, impossible. Otherwise the four projected sites in total leave at most two bivalents of D outside a,b, contradicting the constant-price observation. This reasoning did not presume that a possible middle edge separating the two rail groups would itself be available in a same-rail return.

Thus C is a tree. It cannot be a singleton. Each leaf sees both rails and no two can have the same ordered pair of contacts, since those incidences are bare. If at least three leaves occur, they are all at the same tree distance d from one another, as both rail spans agree with \(d+2\) for a pair differing at both contacts. The distance is even and not two, the latter giving an octagon. The first site inward from a leaf cannot contact either rail: for either rail there is a different leaf with a different image and the distance to one of those two leaves would be too small. This site has no further branch, since all the leaves are on separate arms of length \(d/2\ge2\) from their median. Its degree is insufficient.

With two leaves, if both images differ the same distance argument rules out a rail contact at any internal site. If only one image differs all internal sites must hit the other rail. Its second contact must occur, necessarily at a midpoint by distances. Thus d is even, \(d\ge4\) by the octagon test on the differing rail, and all but the midpoint hit the common contact. At \(d=4\) the two sites adjacent to the midpoint have a common neighbor there, giving a square via this contact. For \(d\ge6\) use the first and third sites inward from one end. Therefore C is again a single edge with contacts at gap three on both rails.

## 3. Every local component forces an exterior incidence

Take a local component C with P contacts at gap three, exchanging rails if necessary. Then **at least one of the two P middle sites** between these contacts is incident to an exterior connection or to a component that is not local.

Suppose otherwise. Write \(P_0,P_1,P_2,P_3\) along this interval, and denote its alternative by \(P_0uvP_3\) through C. Name sites on Q by the height relative to \(P_0\), writing \(Q_j\) when this site is needed. The heights of \(u,v\) are one and two in these coordinates. By Section 2 and the height test, the Q images of \(u,v\) are one of the following ordered pairs.
\[
                        (0,3),\qquad(1,1),\qquad(2,2).
\]
Indeed the two indices lie respectively in \([0,2]\) and \([1,3]\); unequal images differ by three.

Flip P to this alternative. The component off the new linkage containing the old middles is local. Its old off-rail parts can only be components meeting a middle site, by the definition of a component. All new contacts still lie in the band by the supposition, and the matching height conditions persist at the new middle sites. Any direct connection at an old middle other than a rail step also satisfies the locality requirement. The same classification applies afresh, so the old middles have direct Q images in the same three possibilities.

The pair of choices is unordered up to the flip, and reflecting both rails interchanges common images one and two.

* Two \((0,3)\) choices give a square at \(P_0\). Two \((1,1)\) choices give a square at \(P_3\), since both incidences to \(Q_1\) from height two are bare.
* If the \(u,v\) images are \((1,1)\) and the old middles have \((0,3)\), use the crossing \(P_0uQ_1\) and \(P_1Q_0\). The two gaps total two and the prices total at least three.
* If the \(u,v\) images are \((2,2)\) and the old middles have \((1,1)\), use \(P_0uQ_2\) and \(P_1Q_1\), again impossible.

These are all cases. In particular in a region with no exterior incidences, after trimming three edges off each end, **only direct rungs remain and these are nondecreasing** in the order of the rails. A component meeting that interior even at a common Q contact would have both middles in the band, at heights differing from that contact by at most one. The stated local conclusion uses absence of exterior incidences on both rails over the corresponding heights.

## 4. What is needed to bypass a clean cut

Suppose the band consists of both rails on the same consecutive height set \([a,b]\), with \(\min(j-a,b-j)\ge8\). On deleting the two rail sites of height j, some exterior connection or nonlocal component must do one of the following.

1. It has a contact on either rail in the band.
2. It has contacts on both sides of this band in **rail order**.

Indeed if neither holds the preceding calculation excludes every off-rail component touching the trimmed middle. A local component cannot jump past the middle, because its contacts have relative heights in an interval of length at most three. Nor can a direct local connection skip a height. The two marked edges e,g are within the starting and finishing sides respectively. Thus the deletion separates these sides in R, contradicting 3-connectivity.

This is a local obstruction only. A single remote component could in principle bypass many heights. Neither a uniform bound on linkage spread nor a global charge to disjoint incidences follows here. [Finite checks](check_clean_band.py) and [receipt](check_clean_band.txt) check the possible image pairs and the flip arithmetic.
