# Ordinary caps with few small odd prices require high ranks along a shortest path

31 December 2026 UTC. A physical consequence of [directional costs](directional_cost_runs.md). All the paths in the final rank assertion are disjoint as subgraphs in the original caps. They need not themselves concatenate on a single prescribed-end passage. Concatenation is used separately for terminal sections with small cuts.

## 1. A local statement

Let X be a genuine full opposing cap of price maximum b, including its two real leads and with no other incidences at these outside ends. Fix the two ends s,t. The physical graph is connected and dyadic-free, of order strictly below the one-defect minimum N. All other vertices are full. The argument equally allows an arbitrary connected such graph with boundedly many further low vertices. Put
\[
 d=\operatorname{dist}_X(s,t),\qquad
 A=\{\text{actual simple }s,t\text{ path lengths in }X\}.
\]
Use a positive threshold H on a sequence, with
\[
 d=o(H),\qquad H=O(b),\qquad dH/b\to\infty,\qquad
       |A_{\rm odd}\cap[1,y]|=o(y)\quad (d\le y\le H) .          \tag{1}
\]
The last bound is uniform over the indicated y. The order of X need not be bounded in terms of H.

There is a fixed small \(\lambda>0\) such that, writing
\[
      s_0=\left\lfloor \lambda dH/b\right\rfloor,
\]
one can find \(\Omega(d/s_0)\) pairwise disjoint intervals of distance levels from s, each within \([0,d]\) and of length \(\Omega(s_0)\), with the following property. Inside each interval there are \(\Omega(s_0)\) pairwise vertex-disjoint paths from its first to its last level. Thus a total of \(\Omega(d)\) disjoint physical paths of length \(\Omega(dH/b)\) are necessary. In particular
\[
                                 |V(X)| b\ \gtrsim d^2H .       \tag{2}
\]
One may replace \(s_0\) throughout the statement by **any diverging smaller scale** with the same constants. Constants here may depend on the fixed upper bound for \(H/b\).

## 2. Building actual passages across two low-rank boundaries

Write a for the chosen integer scale at most \(s_0\). Fix \(\epsilon>0\) sufficiently small, and set \(r=\lfloor\epsilon a\rfloor\). Use disjoint closed bands of integer levels
\[
       [u,u+2r+a],\quad 0\le u,\quad u+2r+a\le d.
\]
Start the first at zero and separate successive starting levels by \(2r+a+1\). For small enough \(\lambda,\epsilon\), there are at least \(d/(2a)\) full bands, since \(a/d\le\lambda H/b\). In one band use the left and right strips of length r at its ends. A strip is rich if at least \(\epsilon a\) vertex-disjoint paths in the graph induced by that strip join its extreme levels. If at least a quarter of the full bands have a rich strip, this already proves the rank assertion.

Suppose otherwise. In each band having neither strip rich, take a separator of fewer than \(\epsilon a\) sites in each strip between its two extreme levels by vertex Menger, letting the separators contain endpoints. An empty extreme level would require no separator. For the left strip, this separator \(Z_L\) also separates all levels at most u from all levels at least \(u+r\) in the full graph, since one edge changes the distance by at most one. The right separator \(Z_R\) has the corresponding property at the far end.

Fix one shortest geodesic P from s to t throughout, using its vertex at each integer level. In the graph with both separators deleted remove all components meeting levels at most u or levels at least \(u+2r+a\). Keep the other components and restore both separators, with all induced edges among the kept sites. Include the entire P portion of the band, adding any missing sites and its actual edges. Only the two strips can require new sites: every surviving site in a level strictly between \(u+r\) and \(u+r+a\) was separated from both outside regions. Take the component containing the P portion, calling it a tile.

The tile lies wholly in the band. Every site of it is full except for possible old low sites, the two separators, and the at most \(2(r+1)\) added P sites. Indeed a vertex of a kept component had all its neighbors in that component and the two separators. Adding the P segment costs the exceptional sites just counted and loses no old incidences. The tile terminals are exactly the two P sites of levels u and \(u+2r+a\) as a prescription of ends. Count the terminals too as possible low sites. Thus the bound z on the number of low sites including terminals satisfies
\[
                           z\le 4\epsilon a+O(1).
\]

Every simple tile passage extends on P, and all such substitutions in different bands are independent. The reason is that each level occurs on P just once, and retained material from different bands lies in disjoint sets of levels. A tile passage may reorder the levels within its own band. It cannot hit either retained exterior tail of P except at the correct terminal.

## 3. The odd count uses a separate tile

For each constructed tile let m be its maximum terminal length. One has \(m\ge a\) by P. For \(\epsilon\) small enough there are at least \(c m\) distinct terminal lengths in it, by the [ordinary linear count](linear_terminal_unbounded.md#1-statement). The tile also contains a pair differing by one by the [physical core test](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short), since its through core contains the whole P portion. These are tests on the physical subgraph, with the terminals and the separators charged and no edges added.

The sum of the m over the tiles is at most b by independent replacement at the maxima. Thus at most \(16b/H\) tiles can have \(m>H/16\). Choose \(\lambda\) so small that these are fewer than \(d/(16a)\). There remain at least \(d/(4a)\) usable tiles, by the assumption of §2. This is at least eight after decreasing \(\lambda\) again. Reserve one with **smallest m** for its unit pair.

The remaining usable tiles have summed maxima at least \(d/8\). Take tiles other than the reserved one until their summed maxima W first reach \(d/8\). Thus
\[
               d/8\le W\le d/8+H/16,\qquad m_{\rm reserved}\le W .
\]
Only one unit pair is needed, in the reserved tile. The sum of the selected menus has \(\Omega(W)\) distinct integers by ordinary integer addition: sum the cardinalities minus one, then add one. For each such price choose one of the reserved pair giving a final odd price, keeping P elsewhere. The multiplicity is at most two. This supplies \(\Omega(W)\) actual odd prices in
\[
                       [1,d+2W]\subseteq[1,H]
\]
for large indices. This violates (1), since \(d+2W\le10W\). This proves the rank claim. Each crossing uses at least \(r+1\) distinct vertices, proving (2).

## 4. Application and price filtering

On \(\Omega(n)\) of the sites of [the directional test](directional_cost_runs.md) take X to be the true opposition at i. Here \(h_i\) is the size of its actual uninterrupted run and \(b_i\) is its maximum. One has
\[
              d_i h_i\gtrsim n,\qquad b_i=o(n),\qquad
                       d_i=o(h_i)
\]
by that test and the existence of the odd prices from [square root runs](square_root_runs.md). Use \(H=h_i/4\). The inclusion of the two leads in X is important. To ensure strict order, it suffices that the two fork sites and this opposition occur in the actual derivation below N. Uniformly outside \(o(n)\) sites, [plain parity images §3](plain_parity_images.md#3-all-small-odd-prices) gives the last assertion of (1) throughout \([d_i,H]\) by diagonalization: the parity block span is at least \(2h_i-1\). Also \(d_i\to\infty\) uniformly here by \(h_i=o(n)\). The [ordinary parity theorem](linear_raw_parity.md#1-theorem) with its serial conclusion gives \(b_i>H\), since the opposite inequality would violate the last assertion at \(b_i\ge d_i\).

Therefore (2) and the path conclusion apply simultaneously in the separate caps on a linear family. In particular
\[
                        |V(X_i)|\, b_i\gtrsim n d_i.
\]
Here there is no assumption that X itself has bounded degree, is a single raw term or has just one rigid opening. A high rank in a strip might come from parallel paths not usable together in one terminal passage. No inference about a single route visiting all the expensive paths has been made.
