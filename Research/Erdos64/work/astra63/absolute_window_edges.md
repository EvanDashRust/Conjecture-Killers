# Bounded physical lengths in the strict window at arbitrary degrees

31 December 2026 UTC. This is a written refinement of [the finite odd-part result](odd_part_compactness.md). The conclusion concerns actual bounded lengths in the original graph, including the exponent. It uses no order license. Its inputs include [the rounded score and linear bound](third_window.md), [the spare marked-pair lemma](spare_marked_pair.md), [bounded-menu projection](DyadicStepProjection.md) and the marked-limit results cited below. No numerical value of the final cutoff is asserted.

## 1. Statement

Use \({\cal W}=\{\ell:\ D/2<\ell<2D/3\text{ for a power of two }D\}\) on positive integers. There are absolute finite constants \(K,C\) such that every finite simple dyadic-free graph G, of order n with d sites below degree three, satisfies
\[
                            n\le C(d+|T|)                       \tag{1}
\]
whenever the **edge set** T meets all cycles in the window of length at most K. A maximal edge-disjoint packing of these cycles therefore has size at least \((n/C-d)/K\). There is no maximum degree, order minimum, connectivity or prescribed comparison test. A sparse **vertex** set can touch an uncontrolled number of edges in this argument.

It suffices to prove the statement for \(T=\varnothing\), since deleting T costs at most \(2|T|\) new lows. Suppose contrary graphs have \(d=o(n)\) and miss all simple window cycles through cutoffs tending to infinity. We have \(n\to\infty\) by [the finite theorem](third_window.md#1-finite-theorem). The main issue is deleting a small set of high vertices. We obtain a restriction conditional on a **particular path** between two different marks in the local limit, and use the earlier stationary arguments to force the test on all pairs.

## 2. The additional test in the limit

Apply the [uniform-root construction](apex_limit.md#choosing-the-thresholds), including the low sites and all vertices above a sufficiently slowly growing degree threshold in a set Y of size \(o(n)\). The edge bound needed here and on equal-price projections is [Liu and Montgomery](https://arxiv.org/abs/2010.15802). After subselection, the original degrees of surviving sites are uniformly integrable at a uniform survivor. Write \(F=G-Y\) and mark sites with a neighbor in Y. Every fixed-radius neighborhood of a set of \(o(n)\) sites in F has \(o(n)\) sites by iterating uniform integrability. The locally finite unimodular limit L on the component of a uniform root has finite expected degree.

In L the degree at every site is at least three counting one additional incidence at a mark. No cycle in L is dyadic or has length in the window. Adding a common new site z at all marks does not create a dyadic. Indeed at any fixed power \(p\ge2\) the family of internally disjoint p-edge paths between distinct Y sites, missing Y internally, has size \(O(|Y|)\) by simple projection and dyadic multiplication. At two this handles any site with multiple Y edges. For a fixed power \(p\ge4\), off the interiors of a maximal such family no \(p-2\) path between different marks can occur. A common true Y end would already close a dyadic. Use every fixed price in turn and transfer the resulting local tests. The apex is not part of the rooted law.

Here is an extra restriction almost surely throughout L.

> If two different marks a,b have a simple a,b path of length \(p-2\) for \(p\in{\cal W}\), their simple a,b length menu cannot contain a finite subset with difference gcd one or two.

Suppose the restriction fails with positive probability. By countability and visibility choose one fixed finite pattern consisting of the favorable path together with simple paths witnessing the gcd, all between those same two marked sites. Its vertices have uniformly bounded distance from one another. Its occurrence has positive local probability at some bounded radius of the root. A maximal disjoint family of copies in F has size \(\Omega(n)\) eventually. Otherwise its vertex set has size \(o(n)\), and every root witnessing the pattern lies in a fixed-radius neighborhood of that set, impossible by uniform integrability.

In each copy choose one actual Y edge at each designated end. These do not lead to the same label. Otherwise the first path closes a physical window cycle of fixed length p. Nor can two copies yield the same pair, since their two indicated paths with the four edges to Y would give a physical simple cycle of length \(2p\), still in the window. Both lengths are within the cutoff eventually. The projection is thus simple on Y. Its links have private supports and the prices from each copy with two added units. Each menu is nonconstant of bounded price and has difference gcd one or two. [Dyadic-step projection](DyadicStepProjection.md#theorem) with singleton trees and this fixed menu bound gives \(O(|Y|)\) links. For any simple projected cycle the labels are distinct, all open supports are disjoint, and the path used in one copy never has to coexist with another option in that same copy. The contradiction proves the additional restriction.

## 3. No finite component and no finite side at one vertex

Suppose there is a nonempty finite connected set in L with at most one outside neighbor. Keep it and that neighbor when present. Only the neighbor can have degree below two. There is a nonbridge block B of order at least three such that all but at most one of its bivalents are marked in L. Indeed take an end block on a side away from the possible neighbor, or the whole graph if already 2-connected. A tree would have two leaves. In the block tree at most one end could be a bridge or have the possible neighbor as a noncut site. Every site private to the other end has all its L incidences there.

By [the finite theorem](third_window.md#1-finite-theorem) the only possibility with at most three bivalents is a triangle. This would have two marked sites with a common neighbor, which is forbidden. Thus there are at least four bivalents. Retain marks only at the marked bivalents of B, numbering at least three. Adjoin z to these sites in B. The resulting graph is dyadic-free and has at most one bivalent. By the finite theorem it has a window cycle, necessarily through z. This supplies a simple path of the required length between two distinct marked bivalents of B.

But B has no square, pentagon or octagon, and no pair of its marked bivalents shares a neighbor. The [spare marked-pair lemma](spare_marked_pair.md) gives difference gcd one or two **on that very pair**. This contradicts §2. In particular L is infinite and cannot have any nonempty finite hanging group.

## 4. Every marked pair in the remaining marked component

Condition on the invariant event that L contains some mark, if it has positive probability. The [marked component proof](one_hub.md#marked-components) applies through its reduction to a unique one-ended 2-connected infinite block, which is all of L. Its finite groups are trivial here by §3. All nonlive bivalents have genuine marks. The reduction uses no further finite comparison or positive probability of a distinguished line. For explicit dependence, the cases with several blocks use stationary turn recurrence, with real unit arms and no parallel stretches, and the cases of two or more ends use those same direct marks. The unmarked finite-set test there also holds here: a finite unmarked set behind two sites, with all L incidences and its contacts, would give a graph with at most two bivalents after pruning, contradicting [the window bound](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere). The marked reduction itself only needs §3.

Use [the direct-mark case of the one-end argument](one_end_marks.md). The gcd of changes on double rays is one or two. Here a change is the absolute difference of two sections with the same exterior tails. Also L is exhausted by increasing invariant sets inducing only finite components. In this application the change proof needs only the directly marked bivalents and the two- and six-step exclusions, and the exhaustion uses the positive-gcd case with a direct mark. There are no unknown decorations or further artificial mergers.

In fact **every pair a,b of different marks** in such L has an ordinary difference gcd dividing two. We detail how a change is transferred to the prescribed pair. Take a finite realization of the change with two tips u,v and simultaneous disjoint rays from these tips, off its finite patch thereafter. The patch contains both sections. It may be chosen arbitrarily remote, with two disjoint connected finite guards around it, missing a,b even in its guarded region. To justify this, surround a realization by taking its neighbors in the unique infinite exterior component and joining them by finitely many paths there. Include all finite sides behind this guard in a finite hull and repeat to obtain the second guard. For each change the sites admitting such a witness within some fixed radius form a nonempty invariant set at one of countably many radii. Such a set cannot be finite nonempty by nearest-site mass transport in the infinite graph. These are the guarded witnesses of [the one-escape proof](one_end_marks.md#concatenation-with-only-one-escape). Choose one whose whole hull with both guards misses a,b.

Delete the inside of the patch except for u,v, discarding its edges. After any one additional vertex deletion a surviving member of \(\{u,v\}\) still has a ray by the two tails. A surviving member of \(\{a,b\}\) also has a ray: originally after the one deletion this holds by 2-connectivity and local finiteness. If necessary reroute through an intact guard between the first and last visits there to avoid the patch entirely. Starting outside the guarded hull ensures these visits occur on an entry into and subsequent escape from it. One-endedness gives a connection between surviving tips of the two sets. Therefore two disjoint paths connect \(\{a,b\}\) and \(\{u,v\}\) in this graph, in either pairing. Finite Menger suffices by retaining a first connection and a connection avoiding each single vertex of that one. Now either section completes the same two paths into a simple a,b path. The change is realized without any use of z. Repeat for finitely many changes with gcd one or two. These are separate tests of the same pair.

Consequently by §2 **all** simple cycles in \(L+z\) avoid the window. For a finite component U of one of the invariant exhausting sets, keep the graph on U with all its marks joined to z. Its order is bounded by [the linear third-window estimate](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere) times the number of low sites, which is at most one plus the number of U vertices seeing the exterior. Divide by \(|U|\) and average at a selected root, taking zero off the set. The reciprocal-size term tends to zero since L is infinite and connected. The expected fraction of boundary sites is the probability the root is selected with an unselected neighbor, by spreading the boundary count evenly in each finite component using mass transport. This tends to zero by exhaustion and local finiteness. The probability of selection tends to one, a contradiction.

## 5. No marks

Thus L almost surely has no mark. Before passage to the limit F has \(o(n)\) marks, and hence only \(o(n)\) sites of degree below three. Its degrees are uniformly integrable. We give the short final argument to avoid carrying a connectivity assumption on F.

Let \(C_0\ge1\) be the constant of [the all-length bound](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere). Fix \(0<\beta<1/(4C_0)\), and choose an integer S large enough that
\[
                   \frac{\beta s}{2(1+\log(s+2))}\ge4
                                            \qquad(s\ge S).
\]
Put \(0<\alpha<\min(\beta,1/(8S))\) and \(f(s)=\alpha+\beta/(1+\log s)\). Truncate F to a fixed maximum degree \(\Delta\) by deleting edges that meet a higher-degree site, creating at most \(\alpha n/2\) new low sites by uniform integrability. Denote the resulting graph by X. Take an induced H of least order m such that at most \(m f(m)\) sites E are low in X or have a missing X incidence. This is possible using X itself initially. We have \(m\to\infty\); otherwise H misses the entire window and \(m\le C_0|E|\le2C_0\beta m\).

The elementary [least-piece calculation](minimum_star_piece.md#2-expansion-at-u) gives expansion at least \(1/t\), \(t=m^{1/1000}\). Indeed a set of \(u\le m/2\) sites with fewer than \(u/2\) exterior sites pays at least \(u(f(3m/4)-f(m))/2\) such sites by the two proper comparisons. By [the protected edge construction](three_port_buffer.md#1-hypotheses-and-conclusion) there is an induced \(J\subseteq H\) of expansion at least \(1/(2t)\) missing at most \(t^{83}\) sites and having no edge between robust sites. A site in J is robust if it stays in the giant after deletion of at most two other sites. Indeed, if every such choice of J had a robust edge, the construction would give a physical dyadic. No order premise is used.

As in [the small-side decomposition](pocket_torso.md#2-separate-all-small-sides-at-once), maximal connected nonempty sides W of at most half the order with at most two exterior sites in J are disjoint, nonadjacent and have order at most \(4t\). Their complement consists of the robust sites. Their count of robust sites r is \(\Omega(m/t)\), since otherwise a union of sides of order between \(m/4\) and \(|J|/2\) has all exterior sites among too few robust sites. The simple graph on the robust sites joining the two exterior sites of each such side with two exits has minimum degree at least three. Deleting at most two neighbors cannot separate one robust site from another surviving robust site.

Set aside all sides which have a vertex losing a neighbor from H in J, of total size at most \(4\Delta t^{84}=o(r)\). For every other W of s sites we have
\[
                         |E\cap W|\ge s f(m)+1/2.              \tag{2}
\]
Indeed if \(s\ge S\), the set V formed by W and its at most two exterior sites is proper in H and has at most \(|E\cap W|+2\) exposed sites. Least order gives the claim using
\[
          s(f(s+2)-f(m))\ \ge\ \frac{\beta s}{2(1+\log(s+2))}
\]
eventually, since \(s\le4m^{1/1000}\). If \(s<S\), one E site suffices for (2). Without one, W and its exits would give a nonempty bounded-order graph with at most two bivalents after pruning leaf contacts, as in [the proof of the linear bound](third_window.md#3-a-linear-bound-when-the-window-is-absent-everywhere). All its cycles miss the window eventually, impossible by the rank theorem.

If j counts the sides satisfying (2), summation gives
\[
                    j/2\le f(m)(r+o(r)).
\]
This contradicts \(j\ge3r/2-o(r)\) from the minimum degree in the simple graph above. The contradiction proves (1).

In particular there is an absolute constant \(c<2/3\) which suffices in place of \(2/3\) in the window of (1): use that the finitely many qualifying ratios \(\ell/D\) below K are strictly less than \(2/3\). For graphs of minimum degree at least two with at most two bivalents, take arbitrarily long chains of identical copies joined by bridges if needed, so a graph with no such bounded cycle would contradict (1). In the connected class with three bivalents, every exception to the cutoff has order at most \(3C\). By [the finite theorem](third_window.md#1-finite-theorem) one may include this case apart from the triangle by enlarging K to at least \(3C\) before taking the maximum of the ratios.

The proof at §2 expressly requires the absence of actual bounded window cycles **through the deleted Y sites**. It cannot be applied directly when those cycles are only required to meet Y. There is no inference here that a vertex hitting set of the same order is necessary.

## 6. Generalization to edge labels and other cycle tests

The same argument gives a more general compactness principle. Give each edge a label, either from a finite set or from a sequence of finite alphabets (one letter per coordinate). Specify a cycle property by its length and the **multiset** of its edge labels. For each length only finitely many coordinates may be inspected, fixed in advance. Require that doubling the multiset of a qualifying cycle gives the property at twice its length.

Assume every finite simple labeled dyadic-free graph with no qualifying cycle has order at most \(C_0 d\) for one uniform \(C_0\). Then (1) holds with some absolute \(K,C\) for these labeled graphs with this fixed test in place of the window. The constants do not depend on the individual labels in the host.

First, **no** nonempty labeled dyadic-free graph of minimum degree two with at most two bivalents can miss the property. With one bivalent use two copies identified there. With two bivalents in a connected graph join arbitrarily many copies in a line by one edge at each successive interface, using a different terminal on each side within a copy. Label the bridges arbitrarily. All cycles are still inside individual copies, and the number of low sites stays two. Take connected components first if necessary.

In §2 carry the labels, also recording at each marked vertex the label of one chosen edge to Y. Diagonal local convergence with finitely many coordinates at each radius gives the same marked law with labels, without any extra degree bound. At exceptional sites one can discard multiple choices since a surviving marked site has only one Y incidence in the typical fixed ball. On adding z in the limit, give each new edge the recorded label.

Suppose a qualifying p-cycle via z has a nonconstant menu of difference gcd dividing two on its internal marked pair. Prescribe the closed cycle's label data on all coordinates needed at p **and at \(2p\)**, fixing a common finite pattern of positive probability as in §2. If the two labels in Y coincide the p-cycle is physically qualifying. If two copies give the same projected pair, the resulting \(2p\)-cycle has the doubled multiset on the required coordinates, regardless of traversal orientation. Thus the projection is still simple. Its density uses only genuine unit lengths, not the labels.

In §3 the end block B has at least **three** bivalents by the first paragraph of this section. It therefore has at least two marked bivalents. With z joined just to these marks, the graph has at most two bivalents, including z if its degree is two, so a qualifying cycle through z exists. The spare marked-pair theorem needs no pentagon exclusion. The argument of §4 carries the same labeled rule through all finite restrictions of \(L+z\). In §5 the only forbidden small sides needed are those supplying at most two bivalents, and the bounded H comparison uses just the stated all-length hypothesis. Edge deletions restrict labels without changing a cycle verdict. This proves the general assertion.

In particular for **any** set of odd parts containing 1, the linear low-site bound for avoiding every forbidden odd part implies the bounded-length edge quota for these forbidden odd parts on dyadic-free graphs. This is stronger than the unmarked statement in [odd-part compactness](odd_part_compactness.md), since no large exponent is needed in the conclusion here. The marked version there has a separate proof and hypotheses.
