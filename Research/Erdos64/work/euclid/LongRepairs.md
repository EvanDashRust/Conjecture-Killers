# A linear number of repairs must leave the local metric neighborhood

2 January 2027 UTC. **Unconditional structural obstruction on the explicit family.** Keep the old simple graph G of [FullPhase](FullPhase.md) with all its edges and permit both fresh sites and arbitrary new edges. Write n for its old order. In any simple dyadic-free supergraph X in which all old vertices have degree at least three, at least \(c n\) **different old bivalents** must receive an incidence either to a fresh vertex or to an old vertex at G-distance greater than
\[
                           w/16=b/4096=\Theta(\sqrt Q)           \tag{1}
\]
for an absolute \(c>0\) at large w. If only old sites are used, there must be \(\Omega(n)\) new long edges. By [RepairLocality](RepairLocality.md), their endpoints are nevertheless at bounded distance in the tree of main occurrences. These are two different metrics.

## 1. A complementary interval just above a power

Use each leaf of the low-price selector at height zero whose integer price block \([lb,(l+1)b)\) lies wholly inside \([Q/4,Q/3]\). There are \(\Omega(Q/b)\) eligible leaves per bottom copy. In each such leaf choose the least offered price p in root coordinates of this bottom copy. Its initial fixed-length part has length \(p-O(w+\log Q)=\Theta(Q)\), since all changes are realized by a chain of \(w/16\) five-cycles and all paid outer leads number \(O(\log Q)\). Thus it has \(\Theta(Q)\) hexagons in series. Between consecutive hexagons there is one edge, since the exceptional lead of length two, when needed, comes before the first. All hexagons give two paths of length three. Varying their sides does not change p.

Choose a different block beginning at \(b\lceil(Q-p+3b)/b\rceil\). It lies inside the available block range for large Q and is distinct from the first. Its full interval of width \(s=w/16\) is available. Close the two choices at their first differing parallel decision of the low selector, deleting the two copies of the shared leads. Their total deletion is \(O(\log Q)<b\). Consequently the first choice at p closes with the other leaf at every price of an interval
\[
                          [Q+e,Q+e+s],\qquad 0<e\le5b .         \tag{2}
\]
The chosen first leaf's initial fixed part is wholly on its own side of that decision. All subsequent choices there are independent of the other leaf. They are simple paths with the same ends.

## 2. Which new edges can stay short

Discard the first and last \(s+3\) hexagons from consideration as sources on the fixed part. A path in G of length at most s from any remaining hexagon cannot leave the string of hexagons, since its only exits are at the ends. For an interior bivalent v of one of these hexagons, consider a new edge vz of X with z old, G-distance through s, and z in a **different** hexagon on the string. The index distance d of these hexagons is positive. The two endpoints can be exposed together by choosing one side of each of their respective hexagons. Coordinates on a hexagon are \(0,1,2,3\) with 0 and 3 at its ends. Their separation along such a traversal is
\[
                               a=4d+\Delta,\qquad |\Delta|\le2 ,
\]
because one of the two sites has coordinate one or two. This is also their G-distance. Indeed steps inside these different hexagons must use the respective exit and entrance, every intervening hexagon costs three, and no outside route of length through s is available. Replacing the segment between the sites by vz saves \(a-1\), between d and s inclusive.

Associate to each such edge the closed interval of its hexagon indices including both endpoints, of size \(d+1\le2(a-1)\). Any subcollection with disjoint index intervals permits **all** the indicated savings independently: assign the two needed sides for each pair, then shorten along its new edge. Neither endpoints nor skipped sections meet another requested index interval. The opposite leaf of §1 is unchanged.

Their total saving must be below e. Otherwise take a first prefix reaching e. Its saving is at most \(e+s\), so by (2) a genuine simple Q-cycle exists in X. Greedily select disjoint index intervals longest first. Every skipped interval meets a selected one at least as long and is contained in its enlargement by its own size on both ends. The union of **all** such intervals therefore has size at most three times the sum of the selected sizes, below \(6e\le30b\). This accounts even for many edges meeting a common old endpoint.

## 3. The individual hexagon and the total bill

Inside a six-cycle, an edge joining opposite sites would give a four-cycle. Every other chord joins two neighbors of a middle site on the cycle. Two such middle sites at distance one give a four-cycle, as do two at distance three. Three chords are possible at alternating middle sites but need a separate check for the four internal bivalents. The exact check is simpler by considering the two parity classes. Two chords joining the same parity class have middle sites of the other parity and can cover at most three vertices of that class. To cover all four internal sites \(1,2,4,5\) one needs chords in **both** parity classes. Any two such chords have middle sites at odd distance, one or three, impossible as above. For distance one, at successive middle sites 0 and 1 use the edges \(5,1\) and \(0,2\) and the old edges \(1,2\) and \(0,5\). For distance three, at 0 and 3 use \(5,1\) and \(2,4\) with \(1,2\) and \(4,5\). Thus at least two of the four internal sites still need an outward edge after all intra-hexagon additions.

Outside the end losses and the \(30b\) indices charged in §2, each such outward repair must go to a fresh site or have G-distance greater than s. This gives \(\Omega(Q)\) different affected sites per selected leaf. These sites are disjoint across leaves and bottom copies.

To verify a **linear** total, let D be the number of binary levels. There are \(2^D\) bottom copies, each with \(\Omega(Q/b)\) selected leaves. Every main occurrence contributes at most \(O(Q^2/b)\) sites apart from its continuing children. At height i the number of occurrences is \(2^{D-d_i}\), where \(d_i\) counts the binary levels through i. For \(i\le w/128\) we have \(d_i=\lfloor i/5\rfloor\), and above this prefix \(d_i\ge\lfloor w/640\rfloor\). Hence
\[
                 \sum_{i=0}^h 2^{-d_i}
                       \le 10+(h+1)2^{-\lfloor w/640\rfloor}
                       =O(1)
\]
because \(h=(256w)^2\). Thus \(n=O(2^D Q^2/b)\). The required sites already number \(\Omega(2^D Q^2/b)\) in the bottom copies alone. This proves (1).

The proof concerns repairs that preserve the old edges. It gives no contradiction for a construction that uses many new incidences of large old-graph distance but bounded tree span. A single new neighbor can be counted at more than one old site. The number of distinct **new** sites in the induced case is estimated separately in PhaseRepair.
