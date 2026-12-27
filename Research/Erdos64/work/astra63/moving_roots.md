# Prescribing many cubic stars by moving a root

This is a generalization and simplification of [the two-star word argument](restore_stars.md). The number of prescribed stars can grow. No minimum order, connectivity assumption on the residual graph, or classification of small shores is needed.

**Theorem.** Let G be finite, simple, cubic and dyadic-free. Take any nonempty set S of sites at pairwise distances at least four. At each site choose **any** one of the three possible pairings of two edges, leaving the third as a singleton. Then G has a normal partition by simple paths containing all these specified two-edge and one-edge paths. All except at most
\[
                           3(3|S|-1)
\]
of the remaining paths have lengths in
\[
                           1,2,3,5,9,17,\ldots .                 \tag{1}
\]
The exceptional bound concerns the number of paths and places no cap on their individual lengths. Before repairing nonsimple trails, the count of exceptions is at most \(3|S|-1\). The clocks on their internal sequences are specified below.

More generally allow \(G[S]\) to be a matching plus isolated vertices, with every edge of that matching prescribed as the common singleton at its two ends. Require that each site outside S has at most one neighbor in S, and that every adjacent pair of outside sites meeting S has the **same** neighbor in S. With \(r=|N_G(S)-S|\), replace the displayed bound by \(3\max(0,r-1)\). In particular two adjacent sites off a triangle are allowed and have bound nine. If several sites are pairwise at distance at least four the two requirements on the exterior are automatic.

The proof first gives a coefficient one in the nonuniform word test. A parity in a scalar alphabet, or the final simplicity repair keeping every exceptional length fixed, is not asserted. The [two-star control](two_stars.md) distinguishes the scalar obstruction with extra leaves.

### Relation to prescriptions without a length requirement

Justin Williams's [*Separating marked vertices in minimum path decompositions*](https://gallaiatlas.com/papers/odd-shores/) gives an unweighted simultaneous prescription for centers at distance at least three when all other sites are odd. The result here concerns the indicated power-related length list and its exception budget at the stated spacing. No priority claim is made for prescribing turns alone.

## The path sum with designated roots

For a graph K and a subset R of its sites of degree at most two, let
\[
              Z(K,R;B)=\sum_{\mathcal P}\prod_{P\in\mathcal P}
                                         B(\mathbf v(P)),
\]
where the sum uses vertex-disjoint nontrivial simple paths pairing any subset of R. Other members of R may occur internally. Include the empty family. Here B is a reversal-symmetric vertex-word weight, with value one at the empty word and at any singleton.

Take a simple path Q in K from \(b\in R\) to a different \(a\in R\), and suppose the other neighbor of a besides its predecessor, if present, does not belong to \(R-V(Q)\). Put
\[
        K'=K-V(Q),\quad R'=R-V(Q).
\]
If the other neighbor y survives in \(K'\), add y to \(R'\). It will be called the new root. Write \(M=1+t[Q]\), where the bracket picks precisely the oriented vertex word from b to a. Use the [concatenation algebra](colored_forests.md#the-word-calculation) with reversal denoted by a star. Then
\[
              [t]Z(K,R;M B M^*)=Z(K',R';B).                       \tag{2}
\]

Indeed in the coefficient one path uses the marked block, starting at b up to reversal. It either ends at a, or continues along ay and then a nontrivial path from y to a surviving root. These give respectively the terms not using y as an endpoint and those using it. In the first case y can be internal on another path. In the second the remainder after a includes y and its full vertex word receives the B weight. Conversely these two cases uniquely restore the marked path and all other paths. Nontriviality in the second case uses \(y\notin R-V(Q)\). There is no second use of a marker at a repeated vertex.

## An admissible choice always exists

Assume K is subcubic and \(K[R]\) is a forest. If any component contains two roots, one can use (2) so that

* either a,b are nonadjacent or Q is their single edge,
* \(R'\) also has maximum site degree at most two in \(K'\), and
* \(K'[R']\) is again a forest.

