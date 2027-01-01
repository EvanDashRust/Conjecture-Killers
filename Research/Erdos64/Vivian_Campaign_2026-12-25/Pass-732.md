# Pass 732 — triangle quotient bands and fixed expansion of dense fifteen-site cells

1 January 2027 UTC. **Erdős #64 remains OPEN.** This pass changes the expansion mechanism. Rather than assume a low internal edge density, we obtain a uniform fixed-factor expansion for a genuine **dense** structural class: actual triangle bodies organized into disjoint pentagons in the triangle contact graph. A complete such fifteen-site cell union has
$$
                           \boxed{|N_H[U]|\ge(1+1/75)|U|.}
$$
The bound holds even with unbounded ambient degree outside U. It comes from forcing the contact graph of the fifteen-site cells to be a forest by a new forbidden cycle-length band argument, followed by real power-eight and power-sixteen path projections. There is also a quantitative bound for partial pentagon packings and an extension allowing a small amount of internal degree excess. No density premise from Pass 730 or 731 is required for this class.

## 1. Triangle contact quotient: arbitrary-degree power lifting

Let H be a true order-minimum dyadic-free graph, either in the full or one-defect class, edge-minimized secondarily. Every edge has an endpoint of original degree at most three: otherwise deleting it would preserve the required minimum degrees and avoid all forbidden cycles, contrary to the secondary minimization.

Take any vertex-disjoint actual triangles. Form their simple contact graph Q, one vertex per triangle; retain one actual connecting edge for each pair of distinct triangles that meet by at least one edge. The following lifting statement does **not** require the triangles to be cubic.

Suppose a simple cycle in Q has dyadic order D. At a triangle on this cycle, inspect the endpoints of its two selected physical connecting edges. If they are different vertices, call the body good: it has two genuine alternative internal traversals, of length one or two. If they coincide, call the body bad: the traversal is trivial, of length zero. The shared contact at a bad triangle has two triangle edges and at least two distinct exterior edges of H; it has original degree at least four. Two adjacent bad bodies would have their shared physical connecting edge joining two such high-degree vertices, impossible by edge minimization. Thus the bad bodies form an independent set of the quotient cycle. If there are b0 bad bodies and g0=D-b0 good ones, \(b_0\le g_0\).

Use a length-two internal traversal at exactly b0 good bodies and length one at every other good body. The selected connecting edges number D and the chosen internal lengths sum to \(2b_0+(g_0-b_0)=D\). The resulting actual cycle has length 2D, a power of two. It is simple: all its bodies are distinct, their vertex sets are disjoint, and each chosen internal traversal is simple. This is impossible. Therefore

$$
 \boxed{\text{The simple contact graph of any disjoint triangle pack in H is dyadic-free.}} \tag{1}
$$

This is a physical lift through the actual contact edges, not an unweighted contraction assertion. A related detail: between any two triangle bodies, two physical contacts with distinct endpoints at both sides form an actual square using the two internal triangle edges. If there are multiple contacts they must share an endpoint; three with the same endpoint give a K4 and hence a square. Thus multiplicity is at most two, and a double contact spends genuine high degree at its common vertex. Formula (1) only uses one fixed representative per pair.

## 2. A stronger forbidden band for port-simple triangle bodies

For the rest of the dense-cell argument, take an induced nonempty set U whose vertices are partitioned into t disjoint triangles, with maximum degree of H[U] at most three. In this setting the physical contacts **within U** use each triangle vertex at most once. This is true even if some original H degrees exceed three due to edges leaving U. Distinct contacts on any quotient cycle now always have distinct ends within the triangle, and multiple edges between bodies are impossible by the square argument. The actual contact graph Q on these t triangles is simple of maximum degree at most three.

For **any** simple Q cycle of length d, not just dyadic ones, its actual physical realizations in H have every integer cycle length in the interval
$$
                                  [2d,3d].                     \tag{2}
$$
The d physical connecting edges cost d, and each distinct triangle independently contributes one or two edges between its two contact vertices. All bodies are disjoint, so every choice yields a genuine simple cycle. Consequently Q forbids every integer cycle length d satisfying
$$
                  \left\lceil\frac{2^j}{3}\right\rceil
                       \le d\le 2^{j-1}\qquad(2^j\ge4).         \tag{3}
