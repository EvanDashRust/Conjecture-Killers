# Linear traversals on dense pairs of rails

29 December 2026 UTC. This treats a restricted but order-free version of [the permutation-rung problem](permutation_rungs.md). The restrictions are a density comparison to the rails and the indicated dyadic and price tests. We use [the unit-edge saving](unit_path_saving.md) and [the adjustable bin estimate](weak_bins.md).

## Rungs of unit length

Let \(P,Q\) be vertex-disjoint paths with \(n\) sites between them. Suppose \(k\) matching edges join the two paths and the union is dyadic-free. For each fixed \(\delta>0\), if \(k\ge\delta n\) and \(k\) is sufficiently large, a simple path between the ends of \(P\) traverses \(\Omega_\delta(k)\) of those edges. The relative order on \(Q\) is unrestricted.

Partition each rail into disjoint consecutive bins of \(B\) sites, shortening the final bin. There are \(t\le2+n/B\) bins. The number of occupied pairs is \(O(tB^{.999})\). Fix \(B\) sufficiently large depending only on \(\delta\). Then for large \(n\) fewer than \(k/2\) edges occur alone on their bin pair. Among pairs having at least two edges choose a maximal set with no bin used twice. Each choice covers at most \(2B\) edges of that population, so at least \(k/(4B)\) pairs are selected. Use two edges on each selected pair. Replace the interval between the two \(P\)-tips by those edges and the intervening \(Q\)-subpath. Replacements in different pairs have disjoint supports, including on \(Q\). They therefore occur on one simple path, giving at least \(k/(2B)\) traversed edges.

The same argument with five edges required per pair supplies \(\Omega_\delta(k)\) disjoint groups of three monotone rungs each, by the elementary monotone subsequence lemma. For one triple in corresponding order the straight top passage and the detours via each two rungs give signed changes \(g_{12},g_{23},g_{13}\) with \(g_{12}+g_{23}-g_{13}=2\). These are genuine alternatives between fixed ends in one top bin. Combining a bounded number of groups by [two-role compression](module_progression.md) gives a two-unit switch. This does not promise a path back between the bottom ends at the same time.

## No large true prices in a dense private bank between two paths

Use the actual least singleton failure with maximum opened circumference \(M\) and \(L=\lceil\log_2(2M)\rceil\). Take **any** two vertex-disjoint logical paths \(P,Q\) in one opening. Consider pairwise vertex-disjoint connecting paths with open interiors off both rails. For any fixed \(a,c\ge1\) there is an exponent \(d\) such that among the connectors of at most \(L^c\) logical edges fewer than \(M/L^a\) can contain a slot of **true maximum** above \(L^d\), eventually. The slot need not have a large selected interval. No logical degree bound is required.

Suppose \(k\ge M/L^a\) such connectors exist. Each uses a nonbare edge. Put
\[
                   b_0=\lceil 10(a+c+4)\rceil,\quad
                   B=\lceil L^{b_0}\rceil,\quad
                   d=b_0+a+5 .
\]
By [path control](path_price_cut.md), partition the rails in logical bins of at most \(B\) sites, numbering \(t=O(1+ML^2/B)\). Keep one representative per occupied bin pair. By the adjustable bin estimate the number of such pairs is
\[
              O(t B^{7/9}\log^{14/3}(2B))=o(M/L^a).
\]

Using two paths per selected pair as before gives a single simple logical path with at least \(k/(2B)\) different slots of true maximum above \(L^d\). This contradicts [the arbitrary-path estimate](path_price_cut.md#other-paths), whose upper bound is \(O(L^2(1+M/L^d))=o(k/B)\). This argument needs no change of the actual orders or of any prices. Its obstruction uses an arbitrary open path, not a cycle through the same set of connectors.

For a matching of **direct slots** of either kind there is a further simultaneous consequence. For fixed \(a\ge1\), a matching of \(k\ge M/L^a\) slots between \(P,Q\) gives a family of at least \(M/L^{O_a(1)}\) independent two-unit switches on a simple passage from the first to the last site of \(P\). The switches use pieces of \(Q\), potentially making those pieces unavailable for any closing route.

Indeed first remove the expensive connectors by the previous result at \(a+1,c=1\). Also break the rails at the \(O(L^2)\) exceptional steps in [path control](path_price_cut.md). The total remaining true price is \(O(ML^2)\). Make bins with at most \(B_1=\lceil L^{2000(a+5)}\rceil\) physical sites at the chosen low realizations, cutting at original logical sites. Greedily skip the next rail edge when it would take the count above \(B_1\). Charging that rejected edge once gives \(O(L^2+ML^2/B_1)\) bins, including singletons. A selected rail edge longer than \(B_1\) never belongs to a bin. The intervening gaps still exist in the original route.

On bare slots (1) of [the unit-edge bound](unit_path_saving.md) applies to the physical bins. On nonbare slots use the adjustable bound at \(B_1\) on logical bins, which have at most as many sites. Thus there are \(O((L^2+ML^2/B_1)B_1^{.999})=o(k)\) occupied pairs. Select disjoint rich bin pairs as in the unit case, requiring at least five slots per pair. Take an ordered triple on each. If the middle rung is a bare unit, its two-difference relation holds at the fixed chosen lows. If it is active, a detour through it admits a unit change, usable twice as an identity. All indicated local prices are bounded by a fixed power of \(L\) since the retained slots have bounded true maxima and each rail turn fits in a bin. Group \(O_a(\log(2L))\) triples at a time by [two-role compression](module_progression.md) to obtain two actual totals differing by two. All groups use distinct pairs of bins and each local path is between fixed sites in \(P\). The resulting sum on the through passage contains a full progression of step two and span \(M/L^{O_a(1)}\). The other portions of \(P\) may be fixed at any one choice.

A large gap between consecutive bins can still dominate the initial price. Neither passage through the other rail nor actual closure at either end is inferred from projection. The statement gives no such disjoint family if many of the given connections share a high vertex.
