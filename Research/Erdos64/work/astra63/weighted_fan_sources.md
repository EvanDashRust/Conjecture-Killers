# A linear escape rank with distinct starting heights

31 December 2026 UTC. This is a source-group version of the [three-arm cut](three_rail_diameter.md#1-the-fan-and-the-rank-that-would-suffice). The deleted source groups may contain arbitrarily many visits to the same height and an arbitrarily large number of incidences. A minimum-link choice lets the missing rail portions be used as bridges only.

## 1. Statement

Use a simple 3-connected skeleton R with marker e, G obtained by omitting e, and true ordinary slots in the same simple dyadic-free comparison strictly below N. Let w be the longest consecutive width at the marker ends in G, L bound its longest simple **logical** path, and B bound every individual slot maximum. Let C be a simple cycle in R through e. Consider any three internally disjoint arms X,Y,Z from different C sites to a common v outside C, missing C internally and meeting one another only at v. Write \(x_0\) for the X start.

Let f be any integer 1-Lipschitz function on logical edges of G. In the interior of the integer range from \(f(x_0)\) to \(f(v)\), take any set I of d different levels with
\[
       d\to\infty,\qquad w=o(d),\qquad
       L\le d^{2-\epsilon},\qquad \log(2+B)=d^{o(1)}.
\]
Then in \(G-\{x_0,v\}\) there are \(\Omega(d)\) paths from internal X sites with **different initial f levels in I** to the union F of the other two open arms and \(C-\{x_0\}\). They are vertex-disjoint apart from possible equal final sites and stop at their first F visit. This does not require a minimum fan. For example take f equal to distance to C in G and I the middle third of the levels on the way to v.

Intermediate X visits are allowed. The conclusion does not assert that the final X sites before the exits have distinct levels. Removing these visits by trimming without controlling the change of height would not prove such a statement.

## 2. A comparison allowing omitted path segments

Here is the general calculation. Suppose in G a path between distinct sites s,t and all alternatives in a tested subgraph lift to the terminal menu, with one fixed outside translation. Let the tested graph consist of genuine pieces and a list of \(r=o(d)\) special segments. Each special segment has two specified ends in the genuine part, its open interior misses the genuine part, and its interior meets no other segment. These are actual paths of complete slots that we may hold fixed. Outside the segments the number of logical vertices missing any incidence of R is \(o(d)\), counting all segment ends as damaged. Only the open segment interiors may have unlimited additional losses.

Give logical cost zero to special segments and one to every other logical edge. If the tested graph is connected, under the four numerical hypotheses of §1, the minimum such cost between s and t must be \(o(d)\). To prove this, suppose the minimum is \(\Omega(d)\). Choose a simple s,t path using **as few special segments as possible** irrespective of their lengths. Assume neither s nor t lies inside an open segment. Delete all unused special segments and retain the component containing this path. Every surviving segment is now compulsory on every s,t path. Otherwise such a path would use a proper subset of the chosen list. Consequently each of its edges is a bridge separating s from t, since a detour would leave a connecting walk after the edge was deleted.


Deleting the remaining special segments leaves a chain of genuine connected subgraphs between s and t. Include all attached portions on each side of a bridge in the corresponding subgraph. Each subgraph has two specified sites by this chain order, possibly coincident. They can be chosen independently at their true segment-end prices, with the bridge passages fixed. Let \(d_j\) be the logical distance between the specified sites of a nontrivial subgraph and \(z_j\) its number of damaged sites. We have
\[
                     \sum_j d_j\gtrsim d,\quad
                     \#\{j\}=o(d),\quad \sum_j z_j=o(d).
\]
Indeed choosing shortest logical paths on the chain gives a walk of that total cost and all the damage outside open segments was counted already. We have not contracted an edge for a physical comparison.

If some \(d_j\gtrsim d\), [near-quadratic distance with sparse damage](nearly_quadratic_sparse_stars.md) applied there contradicts the path bound. Hence \(\max d_j=o(d)\). Discard all terms with \(d_j\le K_d(1+z_j)\), where \(K_d\to\infty\) sufficiently slowly to lose only \(o(d)\) of the distance sum. On each remaining term the maximum physical price \(p_j\ge d_j\) has \(\Omega(p_j)\) different prices and a unit pair by [linear terminal counting](linear_terminal_unbounded.md) and [the through-core unit test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short). The only possible low sites are among the \(z_j\) missing-star anchors. The simultaneous list on the chain therefore gives
\[
                    \sum_j\min(w,p_j)=O(w)
\]
by [the independent list bound](width_rank_budget.md#1-bounded-rank-along-a-descent). But w is now at least one and the quotient by w is at least \(\sum d_j/\max(w,\max d_j)\to\infty\). This contradiction proves the calculation.

## 3. Cutting by groups

Use vertex Menger or integral flow in \(G-\{x_0,v\}\), first introducing one source vertex for each level in I, connected out to all open X sites of that height. Place capacity one at the level vertices and all ordinary vertices outside F. Allow unlimited final capacities at F and no continuation from F. A failure of §1 gives, along a subsequence, a set U of \(o(d)\) level vertices and a set S of \(o(d)\) ordinary sites outside F separating the remaining starts from F. We regard U as a set of integers.

Add \(x_0,v\) to S. Off \(S\cup F\) retain all components containing some site of \(X-S\) with height in \(I-U\). Restore all their incidences to S. They have no F neighbor, by the cut. Thus every retained open site has its full logical star. Restore X in its entirety, with its genuine slots. Every interval of X strictly between successive S visits lies in one component off \(S\cup F\) if nonempty. If that component was not kept, include just this X interval with its two end edges, declaring the path between the S visits special. Also declare any edge between successive S visits special. Retain the connected component of X. The number of special segments is \(o(d)\), their interiors are private and only S may have missing stars outside these interiors.

Every directed level crossing from j to \(j+1\) on a special segment has j outside \(I-U\), with one possible exception per segment for an edge leaving an endpoint. More explicitly, an internal vertex of the segment cannot have height in \(I-U\), since its component would then have been kept. Forget the \(O(|S|)\) levels of the S sites and the levels of U. Any route from \(x_0\) to v must still cross at least \(d-o(d)\) of the other levels in I, each on a genuine nonspecial edge. If the height decreases from \(x_0\) to v, cross each level downward instead, or negate f. Hence the minimum cost of §2 is at least \(d-o(d)\).

Every path between these terminals in the retained comparison can use the other arm Y, the arc of C containing e and then the omission of e. Its entire true menu thus lifts with one fixed translation. This contradicts §2 and proves the rank bound. No interior simplification of the X portions of the resulting flow was used.