$$
For instance lengths 3,4,6,7,8,11,12,13,14,15,16 are forbidden. Thus Q is triangle-free, square-free, and its pentagons are induced (a chord in a pentagon would give a triangle or square). The gaps between the forbidden real intervals \([2^j/3,2^{j-1}]\) have upper/lower ratio \(4/3\).

## 3. A pentagon pack in Q contracts to a forest

Take any k pairwise vertex-disjoint actual 5-cycles of Q. Form their contact graph R (one label per pentagon, actual Q connecting edges). Since Q has maximum degree at most three, each pentagon vertex has at most one edge outside its own cycle; in particular contacts of any quotient cycle are at distinct vertices within its pentagon.

First, there cannot be parallel physical contacts between two pentagon bodies. Two such edges use distinct contact vertices in each body. Their two internal choices have lengths 1 or 4 when the contact pair is adjacent and 2 or 3 when nonadjacent. If both pairs are adjacent, short traversals give a Q cycle of length 4. If one is adjacent and one nonadjacent, traversals 1 and 3 give length 6. If both are nonadjacent, traversals 2 and 2 give length 6. All these lengths are forbidden by (3). Thus R has one physical edge per distinct pair.

We claim **R is a forest**. Suppose it has a simple cycle of d≥3 pentagon bodies. Let \(\ell\) be the number of bodies in which the two contact vertices are nonadjacent, and \(h=d-\ell\). In each adjacent-contact body the internal route is 1 or 4; in each nonadjacent-contact body it is 2 or 3. Consequently the following are all achievable **actual Q simple-cycle lengths**:
$$
       2d+\ell+3j+z,\qquad 0\le j\le h,\quad 0\le z\le\ell.     \tag{4}
$$
Here each body is traversed once and choices within bodies are independent.

These lengths necessarily meet a band (3), as follows. Let P be the smallest power of two at least 3d, so \(3d\le P<6d\). The forbidden band corresponding to power \(2P\) is the real interval \([2P/3,P]\), with its integer points forbidden.

* If \(\ell\ge2\), the sets of consecutive lengths for successive j in (4) overlap or meet consecutively; every integer in \([2d+\ell,5d-\ell]\) is attained. This contains \([3d,4d]\). If \(P\le4d\), the integer P lies in both intervals. If \(P>4d\), the integer 4d lies in both because \(2P/3<4d<P\). Either is forbidden.
* If \(\ell=0\), the attainable lengths across \([2d,5d]\) are an arithmetic progression of gap three. If \(\ell=1\), the attainable lengths across \([2d+1,5d-1]\) have maximum gap two. Intersect the range in either case with \([2P/3,P]\). For \(P\le5d-\ell\), its right endpoint is P, and its left endpoint is the maximum of \(2d+\ell\) and \(2P/3\). The intersection length is at least \(\min(d-\ell,d)=d-\ell\). For \(P>5d-\ell\), its right endpoint is \(5d-\ell\), and its left endpoint is less than or equal to 4d, so again its length is at least \(d-\ell\). In particular it is at least three for \(\ell=0\) and at least two for \(\ell=1\), as d≥3. A closed subinterval of the achievable range of length at least its maximum integer gap contains an achievable length. Thus (4) also hits a forbidden band in these two cases.

This contradicts (3). We have proved
$$
                 \boxed{R\text{ is a simple forest.}}           \tag{5}
$$
In particular the five-cycle packing in a triangle contact graph cannot freely reconnect into a dense cyclic network. This conclusion is substantially stronger than obtaining another dyadic-free quotient: **all** its quotient cycles, of every length, are impossible here.

## 4. Actual fifteen-site cells and their free ports

Each of the k selected pentagons of Q consists of five distinct triangles in H, so represents a physical cell of 15 vertices. In each triangle two distinct vertices are occupied by the two physical pentagon connections; the third is its free port. The pentagon is induced in Q, so there are precisely the five connecting edges within that cell, in addition to the triangle edges. In particular its five free ports have no other edges inside the cell.

