# A polynomial band of physical cycle lengths

30 December 2026 UTC. Written argument. This quantifies an interval version of [the earlier fixed-threshold packing theorem](bounded_interval_packing.md) for few initial defects. Use the [one-defect order comparison](terminal_comparison.md), including infinity. All lengths below are in original edges unless a separate auxiliary graph is named.

## The result

Let G be a finite simple 2-connected dyadic-free graph of order at most N, with at most two bivalent sites. Write \(\Delta\) for its maximum degree. For any integer \(L\ge4\) with at least one cycle of length at least L, there is a cycle of length in
\[
                    [L,\ C L^C\log(2+\Delta)] .                 \tag{1}
\]
C is absolute and has not been evaluated. In particular, with bounded degree or even \(\log(2+\Delta)\le L^a\) for any fixed a, there cannot be a jump from below L to beyond every polynomial in L. No fixed upper degree bound is used in the proof. The logarithm of the degree in (1) still matters.

Use \(P=L^2\). All other absolute polynomials in L below can be enlarged at each use. Assume no cycle in \([L,K]\), where \(K>4L\) will be taken sufficiently large on the scale in (1), and at least one longer cycle. The proof compresses arbitrarily long strings into genuine two-terminal choices. Long strings get positive interval excess, which will let us pay their physical costs only on actual circuits.

## 1. The incidence graph

