# Repeated physical cycle choices at each high center

31 December 2026 UTC. A consequence of [the boundary construction](all_boundary_names.md) for degrees themselves. Different groups at one center are allowed to use that center. Sums of their lengths therefore concern families of cycles.

## 1. Result

Use a finite simple dyadic-free graph G of order n with z vertices below degree three. Take a set H of h sites. Keep the least one-defect order N, allowing infinity. For any sufficiently large
\[
                    2\le V\le\min(N,n/(1+z+h))
\]
set \(R=\lfloor V^{1/500000}\rfloor,\ B=\lceil C_0R^{1000}\rceil\), with the absolute fragmentation constant of [boundary §2](all_boundary_names.md#2-selecting-actual-assignments-before-fragmentation).

At every \(y\in H\) there are \(q_y\) regions meeting H only at y. All regions have order at most \(B+1\) and have pairwise disjoint open portions across **all centers**. In fact their open portions lie in different components of \(G-Y_1\) for one set \(Y_1\supseteq H\) of size \(O(n/R)\). At one y either \(q_y=0\), or \(q_y\ge8(B+1)^2\) and all its regions give one common profile of one of the two following types.

* Two simple cycles through y of consecutive lengths and using the same two edges at y.
* Three internally disjoint paths from y to another vertex, one of length one or two. The profile gives the three simple cycle lengths obtained by taking pairs.

Thus one may prescribe in each of those regions any one of the same two or three prices \(A_y\subseteq[3,B+1]\) as the length of a simple cycle through y. Repeated entries of a triple are permitted. The gcd of \(A_y\) divides four in both cases. For some absolute \(C,\delta>0\),
\[
                 \boxed{\displaystyle
                \sum_{y\in H}(\deg_G(y)-C B^4 q_y)_+
                                               \ll n/V^\delta .}    \tag{1}
\]
The constants are unevaluated. In a growing sequence permitting arbitrarily large V, for any fixed positive fraction of n in the summed degrees at H one can take a sufficiently large **fixed V** in (1). This gives a positive multiple of n regions at bounded order.

For every \(q_y>0\) all multiples of \(\gcd A_y\) in
\[
                         [(B+1)^2,\ q_y\min A_y]                   \tag{2}
\]
are attainable as the **total** lengths of families of simple cycles meeting just at y. This includes all dyadics in that range. Such a family forms a connected even subgraph. The total does not describe a single simple cycle.

## 2. Assignments and two choices at a hanging set

Use ordinary vertex fragmentation at R as in [the boundary proof](all_boundary_names.md#2-selecting-actual-assignments-before-fragmentation). The deleted set \(Y_1\) includes H and the low sites, and leaves components T of order at most B. Keep all edges from H to the ordinary sites as assignments with these exceptions.

* Edges internal to H cost \(O(h)\) in the degree sum by the absolute linear edge bound. All sites off H seeing multiple members of H together account for \(O(h)\) incidences by the two-edge projection followed by the same edge bound at those sites and H.
* The remaining edges to \(Y_1-H\) cost at most \(|Y_1|\) since only one remains per inside site.

The ordinary sites of assignments are distinct. Their labels in H may have arbitrary multiplicity.

Use the heavy tree and light batches of [the actual cover §§4–5](real_star_cover.md#4-small-sets-with-one-other-contact). Heaviness uses three strict descendant **sites**, which have three distinct edges into \(Y_1\), even if at the same label. An opening with the same actual label at both ends would close to a forbidden simple cycle, so the projection bounds do not need different names in one batch. The losses through the light-batch step cost \(O(|Y_1|\log^2(2B))\) assignments in all. This leaves at most three assignments associated to each kept base v: one at v and at most two in its hanging sets.

To balance the losses, draw one edge per such assignment from its label in H to its base. Allow parallel edges. If \(m_y\) assignments remain at y, choose at most one at each base and at least \(\lfloor m_y/3\rfloor\) at each y. Indeed the sum of these demands over any subset of H is at most the number of its edges divided by three, hence at most its number of neighbors. Apply Hall to that many copies of the labels.

For a selection at v itself use the indicated direct edge. For a selection below v apply the last argument of [the one-joint test](real_star_cover.md#4-small-sets-with-one-other-contact) to that hanging component, even if v itself had a different assignment. No edges outside that side at v are needed. The distinct-pole projection bounds failures by \(O(|Y_1|\log(2B))\). At a success retain just the prescribed final edge. We have either a two-edge arm or two arm prices differing by one. All options still use the prescribed edge, and different positions at the same actual label give different such edges by initial distinctness at ordinary sites.

## 3. Paying the infrequent names

Use [the bins of whole blocks](real_star_cover.md#6-the-connected-bins-and-their-length-bill), allocating each kept base to one bin containing it. The number of bins and total occurrences of sites shared between different bins are \(O(n/B^\sigma)\) for \(\sigma=1/3000\), as in [the boundary application](all_boundary_names.md#3-the-actual-bins).

Within a bin restrict temporarily to the names occurring once or twice there, taking one representative per such name. These assignments have total count \(O(n/V^{\delta_1})\), before the factor two, for an absolute \(\delta_1>0\). Indeed the distinct-name condition **in each bin** suffices in [the length projection and collinear charge](all_boundary_names.md#4-projecting-one-longest-passage-per-bin). Omit at cost two per bin the lists of size below three. Select a longest label-to-label route per other bin. In a color with at most one bin per T only h bridge edges can occur on H, and the nonbridge routes lie in blocks of G. Their open parts are disjoint across all colors after splitting at the shared sites. This pays their summed maxima by the all-scale path estimate. Apply [collinear points](collinear_points.md#1-data-and-statement) with order bound \(2B\), once per color, paying \(O(B^{101}h)\) for the point terms. The omitted assignments with higher multiplicity present no demand in these restricted tests.

Remove the infrequent names at their indicated bins. Every remaining assignment now sees one label y used at least three times at its bin. Write \(a_y\) for their count at y. The losses over all labels and the first Hall test, allowing its \(O(h)\) rounding charge, give
\[
                    \sum_{y\in H}(\deg_G(y)-3a_y)_+
                                              \ll n/V^{\delta_2}    \tag{3}
\]
with some absolute \(\delta_2>0\).

## 4. Actual choices and their repetition

At any bin using y take three of its indicated bases. If an arm has a unit change, take its two choices against a fixed other arm and a fixed simple passage in the bin between their bases. Both cycles are simple by privacy. They use the same two edges at y by the prescribed final-edge test of §2.

Otherwise each arm has price one or two. Use a simple path of the bin through the three bases and keep the portion between the first and last. Three paths now go from y to the middle base: the middle arm itself, and each outer arm with the corresponding side of the bin path. They are internally disjoint. In particular one has length one or two. The gcd of their three pair sums divides twice the middle arm length by addition and subtraction. In either case all the open sites are in this T and the individual cycles have lengths at most \(B+1\).

Use a second bipartite multigraph from H to the components T, with one edge per remaining assignment. A component receives at most B edges. Thus Hall, exactly as in §2, gives at least \(\lfloor a_y/B\rfloor\) components per y, with **no component allocated twice**. At a chosen component use a bin supplying the required three bases. There are at most \(2(B+1)^3\) price profiles of the two indicated types. Keep one most frequent profile per y. If fewer than \(8(B+1)^2\) components remain at y, drop its entire list; this costs \(a_y=O(B^6)\). Otherwise the retained count \(q_y\) satisfies
\[
                           a_y\le C' B^4 q_y+B .
\]
As \(hB^6\) has a fixed power saving, (3) proves (1).

Finally set \(d=\gcd A_y,\ p=\min A_y\). Modulo \(p/d\) the prices of \(A_y/d\) generate all residues by nonnegative sums, with at most \(p/d-1\) summands by taking a shortest walk. Thus any target in (2) divisible by d has a representative of the required residue modulo p at cost at most \((B+1)^2\). Use copies of p to finish. All summands are at least p, so the count is at most \(q_y\). Take the specified cycle in that many **different** regions. This proves (2). A dyadic total cannot consist of a single cycle by hypothesis.

The [finite checks](check_hub_cycle_families.py) and [receipt](check_hub_cycle_families.txt) concern both Hall payments, the open theta geometry and the price arithmetic. They do not prove the separate cover or path estimates.
