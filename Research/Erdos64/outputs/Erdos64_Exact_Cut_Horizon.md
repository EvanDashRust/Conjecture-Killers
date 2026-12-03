# Two maximum cuts can have shortest eligible cycles of lengths 8 and any prescribed power of two

For a maximum cut $C$ of a graph write $\ell(C)$ for the least power of two at least four that is the length of a simple cycle with zero or two monochromatic edges. Use infinity when there is no such cycle.

**Theorem.** For every integer $k\ge4$ there is a finite connected simple cubic graph $G_k$ of girth five such that

$$
\min_{C\ \mathrm{maximum}}\ell(C)=8,\qquad
\max_{C\ \mathrm{maximum}}\ell(C)=2^k.
$$

The cut attaining the upper end also has shortest entirely crossing dyadic cycle exactly $2^k$. The graph and its two optima depend on $k$.

**The patch.** Take two pentagons labeled $0,1,2,3,4$ and $5,6,7,8,9$ in cyclic order. Join $0$ to $5$ and $2$ to $7$. Give the six degree-two sites $1,3,4,6,8,9$ one color and the rest the other. The four monochromatic edges are $34,89,05,27$, where each pair denotes an edge. A cycle using both joins chooses paths of lengths two or three in each pentagon, so its length is six, seven or eight. There is a unique C8,

$$0,\ 4,\ 3,\ 2,\ 7,\ 8,\ 9,\ 5,\ 0.$$

Its four monochromatic edges alternate with crossing edges. There is no C4.

**Why the cut extends.** In any new coloring of the patch, let $j$ be the minority count among its six port colors, measured after a global color interchange so at most three differ from the displayed color. The patch contains at least $4-j$ monochromatic edges. For $j\ge2$ its two disjoint odd pentagons suffice. For $j=0,1$ consider separately each joining edge and the four ring edges from its two endpoints to their ports. To cross all five edges, the two ports on one end must have the same color, and the two on the other end must have the opposite color. This needs at least two changed ports. Each joining-edge group therefore has at least one monochromatic edge. The two remaining edges $34,89$ have at least $2-j$ between them. This proves the bound for every coloring.

Set $H=2^{k-1}$. At each of the six ports attach a private binary tree by an edge, with five leaves labeled by the other ports. For every pair of ports join their reciprocal leaves with a new private path of length greater than $H$, choosing its parity to make every added edge cross in the displayed coloring. The resulting connected graph $R$ has only degrees two and three. In any new coloring, pair the $j$ changed minority ports to $j$ distinct majority ports. The $j$ resulting paths through trees and leaf connectors are edge-disjoint. Every such path loses at least one originally crossing edge because exactly one endpoint changed after the global color interchange. Thus every coloring of $R$ has at least four monochromatic edges, attained by the display. Every cycle of $R$ leaving the patch traverses a whole connector and has length greater than $H$.

**Cubic completion.** Let $h$ be the number of degree-two sites in $R$. Choose two adjacent interior sites $t,u$ of one long connector. Index copies of $R$ by a finite connected bipartite $h$-regular graph with a perfect matching of each of $h$ colors, one color per deficit site. Start that index graph as the $h$-cube with coordinate edge colors. The colors assigned to $t,u$ span a simple alternating square. Take $k-3$ successive binary homology covers of the index graph, retaining its bipartition and individual edge colors.

For completeness, construct one such cover by choosing a spanning tree. Give each non-tree edge its own independent coordinate in a binary vector space, with zero label on tree edges. Crossing an edge adds its label to the sheet coordinate. The resulting cover is finite and connected. A lifted simple cycle projects to a cyclically nonbacktracking closed walk with zero sum, so every non-tree edge is traversed evenly. The edges with odd traversal count form an even subgraph, which on a tree must be empty. The support contains a base cycle; the length of the walk is therefore at least twice the base girth. Conversely a simple base circuit contains a non-tree edge exactly once, has nonzero label sum of order two, and lifts to simple circuits of twice its length. After the stated iterations the index girth is at least $4\cdot2^{k-3}=H$ and the chosen square has lifted to a simple alternating $t,u$ circuit of length exactly $H$.

Use the displayed coloring of $R$ on one index shore and interchange colors throughout the copies on the other. For each index edge join its named deficit sites in the two copies by a physical edge. The completed graph is finite, connected, simple and cubic. All added edges cross, and each copy already attains the minimum possible four monochromatic edges. The displayed cut is globally maximum. A simple cycle passing between copies projects to a nonempty closed trail on the index graph: each index edge corresponds to a unique joining edge and cannot be used twice. Consecutive joining edges use distinct deficit sites in the intermediate copy. Hence the physical cycle length is at least twice the index girth, or $2H$. Following the selected $H$-cycle in the index and taking the single crossing edge $tu$ in each visited copy attains $2H$ as a simple entirely crossing cycle. Distinct index vertices ensure distinct copies.

**The two extrema.** In the displayed cut every dyadic shorter than $2H$ has length at most $H$ and lies in a patch copy. There it must be the alternating C8 with four monochromatic edges. Thus $\ell(C)=2H$. For any other maximum cut the monochromatic-edge budget is still four per copy in total. If one of the disjoint specified C8s uses fewer than four, parity gives zero or two. Otherwise those C8s exhaust the entire budget and the exterior $2H$-cycle is entirely crossing. This bounds every $\ell(C)$ by $2H$.

Finally, in the displayed cut on a chosen C8, flip both vertices of alternate crossing intervals. Each two-vertex interval by itself loses two crossing edges and gains its two outgoing monochromatic edges. The chosen intervals are disjoint with no monochromatic edge between them. An extra crossing edge between them would make their simultaneous flip improve the cut, contradicting its global optimality. The simultaneous flip therefore preserves optimality and makes that C8 entirely crossing. The patch contains a pentagon, and the construction creates no cycles of length at most four. This proves the lower extremum and girth assertion.

This family supplies actual eligible cycles at both extremes. A proof for all fixed maximum cuts must allow the exponent to depend on the graph even when an ordinary C8 is present. The general unbounded question remains outside this theorem.