Take the [short classes](bounded_interval_packing.md#2-an-actual-decomposition-at-two-separated-lengths). Two edges belong to one class if identical or on a common cycle shorter than L. This is transitive since two such cycles sharing an edge have 2-connected union of size below \(2L\) in edges. Every pair of edges of that union lies on a common cycle, necessarily short.

Each nonsingleton class B is 2-connected, of diameter at most L. It has circumference below L. Otherwise in a shortest cycle of length at least L, hence longer than K, join two nearly opposite sites inside B at cost at most L. Between successive visits some portion is cheaper than the shorter cyclic distance of its endpoints. Using the longer arc closes a shorter cycle still of length at least L. The [path bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits) in B now bounds every simple path length by P. Different classes meet at most once, since two shared sites yield a mixed cycle of at most \(2L\) edges by using short paths in the two classes, splitting at successive intersections.

Use a center for each class, including single edges called bare classes. Use a port node at each actual vertex in at least two classes, joined to all its centers. This incidence graph I is connected with minimum degree at least two, since a single port at a class would cut off its interior in G. A class with no port would exhaust G, impossible. A shortest cycle in I, even when restricting the allowed centers, lifts to a simple physical cycle by **any** traversals of its successive classes. The centers retain all their ports in taking this shortest cycle. Consecutive classes share only the indicated port, and a further intersection would give a shortcut through a port or a chord. A cycle of three classes already has every pair consecutive. The physical cycle is mixed and thus longer than K.

Every nonsingleton class has at least two bivalents in the class, by its strict order below N. In fact it misses an original vertex, since an outside class would otherwise meet it twice. Any class bivalent that is not a port is an original defect. Call such classes exceptional. There are at most two. In particular a nonexceptional nonsingleton center with just two ports gives precisely an ordinary body between them. A port of incidence degree two between two bare centers is an original defect as well.

## 2. Compressing the two-port strings

Call nodes of I of degree at least three branch nodes. On any path with only degree-two internal nodes consider the chain of internal centers between the corresponding two actual port sites. A direct incidence at a branch center may give length zero by identification. Let a count the ordinary two-port classes in the chain. There are at most two exceptional classes and at most \(a+5\) bare classes, by charging any consecutive bare pair to a defect. Every ordinary class offers two consecutive through prices and has maximum p and minimum d with \(p-2d\ge 1+\gamma p\) for some absolute \(\gamma>0\), by [unit passage](unit_passage.md) and the [charged margin](general_pole_geometry.md#physical-bodies-and-decomposition). All selections in the chain are independent, since a two-port center has no other port.

Set \(V=\sum p\) over those ordinary classes. The full chain maximum M is at most \(2V+2P+5\). Reserve up to P ordinary classes for a unit change in each. Use the full extrema of every remaining ordinary class. When any remain, the reserve of width P makes the interval translates overlap, so endpoint losses among the ordinary classes are each at most \(P^2\). Fix all other transits. Consequently the chain gives a real interval of excess (upper endpoint minus twice the lower) at least
\[
                             \gamma V-3P^2-2P-5 .             \tag{2}
\]
This includes the case of fewer than P ordinary classes by using singleton minima if necessary. Thus for some absolute \(c>0\) and \(U=C_0 P^2\), **either** \(M\le U\) **or** there is a real interval of excess at least \(c M\). In the latter case call the chain positive.

On a shortest incidence cycle with a restricted set of centers as in §1, if there are b branch nodes of I, its price at full maxima is \(O(U(b+1))\). Split at branch nodes and charge the at most b branch-center transits at P each. On a cyclic string with no branch center and at most one branch port, start at that port if present, otherwise at any port and apply (2) to its full list of centers, interpreting the resulting sum as a cycle price. On any actual cycle with private chains the total maximum of positive chains is at most \(1/c\) times the maximum bill outside them. Indeed activate their intervals simultaneously while fixing everything else. The resulting cycle interval must have negative excess.

If I has no branch it is a cycle, now excluded. Otherwise suppress all degree-two runs of I, leaving a multigraph Q of minimum degree at least three. Expand any circuit of j edges of Q, allowing one or two, to a cycle of I. Restrict to its centers with **all** their port incidences, and take a shortest cycle there. Any port outside the original expansion must join two original branch centers, since each degree-two center already used both its ports. Assign such a port injectively to the following branch center. The shortest cycle has at most \(2j\) branch nodes. Its mixed physical lift gives \(K<O(Uj)\). Therefore
\[
                            \mathrm{girth}(Q)\ge K/(C_1 U).  \tag{3}
\]
In particular Q is simple. No lifting claim for arbitrary cycles of Q is needed.

## 3. Counting adjustable places

Write \(q=|V(Q)|\) and \(D=(2+\Delta)^{L+2}\). Each branch center has at most D sites in its actual class by the diameter bound. Port degrees are at most \(\Delta\). Thus the maximum degree of Q is at most D. Candidates are

* each nonexceptional branch center, with two particular bivalent ports joined by paths differing by one or two by the [movable step theorem](movable_step.md), and
* each Q edge whose string includes an ordinary class, with a unit change there.

Write m for their number. We claim \(q=O(D(m+1))\).

Take the actual sites A not on any nonsingleton class. Their induced graph has girth greater than K. By [explicit high-girth expansion](explicit_girth.md) the order of A is at most an absolute constant times the number of distinct exterior neighbors plus two, once K exceeds its fixed threshold. We may increase the constant in (1) accordingly. Each branch center can account for at most D exterior neighbors or branch ports, and there are at most \(m+2\) such centers. Outside these, every branch port on a nonsingleton class is an end of a Q edge with a nonsingleton in its string, of which there are at most \(m+2\) edges.
An additional exterior neighbor of A is a degree-two port in such a string with a bare link outward from a nonsingleton. Charge the two outermost such contacts per string. Any further contact has a bare neighbor in A strictly internal to the string, so that neighbor is a degree-two port between two bare edges, hence an original defect with at most two neighbors. This proves the claim.

For convenience put
\[
              h=\lceil C_2\log_2(2DU)\rceil,
                 \qquad R=(P+1)h .                            \tag{4}
\]
Take \(C_2\) a sufficiently large absolute constant. We will need girth of Q above \(100R\), guaranteed by (3) if \(K\) is a sufficiently large constant times \(UR\). Since Q has minimum degree three, even one tree ball gives \(q\ge2^h\), so the additive term in the candidate count is harmless. Associate an edge candidate with either endpoint in Q, a center with itself. Greedily select at mutual distances at least 16 between associated vertices. Each choice costs at most \(O(D^{17})\) candidates. Retain one common change \(\delta\in\{1,2\}\). We have
\[
                               m_0\ge c_0 q/D^{18}             \tag{5}
\]
selected candidates for an absolute \(c_0>0\).

## 4. Keeping every actual port

In Q delete each selected edge. At a selected center b keep as tips its two neighbors reached through the two designated port incidences, deleting b and all its other neighbors. Save as a special connection the two corresponding Q strings and the chosen passage across b. A selected edge gives its own special connection, with tips its two Q endpoints. At a tip that is a branch port the connection ends at that physical site. At a branch center it ends at the *particular physical port* of the arriving incidence. Strings of length zero simply use that site.

Write \(Q'\) for the residual graph, without the special connections. Every surviving site loses at most one incident edge, and those losing one form an independent set. Indeed each change is deletion of one edge or of a star of radius one. At one such star two incidences lost by a surviving site, or a surviving edge between two sites affected there, would give a cycle of length at most five in Q. The deleted edge itself is no longer present in the edge case. Different changes are separated. Thus \(Q'\) has minimum degree at least two with no adjacent degree-two vertices.

We now form an actual graph T of trees and slots, retaining real sites rather than allowing one turn per center in a walk. Keep every surviving branch port. In each surviving branch center keep a physical spanning tree of its class avoiding any deleted branch port in it. There is at most one such port by the lost-edge test, since a branch port in a class is directly incident with the center in Q. The class is 2-connected, so such a tree exists, with diameter at most P because its tree paths are actual simple paths in the class. Keep the arrival port of every designated connection at a surviving center.

For each surviving Q edge attach its two-terminal string as a single slot if it has any internal centers, and otherwise use the common physical site. Thus the latter operation is an identification, with **no** extra edge. Identify every physical site shared by the retained trees and ports. Any two retained centers sharing a site meet either at a surviving branch port or at the single degree-two port of a surviving identically joined pair. In the second case deleting that edge as a special candidate would have required a nontrivial ordinary class on it, impossible. Inside a nonempty string only the two extreme port sites can occur at surviving centers or branch ports. This describes all overlaps by the definition of I.

Each special connection now meets T exactly at its two designated actual terminals, and special supports are disjoint. For a selected center, a nondesignated port that could be used internally by its crossing is unavailable to T. If a branch port it was deleted and omitted in all its surviving centers. A degree-two port there can belong outside the selected center only to the string deleted in that direction or to its deleted neighboring center. At the two designated directions the retained adjacent center, if any, can share only the named tip in the zero-length case. A branch port shared with additional retained centers at an actual tip is just **one vertex** of T. The separation protects different selections. In particular the two special passages at one center are allowed to overlap each other, since only one is ever used. Each connection has a pair of actual positive prices \(p,p+\delta\) fixing the choices elsewhere on it.

Count an edge of a tree or a nonempty slot as one step in T. Count a special connection as one step when adjoining it to T. A simple circuit of j steps in this augmented graph, allowing loops or parallel pairs, would lift to a simple **mixed** physical cycle. Indeed fixed original edges are never duplicated and supports have the intersections just verified. Within a single class we retained a tree, one chosen passage, or the one transit of a string, none of which contains a cycle on the actual traversal. A loop at a single physical site would require a string returning to its starting port or a crossing returning to one tip, excluded by (3) and the real incidences. More explicitly the two ends of a nonempty string can coincide only by a loop in Q or reuse of a degree-two port within that string. Two distinct directions of a selected center cannot lead to the same site without sharing its port or giving a circuit of at most four edges in Q. Two one-edge options cannot be identical since the original classes partition the edges.

Outside positive strings the physical price is \(O(U j)\), since each special connection uses at most two strings and one central transit. By the simultaneous interval test of §2 the total price is \(O(Uj)\) as well. Thus the augmented graph has girth at least \(K/(C_3 U)\). This proof works even when several disjoint paths in a single surviving center tree are used on a circuit. It never identifies that tree to a vertex for lifting those paths.

## 5. Trees with many adjustable connections

T has at most \(q(D+1)\) vertices. Assign every surviving node of Q a representative in T, namely itself for a port and any tree site for a center. The multiplicity is at most \(1+\Delta\). Every T site belongs to a retained center tree or is a branch port. Each step in \(Q'\) costs at most one T step plus at most P through a center. Starting at any T site one may follow \(h-1\) successive steps of \(Q'\) and reach the final representative within R steps, including both end approaches, by the tree diameter bound.

Every ball of radius \(h-1\) in \(Q'\) has at least \(2^{\lfloor(h-2)/2\rfloor}\) vertices by (3) and the nonadjacency of degree-two sites. Thus every radius-R ball of T contains at least \(2^{\lfloor(h-2)/2\rfloor}/(1+\Delta)\) sites. Take a maximal set of T sites at mutual distance greater than \(2R\), and partition into nearest-center parts with consistent ties. Each part contains its radius-R ball and is connected by shortest paths to its center, giving actual trees of radius at most \(2R\). The number t of trees satisfies
\[
                  t\le q(D+1)^2 2^{-\lfloor(h-2)/2\rfloor}.
\]

Project each special connection onto the trees of its tips. This graph is simple since a loop or parallel pair would lift by the tree turns to a cycle in augmented T of at most \(8R+2\) steps, impossible once \(K\gg UR\). Every simple projected circuit lifts through a single turn in each visited tree. We next bound the costs of all needed turns, even when an individual T slot has no initial price cap.

## 6. Price control before lifting a balanced subdivision

Use the positive-cost argument of [unrestricted bins](unrestricted_bins.md#2-positive-intervals-and-the-projection), now on trees. In each simple projected j-cycle, the chosen turns and special connections use at most \((4R+1)j\) steps. By §4 the sum of maxima on its positive strings is at most \(A j\), where \(A=C_4UR\), simultaneously for every such cycle. Thus the special connections with positive-string cost above \(4A\) form a forest. Discard them, losing at most t edges.

In each tree use the path pseudometric of positive-string costs (zero elsewhere). Choose a maximal set of remaining tips at pairwise distances greater than \(4A\). The total number of chosen tips is at most \(4t\). Indeed randomly color the trees red and blue independently and keep each chosen tip when its tree is red and its opposite tree blue. There is at most one kept tip on each special connection. A simple j-cycle in the projection of these edges would use \(j/2\) red turns of cost greater than \(4A\), impossible. Taking expectations gives the count.

Assign remaining tips in each tree to nearest chosen tips, with ties broken by a common order per tree. The same assignment of **all** sites of the tree gives connected parts, by monotonicity towards a chosen tip. Skip trees without any remaining tips. Using each part's subtree gives original tree paths for all subsequent turns. Each turn costs at most \(8A\) on positive strings and uses at most \(4R\) steps. This refinement leaves the projection simple. Fix particular physical paths in all the used tree slots. Every turn and both prices of every special connection are now bounded by
\[
                               F=C_5UR
\]
with a sufficiently large integer constant, including nonpositive strings. The trees are physically disjoint and each of their turns uses no special interior.

If \(\delta=2\), root the refined trees at arbitrary actual sites. Independently assign a fair bit to each tree. Keep edges for which the parity of the lower price plus the two actual contact depths agrees with the sum of the two bits modulo two. A choice keeps at least half, and every simple cycle has even lower lift by the tree distance parity. For \(\delta=1\) keep all.

At this point the average degree is at least \((m_0-t)/(4t)\). Put \(M=2F+1,\ k_0=10M,\ v=4Mk_0\), rounding F up. The degree is above any required absolute constant times \(v^2\) by (4),(5), choosing \(C_2\) sufficiently large. Indeed it grows at least as a constant times \(2^{h/2}/D^{20}\) once that ratio is large, whereas \(v^2=O((UP h)^4)\). Use [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/pdf/2204.12012#page=2) to take a subdivision of the v-clique, with the same positive number p of special edges on every subdivided link.

Order the v branch vertices and use the cycles on the first k in that order for \(k_0\le k\le v\). Let \(a_k\) be the lower physical lift, with all tree turns included. Then
\[
           kp\le a_k\le kpM,\qquad a_{k+1}-a_k\le5pM .
\]
Only two new links and at most three branch turns need be added. Every \(a_k+\delta j,\ 0\le j\le kp\), is a genuine simple cycle length. The physical trees for these turns are visited once each, with both choices of each special edge private.

Since \(a_v>2a_{k_0}\), at the first crossing of the least power of two greater than \(a_{k_0}\) the preceding cycle reaches that power by the available steps, with the required parity. This is the [physical subdivision argument](bounded_interval_packing.md#6-an-adjustable-edge-on-every-crossing). We have a contradiction.

All girth requirements hold at \(K=C_6UR\) for sufficiently large constants, since (3) and the augmented T estimate both have denominator a constant times U. With (4), \(U=O(L^4)\) and \(\log D=O(L\log(2+\Delta))\), this is \(O(L^7\log(2+\Delta))\). The qualitative proof uses the stated external and comparison inputs and supplies no evaluated absolute constant. It does not eliminate a single finite counterexample.

[Finite controls](check_polynomial_band.py) and [receipt](check_polynomial_band.txt) check the string bills, deletion rules and price partition separately from the general proof.
