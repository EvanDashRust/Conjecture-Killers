# Disjoint induced cores using one common set of exterior labels

**Written implication, 27 December UTC.** This strengthens the [uniform core gap](uniform_core_gap.md) in the case of high-degree concentration. Its inputs include the marked component and exhaustion arguments listed below. It makes the *same choice* of exterior labels for the entire family. Every contact of an output support with those labels is accounted for, with no choice to drop a difficult incidence. The glued vertex in a test may still stand for several different physical vertices.

## Finite statement

Let X be a nonempty finite simple graph of order n with no simple cycle of length \(2^j\) for \(j\ge2\). Use
\[
 b(J)=\sum_{v\in V(J)}(3-d_J(v))_+,\qquad f(s)=s/(100\log_2(2s)).
\]
Call J a core if nonempty, \(b(J)\le f(|J|)\), and every nonempty proper induced subgraph fails the same test. Take absolute \(K\ge2811,\epsilon>0\) from the [localized uniform gap](uniform_core_review.md#a-localized-form-of-the-comparison), increasing K until \(f(s)\le\epsilon s\) for all \(s>K\).

A small witness is a nonempty finite simple dyadic-free graph of minimum degree at least two, at most one bivalent and order at most **2811** which embeds as a subgraph in X after deletion of at most one of its vertices. The embedded part is its support. Let t be the maximum number with disjoint supports. In particular \(t>0\) gives an unrestricted counterexample through **5621** by the two-copy wedge if needed. The theorem does not assert existence of any such graph.

Fix arbitrary positive integers \(a,D,l\). Given any set S of vertices, form
\[
 Y_d=S\cup\{v:d_X(v)<3\}\cup\{v:d_X(v)>d\},\quad d\ge D,\qquad F_d=X-Y_d.
\]
Use distances in \(F_d\), infinite across components. Write \(r_d\) for the largest number of supports U in \(F_d\) at pairwise distance greater than l satisfying the following.

1. U is nonempty. Every vertex of U sees **at most one** member of \(Y_d\).
2. Either \(X[U]\) itself is a core, or adjoin a single fresh site z to \(X[U]\), joining it to **every** vertex in U with a neighbor in \(Y_d\), to obtain a core. In either case the resulting core has order at most K.
3. The enlarged graph on U and z, joining z at all those contacts, is dyadic-free even in the first case. Thus no two different contacts in U can be joined inside U by a path of length \(2^j-2\). The vertex z is not counted in separation or disjointness.

For a constant \(C=C(a,D,l)\), independent of X, S and all degrees,
\[
 n\le C\left(b(X)+|S|+t+
             \max_{d\ge D}\big(r_d-a|Y_d|\big)_+\right).             \tag{1}
\]
Only finitely many different choices of \(Y_d\) occur. One can also require **all** of the second kind of cores to need their extra site, since otherwise \(X[U]\) qualifies and contains a physical core. The distance claim concerns the supports, which need not stay connected when z is removed. No two vertices of a support are identified.

At the actual one-defect minimum \(N>2811\), or unrestricted minimum \(m>5621\), t vanishes. With S a small hitting set for physical cores of order at most K, any retained support needs z. If \(b(X)+|S|\le n/(2C)\), some **single** d has
\[
                         r_d\ge a|Y_d|+n/(2C).
\]
This holds at one graph under its stated size test. If instead there is no small hitting set, a maximal packing already gives a linear number of genuine vertex-disjoint physical cores. The constant C is unevaluated. In particular (1) does not make the size test automatic for an arbitrary finite N with one defect.

## Excluding a vanishing-density sequence

If (1) fails, choose a sequence for which the expression in parentheses is \(o(n)\). For a nonempty X this expression cannot vanish. Otherwise \(b(X)=0\), \(S=\varnothing\) and \(t=0\). At \(d\ge\Delta(X)\) the localized uniform gap gives a physical core off the empty exterior set. Thus \(n\to\infty\).

Take a maximal disjoint packing of the small witnesses and write Z for the union of their supports, of size at most \(2811t=o(n)\). On a subsequence with convergent degree frequencies use the [slow high-degree cutoff](apex_limit.md#choosing-the-thresholds) to choose \(d_i\to\infty\), at least D. Write \(Y=Y_{d_i}, F=X-Y\). We have \(|Y|=o(n)\) by hereditary sparsity and the budgets, and the original degrees at a uniform vertex of F are uniformly integrable. In particular every fixed-radius neighborhood in F of an \(o(n)\)-set has order \(o(n)\).

Now \(r_{d_i}=o(n)\). Take a maximal family at this cutoff and call the union of its supports P. Its order is \(o(n)\). Every further eligible support intersects the closed l-neighborhood of P in F. Put
\[
                 W=(Z\cap F)\cup N_F^{\le l}[P].
\]
Here and below graphs in set operations denote their vertex sets. We have \(|W|=o(n)\). Crucially **keep Y fixed** after selecting the packing.

For any nonempty U outside \(N_X[Y\cup W]\), retain U together with its neighbors having at least two incidences into U. Call the resulting induced graph J. All vertices of U have full original degree at least three before these omissions. Each omitted neighbor loses one edge, each retained neighbor costs at most one, so \(b(J)\le|\partial_X U|\), counting distinct outside vertices. If this is at most \(\epsilon |U|\), the localized uniform theorem gives either a small witness avoiding Z, impossible, or a physical core in J of order at most K. In the latter case there may be contacts to Y at the retained neighbors of U. We account for this issue below by using the estimate **one layer farther out**.

Precisely, impose \(U\cap N_X^{\le2}[Y\cup W]=\varnothing\). Then J has no Y contact and its physical core satisfies all three tests, impossible off W. For \(U_j=\{v:d_X(v,Y\cup W)>j\}\) we consequently have
\[
          |U_j|\le n(1+\epsilon)^{-(j-1)},\quad j\ge2 .
\]
Indeed the positive boundary at step j lies in \(U_{j-1}-U_j\). A surviving root within j of \(Y\cup W\) is either within distance j of W in F or within distance \(j-1\) of a **mark**, a surviving site with a neighbor in Y. This follows by stopping at the first visit to \(Y\cup W\). The first exception has vanishing probability for fixed j.

## The marked law and what its finite tests actually need

Take a locally converging uniform-root subsequence of F as in [the common marked limit](radius_N.md#the-common-marked-limit). The resulting rooted component L is unimodular, locally finite and of finite expected degree. The tail just proved implies that there is a mark somewhere in L almost surely. Every physical vertex has degree at least three counting one Boolean mark. Joining every mark to a single new vertex z gives a dyadic-free graph \(L^+\). Indeed at each fixed power price \(p\ge2\), a packing of Y-to-Y paths with distinct endpoints, interiors in F and disjoint interiors has size \(O(|Y|)\). Equal pairs would give a cycle of length \(2p\), and a dyadic in the simple projection lifts by a factor p. Use hereditary linear sparsity. A maximal packing and its fixed neighborhoods vanish locally. Price two detects multiple Y incidences, and every longer forbidden mark path either closes physically or would meet the packed interiors. These assertions hold throughout the root component by testing each finite radius.

Almost surely both of the following properties hold.

* No small witness embeds after its permitted deletion in L. A bounded physical pattern witnessing this in a ball would have to meet Z in the approximants, impossible locally. This permits the center of the comparison to be an **existing** site with added edges or a new site, by deleting just that site for the embedding.
* Every nonempty finite induced subgraph J of L or \(L^+\) satisfies **both** \(b(J)>f(|J|)\) and \(b(J)>\epsilon |J|\). For the first inequality up to order K, minimize a qualifying subset. Its physical support gives exactly an eligible support missing W in finite approximants. All mark edges at retained sites are induced when z is present. In the physical case the enlarged graph also avoids dyadics by \(L^+\). The order-one set consisting of z cannot qualify. For the second inequality apply the localized uniform gap to J, designating z if present. A bounded ordinary subset is excluded as before. A small witness can be chosen with its physical support avoiding z, and then embeds after just its own deletion in L, also impossible. For orders above K the second inequality implies the first by construction.

These transfers use all finite radii, including radii enclosing disconnected supports in the same connected L. Every bounded pattern in the limit can be tested without W or multiple Y incidences in that ball. There is no assumption that the whole of \(F+z\) is dyadic-free at a finite index.

### Only small fusions are needed

Here is the reason the cutoff can stay at **2811** even with all induced edges and a common label pool. We verify the comparisons *used* in the marked proof. We make no assertion for every possible graph obtained by putting an arbitrary selection of mark edges at an existing center of unbounded support.

A finite physical graph on a fixed set of sites, optionally with one fresh z joined at some marks, is contained in the corresponding induced graph in \(L^+\). If dyadic-free and of minimum degree at least two with at most one bivalent, this is impossible. Up to order 2811 use the first property. Above it the induced graph qualifies by the second property. More generally any such physical graph with z optional and **total deficit at most two** has order at most **2451**, by \(f(2452)>2\) and monotonicity from there. Extra induced edges can only lower the deficit. This last assertion tolerates a leaf.

1. A finite entire component is excluded by taking it alone for zero or one mark or adjoining z otherwise. For a nontrivial finite group with only one possible exterior contact u, there must be one or two marks away from u. With zero use the group itself, with at least three adjoin z just at the interior marks. Prune u if it has degree one. The remaining sites have the one-defect degrees, a contradiction. This is [the finite-side test](apex_limit.md#finite-sides-and-the-number-of-ends).
2. For the [fusion at a joint](apex_limit.md#power-costs-at-the-actual-physical-joints), let S be that group. With one interior mark use S alone. With two use S and z joined just at those two. Remove u if a leaf. The remaining graph has deficit at most two. In the first case there is at most one unit at the marked site plus at most one at u or its former neighbor. In the second case z pays one, with at most one further unit at u or its former neighbor. Consequently \(|S|\le2452\) even before pruning. The comparison actually adding the mark edges at u is now below 2811. If u is itself marked or already sees a mark, the arm has cost one or two directly. Otherwise the new edges are simple, u has degree at least two, all other sites are full, and a forced dyadic using two new edges would already occur through z. One new edge opens to the required power arm.
3. At a [parallel part](exact_line.md#parallel-parts-and-the-unused-branch) of an exact expansion, keep both poles, **all** branches, the private groups at the interior sites and z. There are at least two distinct marks per branch by the exact-expansion argument there. Hence z has degree at least four, the two poles have degree at least two each and the interior sites have full degrees. The whole finite graph has deficit at most two, so its order is at most 2451. If either pole had degree at least three this graph would already violate the one-defect test. Thus each pole has degree two, giving two branches and one incidence per pole per branch. For the unused branch delete the other pole and fuse the first with z when no common neighbor gives the short arm. This second comparison uses no more sites than the **whole** parallel part just bounded. It is simple, its merger has degree at least three and the only possible remaining deficit is at the former neighbor of the deleted pole. It is covered by the first property. The resulting dyadic must open through the merger since a cycle without switching at the merger was in \(L^+\).

These are the one-contact and parallel comparisons in the [incidence-tree reduction](vertex_rank.md#the-reduction-to-an-infinite-core), [infinite-block recurrence](infinite_recurrence.md), [infinite turns](infinite_turn.md) and [marked block argument](unique_block.md#proof). In particular the [two-ended reduction](two_ended_marks.md#reduction-to-bounded-exact-links) explicitly uses only the two parallel comparisons in addition to the finite-side and power-arm tests. The reductions in [many ends](many_ends.md) and [the one-ended proof](one_end_marks.md#other-possible-costs) use the same exact expansions. This use of the marked proofs is conditional on their written geometric, stationarity and exhaustion arguments. It does not apply the unmarked finite-host assertions.

## Exhaustion

The cited marked arguments leave a unique one-ended infinite block with finite attached groups. Use the [invariant exhaustion](one_end_marks.md#exhaustion-by-invariant-sets-with-finite-components) for **every** change gcd. It gives increasing invariant subsets of L with finite induced components exhausting L. For such a component A write e for the number of edges in L leaving A. Take the induced graph on A and z, even if z would be isolated. Every site in A has degree at least three counting its mark and missing incidences, so
\[
                        e+3>\epsilon (|A|+1).
\]
Divide by \(|A|\), multiply by the indicator that the root is selected, and average. By mass transport the expected first term on the left equals the expected number of edges from a selected root to the unselected set. This tends to zero by integrability and exhaustion. The term with 3 tends to zero as the root component grows without bound, since L is connected and infinite. The right side has limit \(\epsilon>0\), a contradiction. This proves (1). No comparison has been made between a radius-dependent constant and an exponential tail.

## What can be restored physically

Use a family for one d witnessing \(r_d\), and prescribe an integer \(j\ge3\). Retain all its support vertices and all **real** contact edges into \(Y_d\), keeping only used labels. Iteratively discard a label of positive degree below j together with every support incident to it and their edges, dropping isolated labels for free. This loses at most \((j-1)|Y_d|\) supports. With \(a\ge j-1\) the linear excess in (1) survives. Every retained label now has at least j **physical** incidences. Since supports are disjoint and have no edges to one another, in the graph on the surviving sites
\[
                b\le\sum_U b(J_U),
\]
where \(J_U\) is its tested core. Every former star neighbor gets its actual edge. Extra edges on labels are harmless. In particular the restored graph is dyadic-free by physical inclusion. Its size, its deficit and its set of repeated labels can be different from the corresponding data of any one folded test.

If S hits all physical cores through K, no support missing S can have a single common exterior replacement **outside** S. Such a replacement gives an induced qualifying region there, so also a minimal one. A common label in S remains possible. Nor does the restoration ensure that any particular support by itself supplies all the incidences of each label, or that paths through z corresponding to different real labels lift as cycles. These are exact remaining obstructions. The size of an entire least counterexample is still uncontrolled.

See the [comparison review](common_review.md). The [physical packing theorem](physical_core_packing.md) goes further for the order minima by other arguments. The common-label version here retains the explicit small fallback of 2811 for general graphs.

This argument developed from an independent disjoint-support proof allowing selected edges and one auxiliary vertex. The comparison audit here keeps the common cutoff, prescribed contacts and separation without enlarging the small alternative.
