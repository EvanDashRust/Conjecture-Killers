# Escaping a compact arm and reaching two fresh directions

29 December 2026 UTC. We use [the oriented shores](oriented_shores.md) and the two orientations of [their spacing test](oriented_spacing.md). The first part is a finite comparison and supports an explicit exponential toll at arbitrary prescribed lengths. The second is a fixed-length consequence of the marked local law. Neither proves a disjoint linkage to a designated distant reservoir.

Let X be simple, finite, dyadic-free of order \(n\le N\) in the one-defect comparison. For each selected index i retain its compact 2-connected \(J_i\) of order at most K. These have disjoint vertex sets. All external edges from \(J_i\) away from its pole \(y_i\) are the two specified edges to \(x_i\), and \(y_i\) has degree two in \(J_i\) and a chosen outside edge to \(w_i\ne x_i\). All J sites are full in X. Neither list of outside endpoints meets any selected J, and the two lists are disjoint from each other.

Take a common orientation, writing \(a_i=x_i,q_i=w_i\) for every i, or \(a_i=w_i,q_i=x_i\) for every i. The \(q_i\) are distinct. Let H contain every \(a_i\), all sites below degree three, and any other forbidden sites. Pad to \(h=|H|\ge3\) when needed. Discard at most \(2h\) arms whose \(J_i\) or \(q_i\) meets H.

## 1. A finite bound on arms without an escape

Put \(F=X-H\). Fix \(r\ge1\). An escape is any simple path of r edges from \(q_i\) inside \(F-J_i\). Write
\[
                  B=6r+K+2 .
\]
The number of remaining indices with no escape is at most
\[
                (h+1)3^{2B+2}
                   +2Bh\bigl(1+\lceil\log_2(B+1)\rceil\bigr).        \tag{1}
\]

For a failed index let \(C_i\) be the component of \(F-J_i\) containing \(q_i\), and \(U_i=C_i\cup V(J_i)\). It is connected and every edge of F from \(U_i\) to its exterior starts at \(y_i\). Indeed all other J contacts lead to \(x_i\), which is either deleted or \(q_i\), and \(C_i\) has no other outside contact off J.

Every simple path in \(C_i\) has fewer than \(2r\) vertices. Approach it from \(q_i\) to the first hit and follow the longer half from there. A path on \(2r\) vertices would give at least r edges. Thus any simple path of \(F[U_i]\) has at most B vertices by breaking at \(y_i\) and, if present, \(x_i\). There are at most three remaining sections, each entirely in \(C_i\) or entirely in \(J_i\), and at most K visited J sites in total.

Retain \(F[U_i]\) and all edges from \(U_i\) to H. Merge the encountered labels to z. A duplicate gives a two-step opening between distinct labels. Otherwise all \(U_i\) sites are full. In particular \(y_i\) has two edges in J and its required edge to \(w_i\), whether \(w_i\) is a label or is \(q_i\). This is the use of the chosen neighbor; every other exterior direction at y may be dropped. Only z can fail to be full. A leaf z could be pruned, yielding a forbidden smaller one-defect graph. Otherwise a dyadic is forced, at order at most \(n-h+1<N\). It must open at z between two distinct original labels, since otherwise it was physical. Thus each failure gives a power opening of price at most \(B+1\) with interior in \(U_i\).

### Counting overlaps

A component of F on which every path has at most \(2B+1\) vertices is charged in its entirety. For any set S containing H the number of components of \(X-S\) is at most \(2|S|+1\). Indeed omit one component when any exist and use 2-degeneracy at strict order on the other components with all incidences to S. When S includes H all their sites are full, so some site of S has degree at most two. Remove it and the at most two components it meets. Continue, with no loss at sites still in the remaining components. Apply a depth-first forest on the charged components and successively add its levels to H. At each step each remaining component gives at most one next-level site, as incomparable subtrees have no edge between them. This gives the first term in (1).

In every other component, the \(U_i\)'s are laminar. No two can cover the component between them. Indeed a simple path missing \(y_i\) lies on one side of \(U_i\); when it uses \(y_i\) each side of that path on deletion of the site lies entirely inside \(U_i\) or entirely outside. If the exterior is contained in \(U_j\), such a path has at most \(2B+1\) vertices. For intersecting \(U_i,U_j\), take a path from the intersection to a point outside both. It meets their two distinct outlets. If \(y_i\) comes first then \(y_i\in U_j,\ y_j\notin U_i\), because the path must leave \(U_i\) through its sole outlet. The connected set \(U_i\) cannot then leave \(U_j\), proving strict containment.

A chain of these sets has at most B members. A path from the smallest to the exterior of the largest meets the distinct outlets before and including its last vertex in the largest. Split into at most B antichains by nesting depth. On each antichain the openings constructed above have disjoint open interiors. At one price P two parallel openings give a physical cycle of length \(2P\), and any simple dyadic cycle in the projection lifts by the same multiplier P. Therefore each projection on H has at most \(2h\) edges by the order comparison. Summing over antichains and prices gives the other term of (1).

### Simultaneous choices

