# The distinct-high-site alternative at the unrestricted minimum

Assume [the anchored application](anchored_application.md) and its written inputs with their effective comparison cutoffs. Its last estimate extends to **an unrestricted minimum m itself**, with a constant loss. The only relation between the two minima used here is \(N\le m\le2N-1\) from [the one-defect equivalence](terminal_comparison.md#exact-reduction). The counting convention for rank-r bodies uses ambient cubicity, so passing to an arbitrary smaller one-defect witness and reporting its own packing would not suffice.

## Padding to hit all large sides at small vertex boundary

In a finite graph G on n sites and for a real \(t>0\), we want to hit every connected set of order at least t with at most j outside neighbors. For fixed j and \(n/t\) there is a bounded-size hitting set independent of degrees. Here is an elementary construction.

In a spanning forest choose at most \(n/k\) sites whose removal leaves components of size strictly less than k. In each rooted tree choose a deepest node with remaining subtree of size at least k, retain that node and discard its whole current subtree. Its surviving child components have fewer than k vertices apiece. Iterate toward the root. Charge each selected node to the at least k sites just discarded, without repetition.

At \(j=0\) use one site per connected component of order at least t. For positive j take the forest selection at \(k=t/j\), ignoring components originally smaller than t. Suppose a target U misses the selected sites. If it is the whole connected component of G it already has a selected site. Otherwise each component of the forest induced on U has an edge to a vertex of \(\partial_G U\). If those neighbors all escaped the selection, U would be covered by at most j selection-clear forest components, each of size strictly less than \(t/j\), impossible. Thus some selected x belongs to \(\partial_G U\). Apply the construction recursively in \(G-x\) for each selected x, with the same t and with \(j-1\). The remaining target U is still connected and its external neighborhood has dropped by one. This proves the claim.

At \(j=2,\ t=n/8\) the bound is
\[
                       16[1+8(1+8)]=1168 .
\]

A [finite control](check_anchor_padding.py) with [receipt](check_anchor_padding.txt) enumerates targets independently by removing each possible separator. It tests all labelled graphs of orders one through six at \(t=n/2\) and 36 larger controls at \(t=n/8\). Counts include repeated occurrences of the same target at different separators. Run with Python 3.10 or later with assertions enabled. The hitting statement above is proved for all orders independently of these samples.

## The 2-connected case

Let H be a 2-connected unrestricted minimum of order m with k high sites and maximum packing count \(u_r\) as in [the statement at N](anchored_application.md), measured in H itself. Work above the fixed-order thresholds and at \(m>16\), absorbing lower orders in the final coefficient. In that proof put all high sites, all sites of a maximal packing, the additional hitting set of at most 1168 sites above and optional padding to at least three into Z. Thus
\[
                         z=|Z|\le k+1171+b u_r,
\]
where b is the same order bound for the chosen rank.

The maximal nonempty U avoiding Z and behind at most two exterior vertices satisfy the same uncrossing argument. Each has exactly two exterior labels and every component sees both. At three components both labels in the graph on U with all its exterior incidences would have degree at least three. This is a proper physical subgraph of minimum degree at least three, impossible at m. Thus there are at most two components. Each has order below \(m/8\) by the padding, so \(|U|<m/4\).

Consequently the temporary one-defect comparison consisting of U with both exterior labels, pruning a possible leaf, is licensed. Its order is at most \(|U|+2\) and doubling would use at most \(2(|U|+2)-1<m\). In particular neither label may have three incidences into U. The later identification of the two labels at one connected component uses still fewer sites, so a forced cycle opens to a genuine power-price passage as in the proof at N. These were the comparisons that need an order argument beyond simply requiring m large at fixed rank.

All other comparisons used for the rank recursion, the string menus, the skeleton coefficient and the final ball test have bounded orders depending just on the prescribed parameters. When the one-defect threshold is h take \(m>2h-1\), so \(N>h\). Their use in a physical block does not require that H attain N. In particular the port-marker recurrence uses no dyadic-freeness of a virtual cap. Every fixed-price projection on fewer than m labels is 2-degenerate directly by unrestricted minimality. If the full anchor-plus-boundary set has size m, the anchor-fraction bound needs no projection. The flag projection on Z only occurs for a nonempty family with an interior vertex outside Z.

The rest of the finite certificate argument now gives the same \(\delta>0\) and
\[
                 m\le z/\delta\le (k+1171+b u_r)/\delta .
\]
The padding also works if additional forbidden sites are charged in Z.

## An unrestricted minimum with a cutvertex

Let x be a cutvertex and enlarge each component of \(H-x\) by x if it has two or more contacts there, otherwise use the component alone. Each graph so obtained has minimum degree at least two with at most one bivalent and has order at least N. Thus for l components,
\[
                          l N\le m-1+l\le 2N-2+l.
\]
Since \(N>1\) this forces \(l=2\) and equality throughout, with x retained on both sides. Both sides have order N and have x as their unique bivalent. A higher degree there would give a smaller unrestricted obstruction. Each side is 2-connected by the usual one-defect cut proof. The degree of x in H is four.

Apply the anchored comparison at N on each side. The proof needs order minimality, not edge tie-breaking here. In detail, put the possible defect and all high sites in Z, use order for the smaller two-label tests and for proper fixed-price projections, and the global fixed-order exclusions for all rank and string tests. The two-port subtrees themselves are physical cubic-except-two-port graphs, for which the rank recursion only used those fixed comparisons. No tie-dependent classification of the no-defect branch enters. Alternatively use the preceding uniform 2-connected argument on each side with its bivalent included in Z and the one-defect order comparison directly.

Every selected side body avoids x by its required ambient cubicity there. Its vertices are therefore cubic in H itself. The two resulting packings are disjoint, so their counts sum to at most \(u_r\). The high-site counts sum to \(k-1\). Summing the two bounds gives \(m\le F'_r(1+k+u_r)\) for a computable coefficient, including the earlier small-order alternatives.

This is still an alternative with distinct high sites and arbitrarily prescribed fixed rank. It does not bound their number or force an unrestricted contradiction.
