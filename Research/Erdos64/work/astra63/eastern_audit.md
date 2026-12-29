# Independent audit of the Eastern 28/15 comparison

29 December 2026 UTC. This audit concerns the [Eastern branch at fb78a85](https://github.com/EvanDashRust/Conjecture-Killers/tree/fb78a85e9135fe1edbc5f3e470981d93cf4874cb/Research/Erdos64/work/eastern_front). I found no failure in the final comparison, its two finite single-owner classifications or the projection interfaces examined here. This is a written audit and a new finite implementation. It does not certify every historical dependency in Lean.

## Which minimum is used

In [Density](https://github.com/EvanDashRust/Conjecture-Killers/blob/fb78a85e/Research/Erdos64/work/eastern_front/unification/Density.md) the graph minimizes order \(n\), then edges \(e\), among unrestricted minimum-degree-three dyadic-free graphs. The cubic case is immediate. In the other case its high set is independent by edge deletion, every cubic vertex has a cubic neighbor by vertex deletion, and \(4h\le2(n-h)\). The projection terminal count is at most \(h\).

For each projection state only one dyadic multiplier \(D\) is used. Every active edge has a genuine \(D\)-edge realization or two consecutive edges in one real star have a genuine \(2D\)-edge turn. Different interior regions are disjoint. In a simple circuit the real star's center either remains a single join or is dropped in its turn and can then appear internally at most once. Parallel edges from separate regions are forbidden by the \(2D\) test. The binary degree polynomial rules out nonempty states with every active degree at least three except possibly one. A leaf at the exceptional terminal can be removed, leaving at most one bivalent. Two copies with that bivalent identified have order at most \(2h-1<n\) and simple cycles confined to one copy. This checks the projection argument using the actual unrestricted minimum.

The opened logical graph instead has two marker stars, may have nonunit slots, and comes from minimizing a failed terminal-menu condition. Even a dyadic logical circuit need not realize a dyadic physical price. For instance, on an abstract sixteen-cycle fifteen unit prices and a single interval \([4,9]\) give \([19,24]\), missing every power. This is only an interval test. [Pinned density](pinned_density.md) supplies a separate logical conclusion without using \(15e\le28n\) there.

## Arithmetic and simultaneous choices

Use \(p\) for the number of cubic components, \(a\) for the number of cubic vertices without a high neighbor, \(s\) for the remaining cubic order and \(\rho\) for cubic cycle rank. Let \(P=\sum_i(K_i+u_i)\). With the notation of [FullDuals](https://github.com/EvanDashRust/Conjecture-Killers/blob/fb78a85e/Research/Erdos64/work/eastern_front/unification/FullDuals.md), an independent elimination starts from
\[
 2n-e=2h-p+\rho,\qquad a=2h-x-2p+2\rho,\qquad
 s=3P+2a-\sum k_i+\sum r_i,\quad P=2h-y.
\]
Thus
\[
 28n-15e=4h-3p+3\rho+6(x+y)+2\sum(k_i-r_i).
\]
Using \(\sum C_i=2(h-p)+x+y-U-F-B\), \(\sum(1+w_i)=p\), and \(E_x+E_y=x+y-\sum\delta_i\) recovers FullDuals (1) exactly.

For the three distinct savings one spends one copy of \(B\), one copy of \(E_x+E_y\) and three copies of \(E_y\), leaving \(3E_x+B+2U+2F+3\rho\) before local corrections. The constants saved are \(2\varepsilon\), \(4\varepsilon+j\), and \(6\varepsilon+3j\). This yields \(12\varepsilon+4j\). The two tests concerning double blockers can make separate physical choices because they bound the same fixed numerical slack. At a site with two high neighbors, the second missing terminal can be charged to the loss at length four when only one edge was lost at length two. When a double is deleted only at length four, that site may instead need the explicit \(\min(p_i,\beta_i)\) allowance. Dropping it would leave the accounting incomplete.

For the random selection, the maximum number of previously tested neighbors of a special owner is three. The union bound gives \(q\ge29/80\), so the fresh acceptance probability \(1/(6q)\) is legal. No special owner touches a clean single outside the four named classes. The suppliers there remain independent at the stated bounds. A chosen exterior contact into a mixed single or double leaves at most one outgoing arc, hence its deletion probability is at most \(1/6\). Ordinary suppliers contribute at least \(1/3\) each to the expected saving, even allowing repeated directed arcs. The special contributions are exactly \(1/3\). This check does not assert independence among special owners.

The charge-one link on a remainder-two path with both owner ends uses omitted sites and the deleted owner. The other two terminals are distinct by square exclusion. At the charge-one remainder-three split, the remainder-one path can retain its dual end, and the remainder-two companion permits single-site protection. In the uncharged acyclic split, the one-site designations on the second component use either a retiling away from two forbidden triple ends or one unused zero-layer offer with its original arm. In the largest residual case \(C=1,X=6\), equality in the path exposure count leaves the final marked run of length \(2\bmod 3\). The last hole is a middle in the tiling beginning at the initial dual. It is compatible with the simultaneous one-site protection on the second component.

These checks use the prior packet definitions, clean and mixed local inequalities, the earlier double-deletion comparison and the negative-single catalogues referenced by the Eastern proof. I did not re-formalize those inputs. Keeping physical labels for one comparison does not make them available after deletion in the same comparison.

## Independent finite checks

The [Python audit](check_eastern_audit.py) uses no code from the Eastern programs. For the two-dual calculation it tries disjoint straight eight-edge passages and three-site legs in all orders. It generates the full set of feasible seven-interior-vertex paths by graph search. For each prospective binary gain it tests whether the moment vector of the empty state is in the binary span of those of nonempty states arising from disjoint paths. This is exactly the parity certificate criterion. A separate star search uses the actual paths in each proposed interval. This rebuilt the four source words and needed 19 residual stars. The Eastern list uses 20 because its order-four test tries only two sufficient patterns. The more general test is allowed here as an additional gain over the original price, exactly as for the class \(Z_8\).

For [RandomLoss](https://github.com/EvanDashRust/Conjecture-Killers/blob/fb78a85e/Research/Erdos64/work/eastern_front/unification/RandomLoss.md) the program enumerates marks by maintaining the earliest possible completion of disjoint windows. It then assigns owner positions from right to left and prunes only using forced free sites. A family of direct and leg windows is tested by all permitted length orders. The final calculation uses exact integer probabilities and rational comparisons on the partitions of suppliers. The zero-remainder cases are all tested by binary exclusion, without requiring independent probabilities. The resulting 2,874 words and both price columns agreed **row for row** with the compiled C++ output. The 79 exclusions include all eight cases of zero remainder. The other 2,795 pass the expected-loss test.

The original programs for Density, RandomLoss, FullDuals, the two descent checks, both incidence checks, real stars and active owners were also replayed with the archived output matching after line-ending normalization. The C++ checker was compiled as C++20. No complete historical Lean replay is claimed.

Run `python -B check_eastern_audit.py` for the independent computation. To reproduce the last comparison line of [the receipt](check_eastern_audit.txt), also pass `--masks FILE`, where FILE is stdout of the compiled Eastern `unification/check_random_masks.cpp`. No graph census or unrestricted resolution follows from these local computations.
