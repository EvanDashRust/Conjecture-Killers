# Terminal gaps after a connected deletion and a reserve for parity

## The deletion statement

Let X be connected, simple, dyadic-free and of order at most the one-defect minimum N, inside a finite simple 3-connected host H. Take a connected subgraph C of X, permitting the empty deletion too. Let G be a component of \(X-V(C)\), with specified distinct terminals and maximum simple terminal price B. In addition to the comparison inputs of [no macroscopic gap](no_macro_gap.md), assume for fixed \(\delta>0\)
\[
    B\to\infty,\quad \operatorname{circ}(X)=O(B),\qquad
    |C|+\#\{\text{sites of X missing an H incidence}\}=O(B^{1-\delta}).
\]
Then all gaps in the terminal spectrum of **G**, adjoining zero at the bottom, are \(o(B)\). There is no bound on incidences lost from G into C. The same holds for a fixed number of connected deleted pieces of the stated combined order. The set below denoted C is then their union, with one color per connected component. We give the details since applying the earlier statement directly to G could charge too many sites.

Assume a gap below the price p of a path P, of length \(g\ge\eta B\). Clean **X** off P by [the fan argument](distant_rails.md#cleaning-off-the-geodesic). Keep the component of P off C in this cleaned graph. Apply [the gap extraction](gap_leaf.md) there with the following qualifications.

* Savings are forbidden in G. Choose all ears in the extraction off C. When the long-rung test uses original fans in X, omit the isolated private components of X off the two rails that meet C. There are at most the fixed number of deleted pieces, since each avoids the rails and is connected. The other isolated private components in use meet neither the rest of P nor C. Any short ear obtained inside one lies in G, even if some of its sites were removed by cleaning. Its off-P interior cannot meet an earlier chosen ear with tips outside the two rail ranges. The tests with outside links in X use only the bound \(O(B)\) on cycle lengths. Enlarge the constants in the rank threshold \(O((1+B/L)^4+L)\) for cutoff \(L=\lfloor B^{4/5}\rfloor\) by the fixed circumference factor and number of omissions.
* Thus obtain F meeting P exactly in I, with \(|I|=\Theta(B)\), geodesic in F, and \(O(B^{1-\mu})\) marks and labels for \(\mu=\min(.1,\delta)\). Besides the two P tails the labels now include C. The cleaned graph has polynomial path bound, by the vine argument after adding the terminal edge. Indeed any simple terminal path in X splits at its P sites, with each off-P piece costing \(O(B)\) by the cycle bound. There are at most \(|P|\) pieces. This bounds even cycles using the new edge by \(O(B^2)\). Every surviving site of F lies in that block by its original fan, or belongs to P.

Run [the disjoint split](gap_sections.md) with \(\nu=\min(10^{-10},\mu/10)\), \(\lambda=\nu/1000\). In the separator proof the same bounded number of extra private components is omitted. In (1) there, the new target is still in F, so the short-start bound and the no-binning argument work unchanged. The outside labels in the projection include C. At most \(O(B^{1-4\lambda})\) marks in total suffice in the disjoint cells. The extension by the tails is in G, so their maxima sum to at most B.

There are again \(\Omega(B^\lambda)\) good cells with maxima at most \(2h,\ h=B/\lfloor B^\lambda\rfloor\). Each has more than \(B^{1-3\lambda}\) disjoint approaches to the **combined** exterior set by the saturation argument, since removing access to all those labels leaves the requisite small number of actual damaged sites. For simultaneous shortening, classify third tips by left tail, right tail, or connected piece of C. Within each class the connection is outside F and the weaving cycle has price \(O(B)\). Thus for prefix threshold \(\lceil B^{1-2\nu}\rceil\) the marked-path transversal has order \(O(B^{6\nu})\). The hanging components, joint comparison and projection are as in [short approaches](short_gap_approaches.md) and [the connected deletion calculation](connected_detour.md#cleaning-short-arms-and-disjoint-cells). In the long-pair test use actual label, distance scale and start bin. Two in a class give a physical return for the three-socket passage. Every passage with it forms a simple cycle in X and hence has length \(O(B)\), sufficient since \(d_i\ge B^{1-\nu}/2\). The combined exceptions cost
\[
              O((B^{6\nu}+B^{1-\mu+\nu})\log(2B)).
\]
Discard arms meeting a section mark as well. There is one arm of price at most \(B^{1-\nu}\) inside each good cell up to its final edge.

Take a class of positive density. For a tail, use the same bin, bit and gcd selection, reversal and exact closure of [no macroscopic gap](no_macro_gap.md). Reversals are inside G because both arms go to the chosen tail. For a connected piece of C, take a fixed spanning tree there. Choose one gcd, one parity of the indices and one bit of start coordinate plus arm price plus target depth. The slope and subcell proof now uses the start coordinates alone. As in [the connected closure](connected_detour.md#all-occupied-gives-a-dyadic-as-well), the tree price is \(O(B^{1-\delta})\), negligible at the chosen scale. The ordinary gains from the intervening class members give the target exactly. Either cycle is physical in X. This proves the deletion statement.

## Reserving parity on a bounded odd cycle

Here is a consequence where the two parities give **the same location**. Assume X as above has circumference c tending to infinity, at most \(O(c^{1-\delta})\) sites with a lost H incidence and order at most N. Use additionally the inputs of [bounded physical witnesses](physical_three.md) and [the linked obstruction](linked_obstruction.md). There exist a bounded odd cycle Q and numbers
\[
                      2c/3-O(1)\le b\le c
\]
such that **in each parity** the cycle lengths in X are \(o(c)\)-dense in \([0,b]\). More precisely, there is a common outside path menu and two fixed returns through Q of opposite parity. Each of the two translates consists of physical cycle lengths, with one member of each parity for each outside price. To obtain density in each parity use the closer of the two translated prices with the required parity for each target. This gives the following quantitative reading without any parity assumption on successive outside gaps:
\[
       \max_{\sigma=0,1}\ \sup_{0\le x\le 2c/3}
          \min_{\substack{D\text{ cycle price in X}\\D\equiv\sigma\pmod2}}
                   |x-D|=o(c).                               \tag{2}
\]

Fix a longest cycle R and clean X **protecting all of R**, using the fan proof with the vertex set of R as the attachment set. Write \(X_0\) for the result. This preserves R, costs at most twice the old damage, and gives a fan to R in X from every remaining off-R vertex. We have \(|X_0|/c\to\infty\). Indeed let m count the vertices on one longest path in \(X_0\), so \(m\ge c\). Its damaged set Z has size \(o(m)\) and (T3) holds off Z by full H stars. With one path in the optimal packing, [the linked obstruction](linked_obstruction.md#claim) supplies along a subsequence a positive multiple of m disjoint interiors, each of diverging order. This is impossible on any subsequence with bounded \(|X_0|/c\). No claim that R itself is an optimal path packing is used.

By [the odd-cycle packing theorem, part 3](physical_three.md) applied to \(X_0\) with at most \(|Z|\) sites below degree three, there are \(\Omega(|X_0|)\) vertex-disjoint odd cycles of bounded length. The bounded one-defect alternative is excluded under the full finite comparisons. Choose one Q disjoint from R. There are three vertex-disjoint paths from Q to R in **X**. After deleting at most two vertices some site of Q remains and at least one arm of its original fan survives. Apply Menger and trim to last Q and first R visits.

Two of the three distinct R contacts have a separating arc of length at most \(c/3\). Use their two links and the other arc, of length at least \(2c/3\). This gives a path between distinct Q contacts, off Q internally. Drop its first and last edges. It remains a path of length at least \(2c/3-2\) between distinct vertices in one component of \(X-V(Q)\). Let b be their maximum terminal length there. The two dropped edges and either of the arcs on Q close **any** such passage, so \(b\le c\) and the deletion statement applies with \(C=Q,\ B=b\). These two returns have bounded prices of opposite parity. Thus a terminal price within \(o(c)\) of the target gives both parities of cycle price within \(o(c)\) of it. This proves (2).

The result gives an approximation in each parity, including around powers below \(2c/3\), with physical returns. It does not force equality at a prescribed integer. Its growing order and comparison hypotheses are essential to the argument. No new Lean certification.

[Physical controls](check_connected_returns.py) · [receipt](check_connected_returns.txt). Run **python -B check_connected_returns.py**. The tests check the two actual closures via a three-link reserve, tree-path parity including common targets, and sample the strict scale inequalities in [connected detour](connected_detour.md) with exact rational exponents. The finite reserve systems are constructed for the local argument. They need not avoid dyadics.
