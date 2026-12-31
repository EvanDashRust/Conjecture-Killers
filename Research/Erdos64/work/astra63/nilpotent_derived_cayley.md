# Erdős–Gyárfás for finite groups with nilpotent commutator subgroup

31 December 2026 UTC. Finite argument with a computer-assisted step. Use the [metabelian case](metabelian_cayley.md) including its length-32 certificate and [nilpotent Haar graphs](nilpotent_haar.md) including the two-lobe lift. No graph-order minima, growth assumptions or Erdős–Gyárfás comparisons occur.

**Theorem.** Let G be a finite group with nilpotent commutator subgroup. In a simple undirected Cayley graph on G with degree at least three there is a simple cycle of length a power of two. Equivalently for the group hypothesis, G has a normal nilpotent subgroup with abelian quotient. The theorem includes finite supersolvable groups by the elementary argument in §6.

For comparison [Burkhart](https://arxiv.org/abs/2611.05060) proves the conjecture in odd-order and finite nilpotent Cayley graphs. The proof below treats arbitrary parity. The metabelian length bound is not claimed here. Projected walks in intermediate graphs with parallel edges count their actual edge labels. All dyadics claimed in the physical graph have length at least four.

[Casafranca's November 2026 preprint](https://doi.org/10.5281/zenodo.24641531) reports an absolute bound of 256 for derived length at most three. That statement and the one here have different hypotheses. Nilpotence of the commutator subgroup need not bound the derived length by three. See [the explicit family with two hexagons per site](hexagon_girth_control.md) for the absence of a uniform length bound here. This calculation and its certificates are independent of the reported result for derived length three.

## 1. Removing a normal 2-subgroup

Use right multiplication and an inverse-closed set of nonidentity generators. Keep either three distinct involutions, one inverse pair and an involution, or two different inverse pairs of noninvolutions. Such a choice is possible. Pass to the subgroup they generate, which still has nilpotent commutator subgroup. It suffices to find a cycle there.

Let D be the commutator subgroup of this group, now called G, and let N be the Sylow 2-subgroup of D. It is characteristic in D and normal in G. We can work in \(G/N\), with its commutator subgroup now odd, by the following checks.

* A generator in N of order at least four gives a dyadic. Two distinct involutions there give one by alternating them for twice the order of their product.
* If y is an involutory generator in N and x a generator outside, put \(t=xyx^{-1}\). The order h of \(ty\) is a power of two, possibly one. Follow \((xyx^{-1}y)^h\). For \(h>1\) the vertices in N, read at the successive returns there, give the alternating \(t,y\) traversal of the dihedral subgroup, a simple \(2h\)-cycle. Indeed \(t\) cannot belong to the rotation subgroup \(\langle ty\rangle\), or both involutions would be its unique involution. For \(h=1\) these vertices are just \(1,t\) before closure. In both cases the intermediate vertices in \(Nx\) are the same list multiplied on the right by x. Thus the resulting simple cycle has length \(4h\).
* If two different generators \(x,y\) have the same nonidentity image, \((xy^{-1})^h\) is a simple \(2h\)-cycle, with h the order of \(xy^{-1}\) in N. Here \(h\ge2\) and the two alternating cosets are distinct. This includes coalescence of an inverse pair.

In all remaining cases the generator images are distinct and nonidentity. A simple dyadic cycle in the quotient lifts to one of length multiplied by the order of its transport in N, by following it for that many laps. We may therefore assume D odd. If D is abelian the [metabelian theorem](metabelian_cayley.md) applies. Otherwise D is a direct product of its Sylow subgroups with at least one nonabelian factor. We use standard finite nilpotent group facts. For the dimension argument below, a finite nilpotent group with cyclic abelianization is cyclic, by the first paragraph of [the induction on two lobes](nilpotent_haar.md#1-the-transfer-we-need).

## 2. The base and immediate obstructions

Take the quotient \(B=G/D\), abelian, with the given right-generator directions. An involution contributes a matching. An inverse pair contributes one oriented edge from b to \(b+x\) at each b, where x is the image of the first generator of that pair. Count these as separate physical labels even when x has order two, giving two parallel edges. A noninvolution with identity image gives one loop at each b. These are ordinary graph coverings, since no involution lies in D. In particular the two incidences of a loop lift via distinct generators.

Any base lobe of length 1, 2, 4, 8 or a higher power, with no repeated site before its return and no edge retraced, has nonidentity transport, under denial of the theorem. This follows from simplicity for a loop or a parallel pair and from dyadic avoidance otherwise. Thus the following configurations in B suffice.

* Two squares sharing just one site, or two disjoint squares joined by a four-edge path otherwise missing them.
* Two digons sharing just one site, or two disjoint digons joined by a two-edge path otherwise missing them. A digon uses two distinct edges.
* A loop at each end of a nonloop edge.

Each follows from [the two-lobe lift](nilpotent_haar.md#1-the-transfer-we-need), with respective charges 8 or 16, 4 or 8, and 4. A loop direction always has a nonloop direction available, since otherwise \(G=D\) would be a nontrivial nilpotent group equal to its commutator subgroup.

Also sufficient are three parallel edges and \(K_{2,3}\). The first follows from [the Haar theorem](nilpotent_haar.md#2-the-haar-graph) applied to a component of the lift on those edges. The second consists of three two-edge paths with the same two terminals and private middles. Apply the doubled-path version there. No use is made of missing contacts to the rest of B.

## 3. Reduction to thirteen small presentations

The table below uses the original generator roles, in particular whether an inverse pair in G induces the two oriented labels. The base is written additively. An entry in the matching column denotes an actual involutory generator in G.

| Name | B | Pair directions | Matching directions |
| --- | --- | --- | --- |
| k4 | \(\mathbb F_2^2\) | | \(e_1,e_2,e_1+e_2\) |
| cube | \(\mathbb F_2^3\) | | \(e_1,e_2,e_3\) |
| par | \(\mathbb F_2^2\) | | \(e_1,e_1,e_2\) |
| p2 through p6 | \(\mathbb Z/d\times\mathbb Z/2\), \(2\le d\le6\) | \((1,0)\) | \((0,1)\) |
| m2, m4, m5, m6 | \(\mathbb Z/(2d)\) | 1 | d |
| c4 | \(\mathbb Z/4\) | \(1,2\) | |

In the m row d is the number in the name. The k4 and m2 rows have isomorphic underlying graphs, but their translation actions differ.

**Three involutions.** The three nonzero shifts span a binary vector space. Rank one gives three parallel edges. Rank two gives k4 or par and rank three gives cube.

**An inverse pair and an involution.** With x the pair direction and y the matching shift, if \(y\notin\langle x\rangle\), use the two disjoint x rows linked by y. For \(d=\operatorname{ord}(x)\) at most six this gives the p rows. In the other case \(y\in\langle x\rangle\), the group \(B=\langle x\rangle\) has order \(2d\), and \(y=dx\). At \(d=1\) use three parallel edges. At \(d=3\) use \(K_{3,3}\), and at \(d=2,4,5,6\) use the m rows. In both configurations if \(d\ge7\) there is an ordinary ladder of seven rungs, using 0 through 6 and their y translates in x coordinates. The squares of rungs 0,1 and 5,6 have the required four-edge connection along a rail.

**Two inverse pairs.** Write x,y for their images.

* If \(y=\pm x\), use three parallel edges at order two, and otherwise two digons sharing just one site along the common direction.
* Suppose x has order two, exchanging the roles if needed. If y also has order two take two digons at the origin. Otherwise if \(2y\notin\langle x\rangle\), the digons on \(\{0,x\}\) and \(\{2y,2y+x\}\) have the path \(0,y,2y\) as a connection. The remaining possibility \(2y=x\) gives c4.
* Now both orders exceed two and \(x\ne\pm y\). For either sign of y, consider the square on \(0,x,x+y,y\) and its negative. These are simple. If they meet only at 0, we are done. Otherwise
  \[
                       2x+y=0,\quad x+2y=0,\quad
                          \text{or}\quad 2x+2y=0 .
  \]
  The same alternative must hold with y negated. If one generator is plus or minus twice the other, orient and name them so \(y=-2x\). The other test forces \(4x=0,\ 5x=0\) or \(6x=0\). The first is excluded by the order of y. At order five B gives \(K_5\). At order six it gives \(K_{2,2,2}\), since the differences missing between distinct sites are just 3. Both contain \(K_{2,3}\).
* Otherwise \(2x+2y=2x-2y=0\). Both x,y have order four and \(2x=2y\), with \(y-x\notin\langle x\rangle\). Thus the base is \(K_{4,4}\), with parts given by parity in the x coordinate using generators \(x,y-x\) of \(\mathbb Z/4\times\mathbb Z/2\). Again use \(K_{2,3}\).

This completes the reduction without a search over orders of abelian groups.

## 4. What must happen in an intermediate cover

Choose an odd prime p for a nonabelian Sylow subgroup of D. Put
\[
                     K=D^p[D,D],\qquad V=D/K,
\]
where \(D^p\) is generated by all p-th powers. This characteristic subgroup K is normal in G and nilpotent. The vector space V over \(\mathbb F_p\) has dimension at least two. Indeed the nonabelian Sylow p-subgroup has noncyclic abelianization. Modulo p this abelian p-group has dimension at least two, and the other Sylow factors disappear. The intermediate graph X on \(G/K\) covers B with deck group V. Its labeled edges can still be parallel. The physical graph is a regular K-cover of X.

Orient the edges of B as for [abelian lifts](metabelian_cayley.md#1-a-finite-list-of-local-obstructions). Take the signed incidence cycle space \(\mathcal C\) of B over \(\mathbb F_p\), with dimension \(r=|E|-|B|+1\), using multiplicity. The net signed edge count of a closed walk belongs to this space. Fix representatives of the cosets in \(G/K\). The edge labels in V give a linear voltage map \(\phi:\mathcal C\to V\). It is surjective because X is connected and one can reach any specified sheet over zero from the identity. Thus
\[
                            \dim\ker\phi\le r-2.                 \tag{1}
\]
The kernel is invariant under every translation of B preserving generator roles. More precisely translation by b lifts to left multiplication by any representative over b in \(G/K\). On net differences between sheets over a common base site this acts by conjugation on V by that representative. Consequently the voltage of the translated count vector of a closed walk is the same automorphic image of its former voltage. Closed walk counts span \(\mathcal C\) by a spanning tree, so the invariance holds for all kernel vectors. In the case of parallel directions the edges are translated **with** their labels. A matching can reverse orientation, changing sign.

We now show for every row in §3 and every odd p that X has two disjoint simple lobes of power-of-two lengths \(a,b\ge2\), joined by a path of length d otherwise disjoint from them, with \(a+b+2d\) a power of two. This suffices. In the physical K-cover both lobes have nonidentity transport by the same reasoning as §2, and the two-lobe lemma applies.

## 5. The finite templates and verification for all odd primes

Use [the words](nil_lift_tiles.json) and [the independent checker](check_nil_lift_tiles.py). The checker reconstructs B from the table. Labels \(1,2,3\) indicate generators in the displayed order, using the pair direction first where applicable. The negative of a pair label means its inverse. The binary vector spaces use bitwise addition, and the p row represents \((i,j)\) by \(i+dj\). The c4 row has two pair directions. No generator is changed to a matching because it becomes involutory in a quotient.

Each template consists of three words L,M,R, respectively the left lobe, connector and right lobe. Start L and M at the identity. Start R at the end of M. The two lobes must project to closed walks in B and be cyclically nonbacktracking, both powers of two in length and at least two. The connector has positive length and the charge is a power. Record all the visited sites as their base site plus their cumulative signed edge vectors, using the common starting frame. In this list keep each lobe without its final site and the connector without its two ends. Thus the two intended joints have not been duplicated.

At each node maintain known zero relations as a basis H. Start with the empty list. If the rank already exceeds \(r-2\), (1) rules out the node. Otherwise choose a template satisfying two tests.

1. Both lobe counts lie in the span of H. This makes both lobes closed in X.
2. For every two positions in the retained list at the same base site, the difference of their signed vectors lies **outside** the known span.

The second test is just a progress test. It does not assert the two sites in X are different. Any actual coincidence would give a further zero relation on a cycle vector, since it is a difference of walks to a common endpoint. For every such potential relation extend H by the vector and all its signed translates, and recurse. If there is no coincidence at any positions, the template has the required two genuine lobes and path in X. For length two the nonbacktracking test guarantees different edges. Rank increases strictly on each child. Thus if these choices succeed at every reached node the result follows by induction. The same reduced basis can be reused at multiple nodes.

For a fixed odd prime, all these tests are elementary row operations over its field. To cover every prime, first do the same computation over the rationals. Use integer rows. On eliminating a coordinate by a pivot, multiply by the pivot and subtract the old coordinate times the pivot row, then divide a nonzero result by its content and normalize sign. Mark **all odd prime factors of all nonzero pivots and contents**, including intermediate reductions. For every other odd prime the rows remain legitimate known relations modulo p, the pivots stay nonzero and the recorded independent rows in distinct pivot columns remain independent. The zero-span tests remain valid. Any real collision still has its prescribed child. One does not need any nonzero voltage inference from rational independence. Run the finite-field check from scratch for every marked prime.

Run `python -B check_nil_lift_tiles.py` with Python 3.10 or later and assertions. The [receipt](check_nil_lift_tiles.txt) lists the finite exceptional sets and a total of 826 reached basis states, including the rank stops. The [optional search](find_nil_lift_tiles.py) generated the templates by exploring quotients of the integral voltage graph, with bounded sampled choices of connecting paths. The proof does not assume completeness of that search or rely on the sampling probabilities. The replay uses only the signed edge data and the operations just described. The finite steps are not proof-assistant certified.

For an additional replay, [the second verifier](check_derived_lift_independent.py) uses the edges off a spanning tree as coordinates. It walks the words at each translated origin and uses rational fractions with explicit noninvertible prime factors. Its [907 states](check_derived_lift_independent.txt) need not coincide with those of the first computation as the exceptional-prime lists and branching orders can differ. Both use the same words. There is also a [direct abelian three-shift proof](abelian_haar_direct.md). For separate extensions see [characters on several layers](character_dumbbell_lifts.md) and [cyclic normal directions](cyclic_normal_directions.md), including [a table-free bound](cayley_exit_no_table.md).

## 6. Consequence for supersolvable groups

A finite supersolvable group has a normal series of G-invariant subgroups with cyclic factors. The action of G on each cyclic factor by conjugation has abelian image. Thus D acts trivially on each factor. Intersecting this series with D gives a central series of D, proving its nilpotence. This proves the stated special case. Nothing here asserts that all finite solvable groups have nilpotent commutator subgroups or that an arbitrary graph has such a group action.