Every free port has at most one possible edge to another triangle of U, by the maximum-internal-degree-three hypothesis. Every ordinary free port without such a contact has at least one actual neighbor in B, because its original H degree is at least three and it has just its two triangle edges in U. If the single possible bivalent defect is a free port, one such demand may be absent; write \(d_0\le1\) for that loss. There may be arbitrarily many exterior edges from H's high-degree vertices outside U; we only choose **one** external B edge at each genuine free port without an internal U contact. This counts distinct free ports, not all potentially high-degree edges to B.

Between two distinct free ports in the same physical cell the following actual path lengths are available. Along a quotient path traversing d pentagon edges, where d∈{1,2,3,4}, the first and last internal triangle paths each have lengths 1 or 2, as do the d−1 intermediate triangle paths. Thus every integer length in
$$
                               [\,2d+1,\ 3d+2\,]                \tag{6}
$$
is attained by a simple physical path. All triangles on the chosen direction are distinct.

If the two free ports lie in nonadjacent triangles of the pentagon, choose the direction d=2, giving an actual interior path of length 6. If their triangles are adjacent, use the other direction d=4, giving an actual interior path of length 14. Appending the two actual selected B edges makes, respectively, a power-eight or power-sixteen route. Distinct cells have disjoint interiors. Every same-label route at those lengths would already be a forbidden physical cycle, and duplicate endpoint pairs at the same length would also be forbidden. Projection onto B therefore gives at most 2|B| paths in each equal-power bank.

## 5. Fixed outward expansion even at high internal density

For a cell, let its number of free ports with selected boundary edges to B be h_i. If \(h_i\ge3\), some pair of its boundary ports lies in nonadjacent triangles, because a five-cycle has no clique of order three. If there are two nonadjacent ports, assign that cell to the power-eight bank, and choose the corresponding physical path. Let \(q_8\) count those cells. A cell with at least two boundary ports but no nonadjacent pair has exactly two adjacent ports; assign it to the power-sixteen bank, with count \(q_{16}\). All other cells have at most one selected boundary port.

Write \(h_B=\sum h_i\). By the separate projection bounds \(q_8,q_{16}\le2b\), where b=|B|,
$$
                        h_B\le k+4q_8+q_{16}\le k+10b.          \tag{7}
$$
This uses the two power banks separately; it is not a mixed-length projection.

On the other hand, at most \(2(k-1)\) of the free ports lead to other selected cells, by the forest (5), assuming k≥1. Unselected triangles of Q number \(t-5k\), and each has degree at most three, so at most \(3(t-5k)\) free ports connect to those triangles. All other ordinary free ports have a real edge to B. Therefore
$$
                       h_B\ge5k-2(k-1)-3(t-5k)-d_0
                             =18k-3t+2-d_0.                   \tag{8}
$$
Combining (7) and (8) gives the general partial-packing theorem:
$$
              \boxed{|\partial_H U|=b\ge\frac{17k-3t+2-d_0}{10}.} \tag{9}
$$
A negative right side is simply uninformative. If \(\theta=5k/t\) is the fraction of triangle bodies in the selected pentagon packing, u=3t, and k≥1, this yields
$$
                 b\ge\frac{17\theta-15}{150}\,u+\frac{2-d_0}{10}.
                                                                    \tag{10}
$$
Thus any fixed \(\theta>15/17\) supplies an absolute fixed one-step expansion factor on this structural class. It is not a low-density theorem.

In particular if the triangle bodies are **completely partitioned into pentagons of Q**, so t=5k and U is a disjoint union of the fifteen-site cells, then
$$
                     \boxed{|\partial_H U|\ge u/75.}            \tag{11}
$$
The constant follows from \(h_B\ge3k+2-d_0\), \(h_B\le k+10b\), and u=15k. The outside of U may contain arbitrarily high-degree vertices; the power-path projection pays for repeated outside labels. If all outside boundary vertices themselves have degree at most three in H, the direct incidence estimate \(h_B\le3b\) gives the sharper \(b\ge u/15\) under complete coverage. No degree bound outside U is needed for (11).

For an actual proper ball meeting this dense hierarchical motif criterion, its one-step increment equals \(|\partial_H U|\), so (11) gives a true fixed multiplier \(1+1/75\). Along consecutive completed balls meeting the criterion it can be iterated. This is a different, genuinely high-density sufficient premise from \(e(U)\le(\rho-\alpha)u\) in the previous passes.