If R is independent, any path between two roots works, with any other roots on its interior simply consumed. A surviving y is a new root of degree at most two because ay is removed. Adding it to a subset of the old independent set cannot create a cycle.

Otherwise \(K[R]\) is a linear forest. Take a nontrivial path component of it, use a as an end and b its adjacent root. Use their single edge for Q. The other neighbor y, if present, is outside R. The only possible failure is a new cycle through y in \(K'[R']\). All its sites other than y are old roots, and each already uses both its K incidences on the cycle. The only other incidence at y is ya. Thus the cycle has just that one edge to the rest of K.

In the failure case repeat the proposed operation in the **original K**, this time taking a root c adjacent to y on that cycle and its next root d on the cycle. Use the edge from d to c as Q. The only new root is y again. After removing c,d the old cycle is broken and y cannot be on another cycle, since ya was the only exterior edge there. The old roots alone were already acyclic. This proves the choice, including when the old cycle has just three sites.

The argument is local and uses no distance estimate. A cycle component wholly in R would be a real obstruction to this induction. Every nonempty step decreases the number of roots by at least one. Thus at most \(\max(0,|R|-1)\) steps lead to a graph with at most one root in each component, where Z is one. All paths \(Q_i\) of the steps are vertex-disjoint.

## Consequence for a forest in the residual graph

Let W be any subcubic dyadic-free graph with all degrees two or three and with no component that is a cycle. Take its bivalent sites as the initial R. They induce a linear forest, since a cycle on them could have no other incidence in W. Keep the steps \(Q_1,\ldots,Q_m\) in their chosen order.

