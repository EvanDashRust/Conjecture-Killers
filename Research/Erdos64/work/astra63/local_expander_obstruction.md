# Local obstructions in expanding graphs, without an order ceiling

31 December 2026 UTC. This replaces a whole-graph order hypothesis in [relative physical damage](relative_expander_damage.md) by small **local** tests. It also gives an absolute asymptotic expansion exclusion using the finite two-defect computation. The inputs include the [stable path theorem](stable_expander.md), its [routing proof](prescribed_anchors.md), [power access on congruent pieces](large_gcd_service.md), [the nested spoke lemma](nested_power_spokes.md) and [clean strands](clean_strands.md). The argument below keeps track of the orders and locations of the smaller tests. No assumption is made that an arbitrary graph above the minimum can pass them.

## 1. Statements

A j-defect example has minimum degree at least two, at most j bivalents and no simple cycle of length 4, 8, 16 or a higher power of two. All graphs here are simple and finite, with no empty examples. A set S **supports** such an example if deleting at most one vertex of the example leaves a subgraph of \(G[S]\). The vertex deleted need not be a bivalent. This conclusion does not assert that the graph with the extra vertex is already present in G.

Let G have order n, no dyadic cycle and vertex expansion \(\alpha\in[n^{-1/1000},1]\) on sets of at most half the vertices. Suppose at most \(10^{-5}\alpha n\) vertices have degree below three. Let n be sufficiently large. Then G contains at least \(10^{-4}\alpha n\) pairwise disjoint sets S with the following two properties **at each set**. Write \(\beta=(1-o(1))\alpha\), with the same uniform choice as in §2.

1. S has order at most \(2/\beta+2\) and supports a one-defect example of order at most \(2/\beta+3\).
2. S supports a two-defect example of order at most \(1/\beta+2\). In fact it is obtained at a hanging component of order at most \(1/\beta\), using a joint and at most one folded vertex, with possible leaf pruning.

Thus if N is the [one-defect minimum](terminal_comparison.md), then \(N\le 2/\beta+3\). In particular an unrestricted minimum-degree-three counterexample exists of order at most \(4/\beta+6\), by taking the one-defect example itself if possible or joining two copies at their defects. The obtained graphs can be **strictly smaller than G** even at an initial order far above N. This is a conditional reduction, not a construction of any actual counterexample.

Consequences include the following.

