# Pentagons joined by independent paths of lengths three and four

29 December 2026 UTC. This finite result treats one family with seams between designated triangles. The proof does not use a minimum graph, a comparison order, or a large-size threshold.

**Theorem.** Take a nonempty collection of disjoint pentagons in a simple graph. Pair their vertices, called sockets, by links each offering a simple path of length three and one of length four with the same two endpoints. The interiors avoid all pentagons and those of different links are disjoint. The two options within one link may overlap. Then some simple cycle has length \(4,8,16,\ldots\). Links joining two sockets on the same pentagon are allowed.

**Application.** In a cubic graph with a spanning triangle and pentagon factor, suppose some pentagons occur, every pentagon socket sends its seam to a triangle, and each triangle meeting a pentagon receives exactly two seams from pentagons. The unused triangle sockets can be joined arbitrarily among triangles. Ignoring these latter seams leaves the links of the theorem, by using the two possible triangle arcs. In particular this includes the case that every triangle has exactly one triangle neighbor and no two pentagons have a joining seam. It is complementary to the [triangle-independent result](mixed_factor.md). An induced subgraph is not required.

Assume there is no dyadic. Draw the multigraph \(Q\) on the pentagons with one edge per link. Preserve the actual socket at each end. The paths of length three and four are always available independently, even when two other links also join the same pentagons.

## 1. Small circuit tests

Assign each passage inside a pentagon the cost of one of the two arcs between its sockets and add the cost of its outgoing link. The menus at adjacent and diagonal sockets are respectively
\[
                      A=\{4,5,7,8\},\qquad D=[5,7].
\]
Every interval in this note denotes all its integers. On a simple circuit of at least two sites outside a loop, add the menus once at each site. They are independent. In particular \(Q\) has no triangle since every sum of three such menus contains 16.

A loop must have diagonal sockets, because adjacency gives four. Two disjoint diagonal pairs at one pentagon give eight. Indeed the two end edges of the four-vertex path remaining after deleting the fifth socket are a matching across the pairs. Use those two edges and both links at length three. At a loop pentagon the three free sockets have two types of augmented through menus containing the following sets
\[
                      F=[5,11],\qquad G=\{4,5,7,8,9,10\}.
\]
With loop at 0,2 in cyclic order \(0,1,2,3,4\), use F between 1 and 3 or 4, and G between 3 and 4. These sets follow from the local path enumeration below. Both give a hit with A or D. Thus a loop pentagon has three distinct neighbors outside it.

A pair of parallel links between different pentagons cannot use adjacent sockets at both ends, since \(A+A\) contains eight. There are at most three parallel links. For four, use the two unit arcs of the matching after deleting the remaining socket at each end. The two matchings cannot pair the four links in the same way, by the previous adjacency test. Thus they connect all four into one cycle of length \(4\cdot3+4=16\).

Consider the simple graph on the nonloop pentagons joining a pair whenever they have **at least two** parallel links. Call each such pair a bundle. This graph has maximum degree two and no triangle. There cannot be a simple path of three bundles. To see this, keep two links in each. At each middle pentagon use four sockets. In cyclic order there are two pairings by disjoint consecutive arcs covering the two alternative sets of gaps. At least one pairing connects each incoming link to one outgoing link, and the sum of those two arc lengths is two or three. The two outer pentagons independently choose either arc between their two contacts. This makes one simple cycle, with the two middle trajectories kept disjoint.
 The six linking paths supply the whole interval \([18,24]\), so the total range is full, starts at most at \(18+6+4=28\) and ends at least at \(24+4+6=34\). This forces 32.

## 2. Grouped sites and their actual menus

Contract the components of the bundle graph **for indexing only**. Every nonsingleton component consists of one bundle or a path of two bundles on three pentagons. There is no extra link between the leaves of such a path since \(Q\) has no triangle. Also keep a pentagon with its loop as a site. Every other singleton is called ordinary. We have a loopless multigraph \(J\) on the sites, retaining the remaining links with their distinct incidences. Any simple circuit of \(J\), including a digon, lifts to an actual simple cycle for each independent choice of one through passage at every site.

An ordinary site has A and D as above. On a loop site use F or G. In a nonsingleton site use the following **subsets** of augmented prices.
\[
\begin{array}{c|c|c}
 \text{type} &\text{position of the two ports}&\text{available subset}\\ \hline
 S_1&\text{same pentagon, adjacent}& A\cup[14,17]\\
 S_2&\text{same pentagon, diagonal}& D\cup[13,17]\\
 S_3&\text{middle and leaf of a three-pentagon site}& [9,15]\cup[19,24]\\
 B_2&\text{different pentagons of a two-pentagon site}&[9,15]\\
 B_3&\text{two leaves of a three-pentagon site}&[13,23]
\end{array}
\]

For the same-pentagon rows the two ports are on a leaf, since a middle pentagon has at most one free socket. Use just two links of the bundle there and the neighboring pentagon. Up to dihedral symmetries and exchanging the roles, the socket pairs are \((0,1)\) with \((0,2)\), or \((0,2)\) with \((0,2)\).
 Traverse a simple path through the two pentagons allowing both internal links, each at three or four, and add the outgoing price three or four. This gives the first two rows by [the finite socket check](check_suspended_pentagons.py), which also enumerates the single-loop case.