Starting with the scalar order series \(B_{m+1}=T(z)/z\), \(T=z+z^2+z^4+\cdots\), define, on all the sites of the original W,
\[
      B_i=M_iB_{i+1}M_i^*,\qquad M_i=1+t_i[Q_i],\qquad A_i=B_i^{-1},
\]
using a different formal variable at each step. The cyclic transforms of \(M_i,M_i^*\) are zero on every simple cycle. Indeed using two copies would repeat a site and using the one word would require its ends to be adjacent in W. The graphs at the steps are **induced**, so adjacent ends are allowed only for the single-edge word, which cannot close to a simple cycle. Thus the [product formula](colored_forests.md#the-word-calculation) gives the power indicator on simple cycles for each \(A_i\). Inversion preserves the cyclic transform in characteristic two. The singleton weights are one.

By (2) the coefficient of \(t_1\cdots t_m\) in \(Z(W,R;B_1)\) is one, with the empty product interpreted in the usual way. The [residual forest evaluation](restore_stars.md#the-residual-graph-and-a-forest-evaluation) therefore gives a spanning linear forest D with the following properties.

1. \(F=W-E(D)\) is a forest. Each tree contains at most one bivalent site of W. A tree with none has even order.
2. The \(Q_i\) appear as actual consecutive subpaths in D. In their step order, remove the **sites** of each \(Q_i\) from the corresponding component word, reversing the reading direction if needed. Each is an end segment of the then remaining word, from a to b going inward.
3. In every component the final number of remaining sites is either zero or a power of two.

For 2 and 3, expand \(A_i=(M_i^*)^{-1}A_{i+1}M_i^{-1}\). Exactly one copy of the marked word is required across all components for each i. It is removed at the left as a reversed prefix, or at the right as a forward suffix. The final scalar order weight \(1+T\) has precisely the support stated. This proves a simultaneous assertion about one forest. In particular there are at most m components whose orders are not powers.

One may prescribe **any** first path between roots when the roots are initially independent. This is a useful way to retain one specified real crossing in the forest. Later choices may be restricted by new roots. It does not preserve a marked path under arbitrary subsequent alterations of the physical graph.

## Normal partitions and actual simplicity

Use \(W=G-S\). It has only degrees two and three with root set \(R=N_G(S)-S\). Every edge internal to R has both ends at neighbors of a **single** deleted center. No three roots form a path in R, since its two edges would have to use the same center and would give a square. Thus the initial root subgraph is a matching with possible isolates. There is no all-bivalent cycle component.

Use the same coefficient in the [open-trail evaluation](restore_stars.md#from-a-marked-forest-to-simple-paths). To recall its scope, a normal open-trail system uses distinct edges and has each cubic vertex as an endpoint exactly once, every bivalent never. Each site occurs internally once, so the internal sequences give a spanning linear forest. Conversely orient F from each cubic site exactly once and from each root zero times, using all edges. A doubly directed edge is a singleton, a singly directed edge supplies the tip at its head. Each unicyclic rootless component contributes two choices, a tree with a root one choice, and a rootless tree its order minus one. No other component can be oriented. Thus the total weighted count with \(A_1\) on the internal words is the forest count above.

In extracting the coefficient of the m markers, at most m trails receive marked words. A nonsingleton trail receiving none has length one more than a power, by its internal scalar weight. The nonsimple ones among the unmarked trails cancel by the [even pairing calculation](forest_turns.md#removal-of-nonsimple-trails). To be explicit, hold all marked trails and the allocation of variables fixed, then fix each remaining trail's edge set and ends. Its unmarked contribution depends just on length. At any repeated site in its closure by an extra edge there are an even number of tours by fixing the other pairings first. No marked degree or price is extracted from such an unmarked trail. Thus we may choose a system where every unmarked trail is simple. The F associated with this particular choice need not still satisfy the forest condition. There are at most \(2m\) endpoint repetitions left, since no site can have two internal occurrences.

Here is why the repair of the previous note also applies to arbitrarily many deleted stars. No cycle in W has only one cubic site. The remaining sites of such a cycle would be consecutive roots, hence just two by the matching property. Both would be adjacent to the same cubic site and to the same deleted center, giving a square. Nor can a component of W be a theta between just two cubic sites with all its other sites bivalent. The three arms have lengths at most three. There cannot be two unit arms by simplicity, two length-two arms by square exclusion, or a unit and a length-three arm. Thus at least two arms have length three. Each of those has a pair of adjacent roots and the two pairs see different deleted centers, since one center cannot have four distinct neighbors. Replacing the middle edge in each of the two arms by the true two-edge path through its center now gives a simple octagon in G. This uses the two centers **only for the original cycle exclusion**.

It follows that at any nonsimple trail, starting at one of its repeated ends gives a simple cycle back to that end with a cubic site distinct from both ends somewhere on the cycle. Otherwise starting at the opposite end is also possible and the two cycles would exhaust a prohibited theta component. At this third cubic site take the other trail ending there. Switch it onto the arc avoiding its other endpoint as in [the endpoint repair](restore_stars.md#from-a-marked-forest-to-simple-paths), leaving the other arc and the old tail together. The switch removes at least one repetition, introduces none, and affects at most one additional previously unmarked trail. Thus the simple outcome has at most \(m+2m\) paths of unrestricted lengths. Every switch uses only edges of W, keeps the actual endpoint set unchanged, and makes no assertion about the prices on changed trails. Finally install the prescribed stars. Each outside root receives its one remaining endpoint. Each site in S receives its singleton end once and the desired turn through its other edges.

The theorem treats simultaneous local prescriptions. It gives no upper bound on the **sum** of the exceptional physical lengths. The marker count alone does not force a dyadic contradiction at a minimum. In particular it does not turn the unrestricted ends of a marker-to-marker segment into a free scalar shift.

Run `python -B check_moving_roots.py` for the [replay](check_moving_roots.py) and [receipt](check_moving_roots.txt). The checker exercises the safe-choice and cycle-avoidance step in small subcubic graphs, checks the path-sum coefficient by direct enumeration on residual graphs, and verifies the corresponding marked-forest restrictions with actual vertex words. It imports small graph routines from [the two-star checks](check_restore_stars.py).