* By the [two-defect circumference floor 41](paid_extended.md), necessarily \(\alpha\le(1+o(1))/39\). For every fixed \(\alpha_0>1/39\), all sufficiently large graphs of minimum degree three and vertex expansion at least \(\alpha_0\) therefore have a dyadic cycle. This does not use any comparison-order premise or degree cap.
* Let m be the **unrestricted** least order of a minimum-degree-three counterexample, with infinity allowed. The proportional deficit statement applies at every sufficiently large order \(n\le m\), even with a large fixed power of m in place of m as specified in §6. Thus the separating and pathwidth conclusions of [Vivian 599](https://github.com/EvanDashRust/Conjecture-Killers/blob/1a5d8b22/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-599.md) through her §4 apply to the actual unrestricted minimum, regardless of whether \(m=N\). This does not transfer her matching input in §5.

## 2. A large skeleton with short real links

Set \(R=\lceil 2n^{1/2000}\rceil\). Thus \(R\gg\log_2(2n)\), \(n\ge R^{1000}\) eventually, and \(\alpha\ge R^{-2}\). Use the stable modulus theorem. In the [selection by increasing the modulus](stable_expander.md#the-integer-and-its-behavior-under-restriction), start the working expansion at \(\alpha\), reducing it by a factor \(1-1/R\) at each accepted trial. This is also the refinement in [linear prescribed prices](linear_prescribed_anchors.md#2-the-short-part). There are at most \(1+\lceil\log_2(40R^2)\rceil\) increases, since every strict increase at least doubles the modulus. All the pruning costs are still bounded by the original estimates, using the original lower bound at the corresponding step. Use
\[
                  \beta=\alpha(1-1/R)^{2+\lceil\log_2(40R^2)\rceil}.
\]
We obtain an induced E missing at most \(R^{325}\) sites K and of expansion at least \(\beta\). The extra factor in the rate leaves room for the last trial. There are a central simple 3-connected skeleton T, a modulus \(H\le40R^2\), and potentials \(\phi\) of order dividing two on its anchors. All actual anchor paths in E have price equal to the sum of the endpoint potentials modulo H, and every price of that residue in
\[
                          [R^{40},n/R^{14}]                    \tag{4}
\]
is available subject to the stated deletion and escape test. Only this original interval is needed.

By [the cycle consequence](outside_residues.md#fixed-returns-and-the-cycle-spectrum), H has odd part greater than one. Indeed all sufficiently long multiples of H in the indicated shorter internal interval occur as cycles, and a power-of-two H would give a dyadic there. Every through price of each link is divisible by \(H/\gcd(H,2)\ge3\). Thus no central link is direct. In the centroid decomposition take its two poles, its full through expansion and every hanging part at internal through sites, excluding hanging parts at the poles. Call this the closed link. Its interior has at most \(2/\beta\) vertices, since it is a side of mass at most half with two boundary sites. The total hanging mass based at any one site is at most \(1/\beta\), by the corresponding one-neighbor count. These bounds follow before rounding in the [centroid proof](stable_expander.md#the-physical-graph-and-its-skeleton). Open parts of different links are disjoint.

## 3. Clearing the actual incidences to K

Use the absolute edge bound \(c_0|V|\) for an arbitrary dyadic-free simple graph, by [Liu and Montgomery](https://arxiv.org/abs/2010.15802). For each power \(2\le D\le 256R^2\) take a maximal family of paths of that length between **different** K sites, with open interiors in E and pairwise disjoint there. At most \(c_0|K|\) are possible at each power, by the simple, dyadic-free projection at a common price. Mark the union of their open parts, at cost \(O(R^2 |K|)=o(\alpha n)\). No such power path has entirely unmarked interior in E. Also mark the original low sites in E.

Remove from consideration every anchor so marked or incident to a link with a marked interior site. This excludes at most
\[
                         3\cdot10^{-5}\alpha n+o(\alpha n)
\]
anchors by disjointness of open parts. A link whose two anchors remain under consideration is called clean. Its entire closed link misses the marks. Fold its true incidences from the open part to K to one extra vertex z. Keep the two poles separate. No edges just among the poles and z are used. The graph is simple and dyadic-free. A duplicate would open to a two-edge path and a new dyadic to a path of at most \(2/\beta+3\) edges, between different K sites with unmarked interior. Equal-end closure was already impossible in G. Every open site has its full degree in this fold. The statement is separate for each link.

## 4. The two local tests

Call the closed link S. The first local success is the existence of the one-defect support of item 1, and the second is the existence of a hanging component giving item 2.

If a nonempty component hangs at an internal joint x, take that component with its edges to x and to the merged z, omitting z if unused. This is a subgraph of the successful fold. All sites except possibly x,z have degree at least three. Prune leaves and isolates until the minimum degree is at least two. The result is nonempty with at most two bivalents. In detail, with z present, initial total positive deficit below three is at most four, both possible low vertices having degree at least one. A leaf pruning lowers deficit by at least one, and removing an isolate lowers it by three. Exhausting at least three sites this way would need at least five units. Without z the initial deficit is at most two. If two bivalents were present initially with no leaf, no step is needed. If there is one leaf and the other possible low vertex has degree at least two, the deficit after one step is at most two. With two leaves either an isolate arises or the second leaf still needs pruning, again reducing to at most two. This proves the second success, with order at most \(1/\beta+2\). Removing z if present leaves a physical subgraph of S.

Consequently a clean link lacking this second success has no hanging component. All its interior bivalents in the through graph are directly adjacent to z in the fold. No two are joined there by a through-graph path of length two or six. With all through prices congruent modulo H, the [zero-exception clean strand theorem](clean_strands.md#decomposition-and-clean-pieces) gives a single path of at most three edges. It must have exactly three, and \(H=3\) or 6. Its first interior site has a unit spoke to a real K label. This conclusion has no need of **any** one-defect comparison.

For a clean link with no first success, the local spoke proofs have their required comparison license. We detail why one may use the order \(|S|+1\) here, even though [the nested spoke lemma](nested_power_spokes.md#local-statement) gives a looser sufficient condition.

* A hanging component with no K incidence, kept with its joint and with a leaf joint pruned if necessary, would give the first success directly. At every through bivalent either a direct mark or a whole private hanging piece with a K incidence is available.
* In the nonpath test of [nested spokes](nested_power_spokes.md#pole-degrees-and-the-first-long-series-piece) and [large-divisor service](large_gcd_service.md#through-expansions-and-their-pole-incidences), three internal bivalents are supplied by the order-free [two-spare step](fixed_two_spare_step.md). Keep the appropriate subnetwork with the direct marks and chosen physical decorations at its internal bivalents. If an end were full, pruning the other if necessary would give a one-defect graph inside the fold. Every such test has just the one extra vertex z.
* For a decorated bivalent, an endpoint identification to z, after testing for a direct edge or a common neighbor, gives the required power. In the unused parallel branch remove the opposite leaf and merge the retained pole to z as in [the local construction](nested_power_spokes.md#supplying-every-position). These are identifications with z in the one fold, not new networks with extra terminals. When the candidate is simple, has minimum degree two and at most one bivalent, a failure to find a dyadic would be a first success, since deleting the merger leaves a subgraph of S. Any dyadic found must open at that merger by avoidance inside the fold.
* The remaining SPQR, edge-weight, image and counting steps of these two proofs make no further minimum-order comparisons. In particular the [noncrossing recurrence](nested_power_spokes.md#counting-the-loss-at-overlapping-spokes) tests integer assignments, not larger graphs.

Thus in this case we get a genuine through path of length p and a spoke from an internal position i to z of power length a, with \(2a\ge2^{v_2(H)}\), meeting the path only at that position. At large H we can alternatively use the stronger coverage assertion on a fixed longest passage from [large-divisor service](large_gcd_service.md#data-and-conclusion). Restore the actual K labels on the last edges of these spokes.

## 5. Counting the successful links

For \(H<400\), any matching of clean links with **either** success missing has size \(o(\alpha n)\). In both cases §4 gives a power spoke satisfying the two-part condition. Keep common data \(p,i,a,\phi(x)\) for an ordered pair of poles starting at x, and the actual K label. There are \(O(|K|R^6)\) classes by the order bound on the links. When K is empty there are no such links.

In a class of more than \(R^{10}\) matching links the [two-link rule](outside_residues.md#two-slots-and-an-actual-shared-label) gives two whose simultaneous removal leaves a 2-connected skeleton. Use the prefix of length i from the first x, both spokes through their one actual label, and the suffix of length \(p-i\) to the second far pole. These are disjoint links, so this is a genuine path of length \(p+2a\). The connecting price needed for a dyadic D must be \(D-p-2a\equiv p\bmod H\), since the endpoint potentials sum to p. This is equivalent to \(D\equiv2a\bmod H\), using \(2p\equiv0\). The class recurs on arbitrarily high powers since \(2a\) is itself a power divisible by the two-part of H. The interval (4) after the indicated shift supplies it uniformly at bounded H. The two-link rule ensures the prescribed closing path can omit both open link interiors. We have a physical dyadic, impossible. Thus all classes together cost \(O(R^{341})=o(\alpha n)\).

A matching of clean links of size at least \(10^{-3}\alpha n\) always exists. Otherwise remove from E the excluded anchors in §3 and the endpoints of a maximal such matching. Each component then has at most one anchor. If a component of order greater than \(|E|/2\) has an anchor, remove that one also. No giant remains since each piece off all anchors is within one link interior or one hanging part. By taking a union of components of size between \(|E|/4\) and \(|E|/2\) the boundary must have size at least \(\beta|E|/4\), much larger than the number removed. This proves §1 for bounded H in the indicated range.

For \(H\ge400\) every clean link already has the second success. Suppose fewer than \(10^{-4}\alpha n\) matching clean links have the first as well. Remove the ends of a maximal such matching and the excluded anchors of §3. A depth-first stack in the remainder reaches \(R^4+1\) sites. Otherwise when a quarter of E has been finished, its neighbors in E outside it are among the stack and removed sites, again contradicting expansion. Here \(R^4=o(\alpha n)\). Trim the resulting simple path to its first and last anchors, losing \(O(R^2)\) sites. It traverses whole clean links with no first success. Replace each transit by a maximum one on the same link. This is still a simple path, of length \(m'\gg R^2\).

On each passage of length l the large-divisor service in §4 gives power arms at all but at most \(100l/H\) internal sites. Each l is at least \(H/2\), so at least \((1-102/H)m'\) sites are served. The arms miss the path off their starts and are disjoint off K except for a matching of possible conflicts within individual links. Each price \(a_i\) is at most \(4R^2\) for large n. Use the [two images](residue_backbone.md#3-the-price-divisor)
\[
                     i+a_i,\qquad i-a_i+C,
\]
where i is position on the path and C is the first power at least \(16R^2\). A collision gives a price of either twice the larger power or C, by using the two arms and the segment between their starts. For nonconflicting arms this closes a simple dyadic at the same label or makes one of the excluded power paths between different labels. All its interior sites were unmarked because the entire links used are clean. The two images at a site differ, and a conflicting pair loses at most one image since the two sums are \(2i+C\) at different i. Hence
\[
                  \tfrac32(1-102/H)m'\le m'+C+1 ,
\]
impossible for large n. This finishes the proof for all H.

## 6. The true unrestricted comparison

For any fixed \(0<a<1000\), if \(n\le m^a\) and a graph in §1 exists, then
\[
                  n^{1/a}\le m\le 4/\beta+6
                       \le (4+o(1))n^{1/1000}+6
\]
This is impossible at sufficiently large n. More directly, the same exclusion works whenever \(m\ge 5 n^{1/1000}\) at large n, and likewise \(N\ge 3 n^{1/1000}\). Thus a denial of relative damage need not reach the global comparison order of the graph being tested.

For \(n\le m\) this permits every induced-subgraph application of RE in [Pass 599](https://github.com/EvanDashRust/Conjecture-Killers/blob/1a5d8b22/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-599.md#2-balanced-physical-separator-from-relative-deficit). In particular in the unrestricted minimum the balanced vertex separator has size \(O(m^{999/1000})\), and the real-boundary recursion gives pathwidth \(O(m^{1-\delta})\) for the fixed positive but unevaluated \(\delta\) there. The minimum-pair proof above did not require two distinct example orders to coincide. No effective bound on the order of a first obstruction follows.

## Checks and scope

The [finite controls](check_local_expander_obstruction.py) and [receipt](check_local_expander_obstruction.txt) test pruning at the local contacts, the two-part congruence and the paired-image count. The small nested-spoke recurrence also has its [own replay](nested_spoke_check.py). These finite checks do not certify the stable routing proof, the cited circumference search or the full theorem. In particular (4) requires sufficiently large n. Nothing here asserts a dyadic in every finite graph of expansion above \(1/39\) at small order.
