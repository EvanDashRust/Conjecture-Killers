# A shared exterior and two more contacts at each small part

31 December 2026 UTC. This is a reduction for [the least exposed induced set](minimum_star_piece.md) **under the order comparison**. The partial-region estimate used below is the written, unevaluated [marked slot loss](marked_slot_loss.md), not an effective coefficient. In particular the reduction does not assume that minimality of the original set is inherited after identification.

## 1. Data

Work in a simple dyadic-free graph G of order at most the [one-defect minimum N](terminal_comparison.md). Let H be the induced graph on a least-order n-set passing the exposure test
\[
                  b(U)\le |U| f(|U|),\qquad
                  f(x)=a/(1+\log x)^{1+\delta}
\]
of the cited note, with fixed \(a>0,\delta>0\). Include all original low sites in the exposure. The minimization can be over subsets of a prescribed region containing H. Write E for the exposed vertices of H. Consider \(n\to\infty\). Any set of unexposed sites with **at most three distinct neighbors outside** in H and of order \(o(n)\) has bounded size. Indeed include those neighbors, giving a proper tested set of order m with \(m f(m)<3\) or at most 3, and \(x f(x)\to\infty\). Use an absolute bound \(C_*\) for fixed \(a,\delta\).

Take a common set K of vertices of H. Consider disjoint connected nonempty sets U in \(H-K\), no edges between them, each of order at most \(s=o(n)\), with at most two more actual neighbors in \(H-K\). Call those extra contacts the poles. They can repeat arbitrarily between sets. Then apart from at most
\[
                       O\big(|K|\log^3(2s)\big)                    \tag{1}
\]
of the sets, one has
\[
                        |U|=O_{a,\delta}(1+|E\cap U|).             \tag{2}
\]
In particular the bound applies when K consists of all current omissions in making an expanding subgraph of H. We count *sets* in (1), not sites.

## 2. The contacts that can recur

Start with A equal to K. In each test keep U, all edges meeting U and their other ends, with no edges between exterior labels. Identify all incident A labels to one vertex z, retaining all poles outside A as distinct sites. If no A incidence occurs omit z. A duplicate or dyadic on this fold supplies a path in H of power length between **distinct** A labels, with open interior in U and its at most two retained poles. The duplicate gives length two. A cycle using the same label twice would already be a cycle of the old graph. This uses length at most \(s+3\).

Among the unsuccessful sets choose a maximal collection of these witnesses with disjoint open interiors, one path per selected U. At each power the paths number at most \(2|A|\). In fact the projection on A is simple by the doubled-power test, and any dyadic in that projection lifts. If there is any path, the projection omits its open interior, so has order strictly below N and is 2-degenerate. This is a separate count at each power.

Drop the selected sets from consideration and add their retained poles to A. Any unsuccessful but unselected U must lose at least one retained pole. Otherwise its former witness had no interior meeting with the selected ones: separate sets are nonadjacent and no interior site of any U can be a different set's pole. Save the successful sets with their own original tests already fixed and repeat on the rest. At most three rounds suffice, since a failed test with no retained poles cannot be blocked by a witness from another set. Each round costs \(O(|A|\log(2s))\) sets and at most twice that many additional labels. This proves (1). We do not make the folds simultaneously.

## 3. One successful fold

Write X for the successful graph on U, its remaining poles, and the possible z. It is a genuine simple dyadic-free graph of order at most \(s+3<N\). Mark all exterior sites and \(E\cap U\). Every unmarked vertex has its entire star from H except for the indicated label identification, which preserves degree by simplicity of the fold.

Every connected nonempty unmarked set V with at most two outside neighbors in X has bounded order. It cannot have fewer than two: keep V and its incidences, pruning a sole outside leaf if necessary, contradicting the strict one-defect comparison. With two neighbors x,y, keep the subgraph with all incidences to V. Each of x,y has degree at most two in it. Indeed if one had degree at least three, prune the other if a leaf and again obtain a forbidden one-defect graph. Thus when one of x,y is z, at most two distinct original A ends were involved. In all cases V has at most three distinct neighbors in H, so \(|V|\le C_*\) by Section 1.

Take the inclusion-maximal such V. These are disjoint: if incomparable connected sets intersect then the intersection has neighbors in both differences, so the submodular exterior boundary of the union is at most two. The union is unmarked, contradicting maximality. They also cannot be adjacent, since each would then have at most one remaining exterior neighbor outside their union. Each has exactly two distinct neighbors among the remaining vertices.

## 4. Passage to the marked region

On the remaining vertices retain physical edges and replace the pieces by slots at their neighbor pairs, grouping *all* pieces at the same unordered pair into one slot together with any direct edge there. Each slot is either bare or a true two-terminal expansion. To check this, keep just the pair and edges in that slot. Only the ends might not be full, and the degree test in Section 3 again bounds their incidences by two apiece, so at most two pieces were grouped. Each piece has both contacts. Any branch off the terminal block chain, including at an end, gives the same impossible one-joint comparison. Hence the slot consists of through paths, a chain of ordinary blocks with unit bridges and identifications by [the ordinary decomposition](general_pole_geometry.md#physical-bodies-and-decomposition). This uses the strict order of X. In particular the maximum through price of every slot is at most \(2C_*+1\).

The resulting logical graph is simple. A set of unmarked logical vertices with at most two exterior logical neighbors would lift by adjoining all pieces incident with that set. Its only possible outside neighbors in X would be those same two. A connected component containing any one of the chosen logical vertices now contradicts maximal removal in Section 3. Thus the logical three-neighbor requirement holds. Every unmarked logical vertex and every nonanchor retains full physical degree. The expansion is X itself. Apply [marked slot loss](marked_slot_loss.md) at a fixed cutoff above all these maxima, with any fixed positive excess parameter. This gives \(O_{a,\delta}(1+|E\cap U|)\) remaining logical vertices.

There are also only linearly many slots in that number, with a constant depending on \(C_*\). Give each a physical passage of power length, allowing one and two. Indeed use the direct edge, a common neighbor or the identification of the two terminals in that slot alone. In the last case the merger has degree at least two, the interior is full and the order is strict, giving the power. At each fixed power the projected graph on the remaining sites is simple and has no dyadic. It is of order strictly below N, hence has at most twice as many edges as vertices. The number of powers is bounded. Restoring all slot interiors proves (2).

The argument bounds the order of small parts regardless of how many labels in K they see, including the parts that contain original exposure. No size assertion is made for a failed test charged in (1).

The [three-round controls](check_terminal_scale_matching.py) and [receipt](check_terminal_scale_matching.txt) exercise the reduction in remaining poles on synthetic set systems. The projection and marked-slot inputs are written dependencies.