Choose a maximal collection of escapes whose supports, **including the corresponding J sites**, are pairwise disjoint. If there are t such choices, add the supports to H. They cost at most \((K+r+1)t\) vertices. The remaining indices either meet this enlarged forbidden set or have no r-edge escape from it in the prescribed complement. Applying (1) again to the enlarged set gives, for m original arms,
\[
                      m\le 3^{O(K+r)}\bigl(1+h+t\bigr).         \tag{2}
\]
This retains a linear family for any fixed r when \(m=\Omega(n)\) and \(h=o(n)\). It does not require bounded-degree thinning or a compactness argument.

For fixed K and any fixed \(\delta>0\), if \(m/(1+h)\) grows, one may take \(r\) a sufficiently small positive constant times \(\log(m/(1+h))\) and still obtain at least
\[
                       \Omega_{K,\delta}\bigl(m^{1-\delta}(1+h)^\delta\bigr)
\]
disjoint choices, for \(0<\delta<1\).

## 2. Two continuing directions after a bounded stem

Now take a sequence \(n\to\infty,\ n\le N,\ h=o(n),\ m=\Omega(n)\), with K fixed. For every fixed r, linearly many indices can be retained with the following additional data.

1. In \(X-(H\cup V(J_i))\), a bounded simple stem starting at \(q_i\), possibly trivial, ends at a site \(p_i\).
2. At \(p_i\) there are two continuing simple paths of length r meeting the stem and one another just at \(p_i\), in the same exterior graph.
3. These paths, stems and J supports for different retained indices are vertex-disjoint and avoid H. All their exterior edge incidences are actual. The original path from \(a_i\) to \(q_i\) still has a power and a unit change available. The path extended to \(p_i\) still has a unit change and is bounded in order. One may thin to equal stem lengths and common values of these prices.

On any subsequence giving one limiting law below, the stem bound can be fixed before r, although the retained linear fraction may depend on r. Alternatively one can use paths of bounded length, depending on r, that reach **distance** r from \(p_i\) in a common residual graph obtained by enlarging H by \(o(n)\) vertices. No distance in the original X including the high-degree labels is asserted.

### Proof

Enlarge H by a slowly growing high-degree cut so that the degrees in \(F=X-H\) are uniformly integrable at a uniform retained site. The diagonal selection in [bounded interval packing](bounded_interval_packing.md#1-delete-a-sparse-set-and-recover-almost-every-star) applies since the total X degree is \(O(n)\) by 2-degeneracy after removing one vertex. Discard arms losing a q or J. There are \(o(n)\) such losses.

Take a limit from a uniform F vertex, marking every vertex with an edge to H. Keep flags for the retained q sites, their specific J pieces and the orientation. This is local finite-valued data since an index and its J are disjoint from the other such supports; for example flag the connected edges of \(J_i+q_i\) used to display the incidence. The law is locally finite with finite expected degree and unimodular. At each fixed power, projection and maximal disjoint path selection off H show that the marked component has at most one missing edge per site and remains dyadic-free on joining its marks to a common apex. Indeed a fixed-radius neighborhood of \(o(n)\) bad sites has vanishing probability by uniform integrability. All fixed finite order comparisons hold. The same argument as in the cited local-limit construction excludes finite components by folding their lost incidences. No circumference bound is used in these steps.

We use just the **marked event** of [the infinite-block dichotomy](unique_block.md#proof). Its proof in that case needs the unimodular law above and its finite comparisons. There is no need for 2-connectivity of X. The [finite-block comparison](vertex_rank.md#the-two-possible-kinds-of-turns) excludes absence of infinite blocks, [infinite recurrence](infinite_recurrence.md) and [infinite turns](infinite_turn.md) exclude several, and the [two-ended](two_ended_marks.md) and [many-ended](many_ends.md) tests leave a unique one-ended infinite block, with finite attached parts.

A q root has positive probability. Its component has a mark since its labeled side of the channel meets H. Almost surely the component of q after removing its J is infinite. For each fixed r this follows by (1), since the absence of any such r-path is detected within a bounded neighborhood and costs \(o(n)\) q roots. Take all r.

There are two disjoint rays in the infinite block by two-connectivity, applying finite Menger from two distinct starts to successively remote spheres and then taking a locally finite subsequential limit. Their tails avoid the given finite J. Since the component is one-ended, both tails belong to the same surviving infinite component as q. Join these two tails by a path internally disjoint from both, giving a double ray. Connect q to its first hit on this double ray. This supplies the desired stem and two rays. No stationary distribution on that particular double ray is needed.

Choose a fixed stem bound retaining positive q-root probability under this limiting law, by increasing finite bounds. For each fixed r take r edges on each ray. For the distance version continue until first reaching distance r, using local finiteness to guarantee this is finite, and bound both lengths by a sufficiently large constant retaining positive probability. The q, J, stem and both continuing sections form a finite-radius test, with any distance tests made in F. Bound the size of the ball of twice the test radius at a further fixed loss of probability. Transfer to the finite graphs and greedily select disjoint supports, losing at most this ball size per choice. This proves the linear supply. The fixed-r formulation on the full sequence follows by contradiction if no uniform bounds worked at that r, passing to a subsequence and applying this proof.

The conclusion is a fork **after a stem**, not two disjoint departures starting at \(q_i\). The power supplied at \(q_i\) is not silently translated by the stem and treated as another power at the fork. The local-limit part relies on the earlier written comparison and recurrence results. It is not a formal verification.