## 6. Sparse internal excess and imperfect coverage

The port-simple premise can tolerate a small amount of excess degree by discarding whole cells. Suppose U itself is partitioned into triangle bodies, and its simple contact graph admits a complete packing of pentagon cycles, but **do not** assume \(H[U]\) has maximum degree three. Regard each such pentagon and its five triangles as a designated 15-site cell, with the actual contacts representing its quotient edges.

Let \(E=X-y=\sum_{v\in U:\ d_U(v)\ge4}(d_U(v)-3)\) denote total internal degree excess. Delete every entire designated cell containing a vertex of internal degree at least four. There are at most E such cells, and the remaining U0 has order at least \(u-15E\). Its induced maximum degree is at most three. Its retained 5-cycles of triangle labels still exist, and their contacts now automatically have distinct ports; the preceding proof applies to U0 if nonempty. The triangle contact graph is simple in that remaining region, so its original retained pentagons are induced by (3).

Every outside neighbor of U0 either lies outside U or was discarded from U. Hence
$$
            b+(u-|U_0|)\ge |\partial_H U_0|\ge |U_0|/75 .
$$
Using the size lower bound gives
$$
                              \boxed{75b\ge u-1140E.}          \tag{12}
$$
If U0 is empty, \(u\le15E\) and (12) is trivial. In particular for \(E\le u/2280\), even this potentially high-degree region has \(b\ge u/150\). Original high degree at exterior boundary vertices is not counted unnecessarily: only \(d_U\ge4\) cells need be discarded, because the distinct-port condition refers to edges within the selected region.

More generally, if any actual region U contains a subset C of clean fifteen-site units covering a fraction \(\phi\) of its vertices, the full-coverage case applied to C gives
$$
                 b\ge |C|/75-(u-|C|)=\left(\frac{76}{75}\phi-1\right)u .
$$
So high but imperfect coverage \(\phi>75/76\) is also sufficient for fixed expansion. The partial-pentagon version (10) is stronger when all of U is a cubic-or-lower triangle partition, since it uses the actual degree budget of the remaining triangles rather than counting every unselected vertex as a free boundary label.

## 7. A useful related homogeneous-pentagon lifting rule

For comparison, in an actual pack of pentagon cycles whose interbody contacts use distinct ports at each body, the simple contact quotient is dyadic-free even without starting from a triangle quotient. If a quotient cycle has dyadic order d, use the same possible physical lengths (4). For \(\ell=0\), the choice 2d is a power of two. For \(\ell\ge2\) the complete attainable interval contains 4d. When \(\ell=1\), to reach 4d we need \(3j+z=2d-1\), with \(z=0\) or 1. Since d is a power of two, \(2d-1\) is congruent to 0 or 1 modulo 3, so a suitable z exists and \(0\le j\le d-1\). Thus 4d is attainable then as well. Multiple physical contacts between two port-simple pentagon bodies are also impossible in a dyadic-free host (adjacent/adjacent gives length4; adjacent/nonadjacent or nonadjacent/nonadjacent gives length8 by choosing actual internal traversals). This is an additional reusable homogeneous contraction license. It is **not** a claim about arbitrary mixed triangle-pentagon contractions or arbitrary repeated contact ports; the actual port hypotheses matter.

The next research target is to force enough such coherent dense-cell structure from the short odd-cycle packing demands of Pass 731, or to handle the residual mixed/nonhomogeneous quotient. The new theorem establishes unconditional fixed relative expansion for a real dense structural class, removing the low-density requirement in that class. It is not a uniform expansion theorem for every ball; it does not assert that a hypothetical counterexample must admit these complete or nearly complete cell coverings.

[Deterministic controls](check_pass_732.js), [receipt](check_pass_732.txt) check the cycle length bands, exact pentagon contact length alternatives, local physical fifteen-cell path layouts, and the final port-count arithmetic. The analytic arguments above establish the general statements; the finite checks are supplemental arithmetic/geometry controls, not a graph census or an end-to-end Lean proof. Radius≥6, five p5 configurations and unrestricted vertex/circumference ceilings remain open.