For a direct crossing of one bundle, one can use a link giving at most one diagonal pentagon turn. Otherwise every available link uses diagonal turns at both ends. The two sockets diagonal to a fixed socket are adjacent, contradicting the parallel test. Both \(A+A\) and \(A+D\) contain \([9,15]\). This proves the \(B_2\) row and the first interval of \(S_3\). For its higher interval, fix a link to the desired leaf. On the middle pentagon travel from the given port to the chosen link socket using the **other** leaf as in the first two rows. Combine \([14,17]\) or \([13,17]\) with A or D on the desired leaf. In every case \([19,24]\) is included.

For \(B_3\), if both leaves allow an adjacent turn to a bundle link from the requested port, take these two choices. Only the middle turn can be diagonal. If a leaf has no adjacent choice, its two bundle sockets are adjacent to each other, and their mates at the middle pentagon are diagonal. Both leaves cannot have this failure. If they did, use two links on each side and the two unit arcs on the leaves. Pair the four middle sockets by the two disjoint unit arcs available. They go across the two diagonal pairs, giving 16. Thus choose a link giving adjacency at the other leaf. Its middle socket is adjacent to at least one of the forced side's two diagonal mates. We again have at most one diagonal turn. Both \(A+A+A\) and \(A+A+D\) include \([13,23]\), proving the last row.

## 3. The allowed turns

Permit A at an ordinary site. At any other site permit F, G and the three S types. Call these latter five types strong. There is at least one permitted exit from every incoming port. At a bundle leaf there are at least two free sockets on the same pentagon. At the middle, if entered, one can choose a free leaf socket.

**Strong-turn test.** A simple circuit with one strong turn and all others permitted except possibly one arbitrary turn gives a dyadic. Here is the finite arithmetic check, with the small digon exception excluded by geometry.

* On two sites, summing any strong row with any row gives a power except possibly \(S_1,S_2\) paired with A or D. But this would require two links from the **same** original pentagon to an ordinary site, which would already put them in a common bundle component.
* On three sites, the 270 ordered sums of a strong, a permitted, and an arbitrary row all give hits.
* On four sites, all 1,620 ordered sums of one strong, two permitted and one arbitrary row are full intervals of excess at least \(-2\). Their widths are at least 10 since each row has width at least two and each strong row at least six. Adding any permitted row keeps the interval full, since its largest successive gap is at most six. Its excess cannot decrease since each permitted row has nonnegative excess. Apply this repeatedly for larger circuits.

These finite set tests can be replayed by starting at \(\{0\}\) and taking the union of its translates by each next row, as in [the checker](check_suspended_pentagons.py).

**Length test with no strong turn.** For a circuit of types \(A,D,B_2,B_3\), count each A or D as one unit, \(B_2\) as two and \(B_3\) as three. Write \(n\) for this total and \(q\) for the number of turns other than A. The summed price set contains the full interval
\[
                            [4n+q,8n-q].
\]
Indeed these are the minimum and maximum, and any two rows already give a full interval, which stays full when further rows are added.
 If \(q=0\) the interval contains a dyadic. If \(1\le q\le3\) a miss requires \(n\) itself a power of two. Otherwise there is a power strictly between \(4n\) and \(8n\), at least four away from each end by divisibility.

## 4. A longest permitted path

Take a longest simple path \(x_0,\ldots,x_m=v\) of \(J\) with every internal turn permitted. There is a link since every retained site has free sockets. At v every permitted exit leads to some earlier site, by maximality. Its suffix from the earlier site back to v closes by that link to a simple circuit, using a digon if needed. The only possibly unpermitted turn is at the earlier site, called the pivot.

The terminal v must be ordinary by the strong-turn test. There are two permitted exits there. They cannot lead to the same pivot. Indeed they would have to enter different original pentagons, since otherwise v belongs to that very bundle component. Two adjacent original pentagons in a bundle path cannot both see v, since that would give a triangle in \(Q\). Thus the two exits must reach the two leaves of a three-pentagon site. In this case the path edge leaving the pivot toward v uses one of the two leaves or the middle. In the former case one exit closes with \(S_1\) or \(S_2\). In the latter both close with \(S_3\). Either contradicts the strong-turn test.

Write the distinct pivots as \(i<p\). No internal site of the longer suffix is nonordinary, by the same test. In particular \(x_p\) is ordinary and \(p\le m-2\), since ordinary sites have no parallel links. The forward turns at both pivots, between the respective closing link and the next edge along the path, are not strong. Thus each suffix has only types in the length test and at most one non-A turn. It must have exactly one, and its effective length \(n_i\) or \(n_p\) is a power of two. In particular \(n_i>n_p\ge4\).

Use the portion from \(x_i\) to \(x_p\) and both closing links to v. This is another simple circuit. The turn at \(x_i\) is unchanged. The one at \(x_p\) is on an ordinary site, and v uses the two sockets adjacent to its old incoming socket, hence a diagonal pair. Consequently the length test applies with at most three non-A turns. Its effective length is
\[
                            n_i-n_p+2 .
\]
The extra weights of a possible bundle crossing at \(x_i\) occur in both the longer suffix and this circuit. The displayed number is at least six and congruent to two modulo four, so it is not a power of two. This final contradiction proves the theorem.

## Checks and limits

The [finite replay](check_suspended_pentagons.py) uses integer sets on actual local paths, separately checks the grouped passage bounds, and verifies the indicated sums. The [receipt](check_suspended_pentagons.txt) records the counts. This is a computer-assisted proof, without a proof-assistant certification. It does not address arbitrary seams to triangles with one or three pentagon contacts.
