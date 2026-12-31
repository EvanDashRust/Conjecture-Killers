# Paying every occurrence of a path-to-boundary vertex at arbitrary scale

31 December 2026 UTC. This is a uniform version of [the aggregate label cut](component_path_mass.md#2-the-aggregate-path-to-label-cut). The new inputs are [projection to a point at unrestricted degree](point_label_projection.md) and the [stronger exponent for direct arms](point_density.md). The result concerns the actual endpoint names. No artificial multiple visit to an exterior point is used. We do not assume that the order of the graph is polynomial in the chosen scale.

## 1. Statement

Take a finite simple dyadic-free graph G of order n. Let z count all sites below degree three. Take a set H of h actual vertices. Outside H take t mutually disjoint paths, including possible singletons. Group these paths into owners i, requiring that a component of \(G-H\) meets paths of at most one owner. Write \(A_i\) for the union of that owner's paths, \(W_i\) the union of components of \(G-H\) meeting them. In the actual graph on \(W_i\) with its edges to H take a minimum vertex cut \(S_i\) meeting every path from \(A_i\) to H. Cuts may meet either end set.

Let N be the least one-defect order, allowing infinity. For some absolute \(\delta>0\),
\[
                 \boxed{\displaystyle\sum_i |S_i|\ll n V^{-\delta}},
              \qquad 2\le V\le\min\{N,n/(1+z+h+t)\}.             \tag{1}
\]
Thus even a label occurring in many cuts can be paid in every one of them, with no sharing of budget across owners. In particular one can form **actual induced graphs** containing each \(A_i\), retaining all G stars away from these cuts. Namely use \(S_i\) and all components of \(G[W_i-S_i]\) meeting \(A_i-S_i\). There is no other outside contact by the separator. Their summed orders are at most \(n+\sum_i |S_i|\), and the number of initial low sites and cut sites counted with multiplicity is at most \(z+\sum_i |S_i|\). They may intersect at exterior vertices. The conclusion does not assert that every two components can be separated by deleting just their common boundary without regard to these charges.

An optional variant starts with disjoint paths meeting H. Use the connected fragments off H as the input list, grouped by original path, when no component meets two original paths. The fragment count increases by at most h. Add back to each output graph its own original path sites in H as marks. These additional occurrences cost at most h. One may also begin after edge deletions, adding twice their number to z.

We will call \(O(n/V^\eta)\) with a fixed positive \(\eta\) a saving. The exponent may be decreased a fixed number of times. Constants are unevaluated. For bounded V the result follows by cutting the path sites themselves.

## 2. Private short reaches

For the whole list, take families of arms to specified labels of H. They have distinct sites on the list, and end labels distinct for each owner. Each arm support misses all other path sites and all labels apart from its indicated end. The supports are disjoint except for coincident label ends. If an arm has a power price or two prices differing by one between its fixed ends, it can be counted at a saving.

First, for prices one or two cut each path into consecutive intervals of at most \(B'=\lfloor V^{1/100}\rfloor\) sites with the minimum number of intervals. Use [the direct estimate](point_density.md#1-statement) including the actual point count h. The cost is
\[
       O\big((n/B'+t)(B')^{.70}+h(B')^{51}\big)
                               =O(n V^{-.003}).                  \tag{2}
\]
For two prices differing by one, discard the arms of maximum above \(B'\), costing \(O(n/B')\) by privacy. Apply [repeated passive changes](repeated_passive_changes.md#1-uniform-saving) with these same bins, using one separate passive point per actual label. Its bipartite graph is simple by the per-owner condition. This costs \(O((n/B'+t+h)(B')^{1-10^{-9}})\), also a saving. A general power price can be treated by [point projection](point_label_projection.md#1-data) after discarding above \(\lfloor(B')^{10^{-14}}\rfloor\) in the same way, though the two small powers suffice below.

## 3. Private tripods

Allow a tripod with two different feet in path fragments of **one owner** and the third at its assigned end label y in H. The leg to y has one or two edges. Different ordinary tips are distinct, third labels are distinct per owner, and the entire tripods are disjoint except for their y sites, missing every other site of H and of the list. These too have a saving.

Use \(B=\lfloor V^{1/1000}\rfloor\). Discard tripods of total size in edges greater than \(B^{10^{-14}}\), at a saving. For tips on one path at distance below B, keep disjoint closed spans greedily, losing a factor \(O(B)\). Substitute their two-tip passages and get actual arms of price one or two to H. This costs \(O(B n V^{-.003})\) before thinning by (2). The substitution occurs only within a given actual path.

Partition the paths into bins of B sites with one possible shorter bin per path. At a pair of ordinary bins with more than \(h_0=\lfloor B^{.95}\rfloor\) tripods use [the busy-pair construction](sparse_tripod_labels.md#3-distant-tips-on-a-pair-of-busy-bins) with the improved bound. More explicitly take a maximal family of r such pairs disjoint in bins. At most \(2Br\) records have to be paid. By [permutation rungs](permutation_rungs.md), in the two bins and their tripods of each selected pair there is one simple path traversing \(\Omega(B^{.7125})\) rungs. It has at most \(B''=\lceil8B^{1.01}\rceil\) sites. Every traversed center has its remaining leg to y, still private, and these end labels are distinct on the new path because the two bins have one owner. Apply the direct estimate at \(B''\), one bin for each new path:
\[
                 r B^{.7125}\ll r(B'')^{.70}+h(B'')^{51}.
\]
The first term is absorbed since \(1.01\cdot.70=.707<.7125\). Hence \(2Br\ll hB^{53}\), a saving.

All other tripods have ordinary tips in different bins of the same owner and bin-pair multiplicity at most \(h_0\). Apply [the order-independent projection](point_label_projection.md#1-data). It costs
\[
                           O((n/B+t+h)B^{1-10^{-16}}),
\]
still a saving. This calculation uses neither an order logarithm nor a limit on the number of points in an owner list other than distinctness.

## 4. Repeated cuts and true restoration

Take a maximum family of disjoint paths from \(A_i\) to H separately in each \(W_i\) with H restored, counting ends in disjointness. Trim at the last source visit and first H hit. This gives a family private off H, with labels distinct at each owner. By Menger its total count is the left side of (1).

Apply [the two-start cut and two successive comparisons](component_path_mass.md#3-simultaneous-two-start-test). We give the details of the transfer to this scale.

* Unit and two-edge accesses cost (2). At the last internal neighbor of an assigned label take a maximal collection of jointly linkable pairs of starts in their closed neighborhoods in \(G-H\), with targets all the path sites. As there, a constant fraction gives disjoint two-fans to the targets, keeping the center and its prescribed unit arm. The two target sites belong to one owner by component separation. Thus §3 gives a saving, and [the cut](component_path_mass.md#3-simultaneous-two-start-test) leaves the other neighborhoods of rank at most one after a saving of deleted sites S. Remove chosen indices and accesses hit by S, costing only this same type of saving.
* Behind the resulting single separating vertices the open sides are disjoint. Each has its own forward separator p and all its other exits in \(Y=H\cup S\). The original label y of the access is among these exits. The original suffix from p to the path avoids the whole side, and every other surviving access and every other forward separator misses it. These are the actual [one-joint sides](component_path_mass.md#4-the-one-joint-side), since disjointness of the initial accesses off H holds within each owner as well. Discard sides containing an original low site or having at least \(V/2\) sites, costing \(O(z+n/V)\).
* Fold only the Y ends of one of the other sides to a single new vertex. Every comparison has order at most \(V/2+2<N\) for large V. A failure gives an opening between **different** actual Y sites of power price at most V, possibly through p. The openings are private outside Y, including at their possible p visits. At each power project to Y using the [absolute linear density bound](hub_links.md#packing-paths-of-a-given-number-of-links), since the projection is simple by doubling and dyadic-free by the common multiplier. Thus the number of failures is \(O(|Y|\log(2V))\), a saving. No order comparison on the projected graph is needed.
* At success there are at most two Y incidences, else the folded vertex is full with at most p deficient after a possible leaf pruning. Keep just the prescribed final edge to y. By the [one-spare argument](component_path_mass.md#4-the-one-joint-side) there is either a unit variation or a two-step passage from p to y. In the former case restore the fixed access from the path to p and use the variable arms of §2 with the very same labels y. Long fixed access costs are included in the discard of large actual prices there. In the latter case the original subpath from p to y itself has two edges.
* Repeat the rank step at p in \(G-Y\) as in [the two-step stub proof](component_path_mass.md#5-the-two-edge-stub), setting aside the direct price-two accesses first. Each old open side has only p as exit there. Hence each new fan can be trimmed to miss all those sides and have its actual two-edge third leg to y. Use the surviving sites of the original list as targets in this rank test. In applying §3 keep the original paths, since those previously removed as targets and all of S are absent from these arms. The rank count is again a saving. In the new sides use the same \(V/2\) cutoff and the same projections at powers through V, now for \(H\cup S\) with the new cut also added. The old subpath within this second side has at least three edges, so the bridge-only option is excluded. All remaining accesses give unit variations, paid as in §2.

This proves (1). With these parameters one may take \(\delta=10^{-22}\) after decreasing for the two logarithmic charges and harmless constants. The small exponent is not optimized. The use of order comparison in the last two steps is strictly local to the retained sides. A formal path through an identified vertex has never been used as an actual arm to a prespecified label without the individual final-edge test.

[The control](check_relative_path_cut.py) gives an exhaustive small test of the simultaneous two-start inequality by enumerating vertex separators and checks the exponent comparisons. [The receipt](check_relative_path_cut.txt) lists 15,270,537 rank implications, including the additional sampled graphs. These checks do not verify the asymptotic projection or the one-defect conjecture.
