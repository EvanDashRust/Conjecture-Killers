# Every full component off a shortest path contains a physical theta

2 January 2027 UTC. This enlarges the [rooted tree calculation](shared_geodesic_core.md) to **arbitrary cacti**. Only lengths 4, 8 and 16 are forbidden in the finite theorem. No order minimum, bound on degrees, connectivity of the ambient graph, or restriction on the number of Q labels is used. The theta itself has three internally disjoint physical paths. Its arms need not have different prices.

## 1. The finite assertion

Let G be finite simple with no 4-, 8- or 16-cycle, Q a genuine shortest path, and Z a nonempty component of \(G-V(Q)\) with every vertex of Z of degree at least three in G. Then Z contains a theta, meaning three different paths with the same distinct ends and pairwise disjoint interiors. The theta is entirely off Q.

Equivalently Z cannot be a cactus. Here a connected cactus has only bridges and simple cycles as blocks. Indeed a 2-connected block which is more than a cycle has a chord or a component off a chosen cycle meeting at least two cycle sites. The two cycle arcs and the extra path give a theta. In the reverse direction a theta is 2-connected and cannot be contained in a cycle block.

The proof uses [a 540-state closure](shared_cactus_check.py) and its [receipt](shared_cactus_check.txt). Run `python -B shared_cactus_check.py`. An additional `--dual` run tests the displacement masks by literal contact pairs and checks every queried graph again by an independent simple-cycle search. The earlier [six-position direct-contact test](shared_geodesic_core.md#4-six-consecutive-positions) is used for long cycles. A marked component of the cactus may be very large, as shown already by [the one-loss path](shared_even_ladder.md).

## 2. Which rooted arms must be tested?

A unit at an ordinary site v is a chosen subgraph going out from v. Its ordinary sites after v are private. Different units considered together can meet only at their prescribed bases and actual contacts on Q. Each omitted edge is unused throughout the test. Permit the following constructions.

* A direct incidence to Q is a single-edge unit.
* At the new end of an edge from v one may take two single-edge units, or one triangle unit. The resulting arm at v is again called single-edge, referring to its one incidence at the base.
* A triangle unit uses a true triangle at v. At each of its other two corners take any one unit. A triangle unit supplies two incidences at its base.

These rules are sufficient for all rooted bridge and triangle descendants of a cactus. In the rooted block incidence tree, a vertex reached through a bridge needs two additional incidences. Take a descending triangle if available, otherwise two single-edge units, counting actual direct label edges. At a site reached in a triangle or another cycle just one further incidence is needed, so any unit works. The ordinary sites are disjoint between different descendant branches by the block tree. True labels can repeat. No label is visited internally on the route to another label.

Suppose first there is a cycle block of size at least four. Root the incidence tree at any ordinary vertex and take a deepest such block. Apart from its one root-facing corner every vertex of the block admits a unit, since all the descending blocks are bridges and triangles. Section 4 excludes this situation. After that only the bridge and triangle grammar above remains.

## 3. Closure and terminal cases

Store a rooted unit by its chosen graph and the potential interval of §2 of [the tree calculation](shared_geodesic_core.md#2-a-finite-calculation-at-one-root). A direct coordinate x has interval \([x-1,x+1]\). For two children of a single-edge unit intersect their intervals and expand by one on each side for the incoming edge. For a child triangle alone just expand its interval by one.

For a triangle with children of intervals \([a,b]\) and \([c,e]\), the intervals must come within distance one by the edge between their corners. Use the necessary interval
\[
                      [\max(a,c)-1,\ \min(b,e)+1]
\]
at the base. In every operation translate the smallest visible Q coordinate to zero and translate the potential interval accordingly. The only truncation is as before, keeping six consecutive ordinary children having one direct incidence and one continuing single-edge unit. Omit the continuation at the sixth such child. It is sufficient to perform this at the head of a newly formed single-edge unit since every child has already been truncated. Keep the potential bounds computed before truncation.

For two states whose stored intervals are \([a,b],[c,e]\), with the second displaced by j and the roots linked by a passage of price h, use
\[
                       a-e-h\le j\le b-c+h .
\]
Use \(h=0\) for a common site and use **both** 1 and 2 for the two arms of a new triangle. For any two visible contacts reached at prices p,q from the two roots, with stored coordinates x,y, reject
\[
                       p+q+h+|x-y-j|\in\{4,8,16\}.              \tag{1}
\]
This is one cycle, using the indicated connector of price h and the Q portion, which can be trivial. At \(h=0\) a duplicated direct edge is excluded first. The reachable contact data use both choices around each preceding triangle, always in one child unit at a time. Different choices at a common unit are tested separately.

Restore the remaining candidate graph and all Q edges between its extreme labels, rejecting any forbidden cycle. This additional test detects circuits using Q more than once. The half-path algorithm starts at a true contacted label, takes two simple half paths of the same length 2, 4 or 8 to the same opposite site, and checks actual disjointness of the interiors. In these constructed graphs an ordinary cycle missing Q would be a triangle or, in §4, the one cycle explicitly being tested. A cycle using Q necessarily hits a contacted site. Retiring each tested starting label therefore suffices. The optional second algorithm starts from every vertex and checks closure directly by depth-first search.

The additions to the finite list, starting at the direct state and ending after all pairs have been processed, are
\[
                1,3,8,19,50,58,71,109,119,71,29,2,0 .
\]
The list is closed under all of the operations. Thus the state of any actually chosen unit occurs by induction on its physical construction. Truncated ends impose no degree restriction in the rejection tests.

Two terminal checks close the case of bridges and triangles.

1. An ordinary leaf with two direct contacts must have consecutive labels by the square and distance tests. Put them at 0 and 1. The potential at that root is in \([0,1]\). Try every additional unit whose interval can meet this interval there. The 2,519 placements after excluding repeated direct edges all fail.
2. In an end triangle, call its possible joint v. At each of the other two vertices take a direct contact. Their separation cannot be zero since closing via v gives a square, or one since closing via the direct edge gives a square. They are at distance at most three. Put the contacts at \(0,x\), with \(x=2,3\), and the potential at v in \([x-2,2]\). Test every additional unit at v with interval meeting this range. All 5,582 placements fail.

In a cactus with no larger cycle block an end block gives one of these tests, including when there is just one block. In the single-site case three distinct contact labels are impossible by the square and distance tests. This proves the finite assertion once the deeper large cycle case is checked.

## 4. A large cycle block with one free corner

Use the remaining m consecutive positions of the block in order after omitting the root-facing corner. At each take a unit of §2. A word means the ordered states with their displacements, translated so that the first displacement is zero. Adjacent states obey the interval and contact tests of §3 at h equal to one. For a longer word require both its prefix and suffix of one fewer position to survive after translation, and require the end states to pass the same tests with \(h=m-1\). At lengths through six also check the retained graph on the whole row for forbidden cycles.

The numbers of words at lengths two through six are
\[
                               1305,\ 674,\ 580,\ 384,\ 314 .
\]
The middle two positions of **every** six-position word are direct incidences. At lengths three through 26 check closing through the omitted vertex. The row and that bare gate form the entire new cycle. For all pairs use also the contact tests on the opposite arc of this cycle, then reject any forbidden cycle in the retained graph including the gate. No such closure survives. The procedure uses actual ordinary vertices for the roots, for the private attachments and for that gate. A closure test never reinstates the same gate twice.

If \(m\ge27\), number positions from 0. All positions from 2 through \(m-3\) are direct by the six-position test. The [direct overlap result](shared_geodesic_core.md#4-six-consecutive-positions) therefore gives alternating differences of 0 and \(2\sigma\), with fixed \(\sigma=\pm1\), from position 5 to \(m-6\). In fact each direct six-position window in this range has three spare direct positions at each end. The contacts of the two displayed positions have separation at least \(m-12\). The opposite arc through the omitted gate has length
\[
                            (m+1)-(m-11)=12 .
\]
Including the two direct arms gives a physical connection of length 14, so \(m-12\le14\), impossible. This completes §1.

## 5. A linear bound with a true geodesic and arbitrary extra labels

Here are the additional inputs for this section only. Work in a simple dyadic-free graph G of order \(n\le2N\) with the strict numerical one-defect comparison below N. Use [guarded disjoint paths](radial_uniform_all.md#1-statement-and-order-convention) and [expansion into distinct exterior vertices at treewidth three](../../astra63/external_vertices.md). Let z count original sites below degree three, Q a genuine shortest path of length d in G and Y any y further vertices outside Q. Then
\[
         \boxed{G-(V(Q)\cup Y)\text{ a cactus forest}
                              \quad\Longrightarrow\quad n=O(z+y).}         \tag{2}
\]
There is no 2-connectivity hypothesis.

Every component of \(G-V(Q)\) must contain a site of Y or an original loss by §1. Hence their number t is at most \(y+z\), without charging for any neighbor of Y. The key fact is that Q can use only \(O(1+t+z)\) different ordinary blocks of G.

To see it, take the block chain of Q itself. Each nonbridge block contributing an edge has an ordinary site outside Q, since the shortest path is chordless. Two such blocks cannot be witnessed by the same component off Q. Between the blocks a joint of their chain, lying on Q, separates their off-Q sites. Thus there are at most t nonbridge blocks on the chain. For each two consecutive bridges the intervening vertex is low or has an incidence off Q. A component witnessing two different such junctions would bypass an intervening bridge. There are therefore at most \(t+z\) adjacencies of bridges, and the number of bridge runs is at most \(1+t\). This proves the count.

Within each nonbridge block the Q section is a genuine path. Omit its initial vertex to avoid all shared joints and pay a constant for any trivial section. The guarded disjoint-path estimate, applied in G with its **original** low count, gives for some fixed \(0<\delta<1\)
\[
                   d\ll 1+t+z+n\left(\frac{1+t+z}{n}\right)^\delta ,
\]
since \(1/N\le2/n\). Apply the exterior-vertex bound to \(G-(V(Q)\cup Y)\), which has treewidth at most two by joining the decompositions of its cycle and edge blocks at their joints. It gives
\[
                    n\ll d+1+y+z .
\]
Combine these inequalities and absorb to get \(n=O(1+y+z)\). For a nonempty G with the hypothesis of (2), \(y+z=0\) is impossible by §1 unless there are no off-Q vertices, in which case all vertices are low. This proves (2).

## 6. Many bounded thetas

Under the same guards, additionally use [polynomial fragmentation](../../astra63/polynomial_fragmentation.md#1-result). There is an absolute D for which (2) continues to hold when Y is only required to hit every physical theta with at most D vertices off Q.

Indeed let C be the coefficient in (2) and F the coefficient in both fragmentation bounds. Take a fixed integer \(R>2CF+4\). At \(N>R\), the strict comparison excludes every local fragmentation witness of order at most R, even with its allowed single identification. Remove at most \(F(n/R+z)\) sites to leave components of order at most \(FR^{1000}\). Set \(D=\lceil\max(2R,FR^{1000})\rceil\). Enlarge Y by the removed sites off Q. The remainder after also deleting Q has no theta, since every member would lie entirely in one of those components and avoid the original Y. Apply (2) and absorb the term \(CFn/R\). If \(N\le R\), all n sites are already within the cutoff D and (2) applies immediately.

Thus for a fixed sufficiently small \(\epsilon>0\) and \(z\le\epsilon n\), a maximal vertex-disjoint packing of these thetas off Q has \(\Omega(n)\) members, by using their vertex union as Y. The constants in §§5–6 depend also on their stated inputs. The first finite theorem alone does not give this linear packing. When the host is itself 2-connected and z is negligible, one could instead pay Q by the single-path estimate and invoke the cited exterior theorem even at width three. Section 5 handles the possible serial decomposition of a general receiver. None of these packings by itself furnishes a common simple cycle using several selected changes.
