# Counting by logical order under tight remaining prices

Use the real private slots of [the opened decomposition](general_pole_geometry.md#physical-bodies-and-decomposition) on simple logical graphs $G$ of order $n\to\infty$. Assume the expansions are simple, dyadic-free and of order strictly below $N$, with full internal stars. Suppose there are $o(n)$ marked anchors such that each nonempty set avoiding them, with at least three vertices in its complement, has at least three distinct outside neighbors. This includes the opened 3-connected skeleton, marking the two ends of its missing edge.

Let $F$ be selected slots with independently available intervals $[\ell_e,u_e]$, $u_e\ge2\ell_e+1$, of minimum width $W\to\infty$. For the other slots write $p_e$ for the **maximum actual through length**, and assume
\[
                \lim_{J\to\infty}\limsup_i
                    \frac{\#\{e\notin F_i:p_e>J\}}{n_i}=0 .
\]
Then $|F|=o(n)$ at **arbitrary logical degree**. This extends [the integrable-degree result](activation_density.md) by applying [the cell partition](activation_components.md) and [the hub argument](activation_hubs.md) on the logical graphs. Below are all changes of hypothesis or measurement needed in that proof.

## Cutoffs and projected tests

Assume $|F|\ge\epsilon n$ on a subsequence and fix $0<\alpha<\min(1/10,\epsilon/100000)$. Pad the original marked set to at least three sites. Choose a **fixed** $J\ge1$ by the tail assumption so at most $\alpha n$ nonselected slots have $p_e>J$ for all sufficiently late inputs. Omit those edges and mark both ends. A fixed $J$ is important since later metric separations may depend on it.

Every logical subgraph is 2-degenerate. Otherwise retain the complete slots of a subgraph of minimum degree three. Each retained anchor gets at least one physical incidence per retained edge, and each internal star is full. This violates the order comparison on the actual subgraph. Thus even the initial logical graph has fewer than $2n$ edges, and the same estimate holds on nonempty induced subgraphs. The high-site reduction of [the hub proof](activation_hubs.md#controlling-the-high-sites) applies, deleting at most another $\alpha n$ edges. All degrees, cell sizes, costs in edges of deletions and normalizations by $n$ are **logical**.

Give each retained nonselected edge a single actual positive length at most $J$. The interval test on every simple logical circuit follows by private substitution on that circuit. In the projection and bounded-path tests, multiply the upper bound on the number of edges per branch by $J$ to bound its signed cost and multiply the corresponding triangle bound by $J$ for the total selected excess. Thus the required finite lower thresholds for $W$ there are multiplied by $J$. One may equivalently invoke [the active minor lemma](activation_minor.md). The choice of short cycles defining active edges and the gap between active levels still count **logical edges**, with witnesses entirely off the high sites. The same small-cell partition applies, with the three deletions costing at most $3\alpha n$. We have at most $10\alpha n+o(n)$ current marks.

## Four spokes at actual costs

In the [four-path test](activation_hubs.md#three-elementary-path-tests), use the selected lower prices and the fixed choices elsewhere to compute the spoke lower lengths $P_i$. For connectors with logical lengths $d_{ij}$, use actual lengths $d'_{ij}\in[d_{ij},Jd_{ij}]$. A spoke of at most $M$ logical edges has nonselected cost at most $JM$. Consequently
\[
                   (d'_{ij}-2JM)/2<D_{ij}-P_i-P_j<d'_{ij}.
\]
For logical connectors of bounded length this again forces the equality of the opposite sums of powers by divisibility and cancellation. The impossible pattern is now
\[
              d_{12},d_{34}\le a,\qquad d_{13},d_{24}>2Ja+2JM.
\]
No change to a spoke when comparing the different circuits is allowed or needed. Each circuit individually has a simple physical realization because its two spoke interiors are private, its connector avoids them and the hub, and distinct logical slots share only their anchor sites.

In the large inactive components use balls of radius $\lceil2Ja+2JM\rceil$ when removing the first close pair from consideration. Choose the cluster size $R$ with these larger fixed balls in the multiplicity estimate, then require $S\ge R$ in the same order of parameters as in the hub proof. For groups attached only to hubs, take $T_0=\lceil16J(H+2)\rceil$ in place of $16(H+2)$. On a simple nonselected path of $T_0$ logical edges avoiding the special labels, its first two and last two ordinary labels have within-pair distances at most $a=H+1$, and cross distances at least $T_0-4H-2>2Ja+2JM$ with $M=H+1$. The same four fresh cells force a contradiction. This bounds the number of edges of every simple nonselected path in one group by a fixed constant. All $o(n)$ charges per hub or group are multiplied only by fixed constants.

## Tests after actual restoration

For each small piece or group to which the [damaged width bound](wide_exterior.md#a-sparse-damage-version) is applied, mark every lost incidence at its retained anchor. The one-contact payment still holds. A piece with a link and at most one attachment to the rest cannot have no current mark off that attachment. In that event all its other sites form a nonempty set avoiding the original padded marks with at most one exterior neighbor in the original graph. Their complement includes those three marks. This is impossible. The same check covers an added hub as sole attachment, and all parts hanging off the tree of contacts at a single site. Pieces with no external attachments can simply use their current marks. For a 2-connected original graph the one-attachment impossibility also follows by deleting the attachment when there are sites outside the piece.

Now, and only for these local tests, expand **fully** every retained nonselected slot. Represent each retained selected slot by a single link with its interval. The test graph is simple by the private-slot hypotheses and simplicity of the logical skeleton. A cycle with selected links lifts by inserting the actual chosen paths in the deleted slots. This remains true at an identified end, and the lifts of different selected slots have disjoint interiors. Every light component is an actual subgraph of the expansion of order below $N$. Full internal stars are unchanged. An unmarked retained anchor has its entire logical star, of degree at least three by the original unmarked-set condition.

Even a cut through interiors of expanded slots poses no problem. If one shore has a selected end but no mark, its anchor set avoids the original marks and all added marks at lost incidences. At least three original edges to distinct outside anchors survive. Their physical passages, or the corresponding single links, are edge-disjoint and each crosses the cut. This gives the required marked cut condition.

Only light turns **between selected incidences** need a length bound. Their ends are retained anchors. A simple path between distinct such anchors projects to a simple logical path of whole nonselected passages. An excursion returning to its entry anchor would repeat a site, and a private slot has no other exterior contact. Coincident ends give only the trivial turn. Thus a logical path bound $b$ gives actual turn bound $bJ$ irrespective of the size or internal diameter of an expanded slot. As $W\to\infty$, all the required applications of the damaged theorem hold simultaneously for the finite lists of $b$.

Including the extra initial deletion, the final bound of [the hub argument](activation_hubs.md#sum) becomes
\[
                  |F|\le7\alpha n+3576\big(10\alpha n+o(n)\big)+o(n),
\]
contradicting the choice of $\alpha$. The number of physical vertices in the full restoration never occurs in this estimate. The theorem concerns width density under tightness of the remaining maxima. It does not establish that tightness from the interval inequality alone.
