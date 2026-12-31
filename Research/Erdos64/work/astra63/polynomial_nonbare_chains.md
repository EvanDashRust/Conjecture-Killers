# A polynomial bound for a chain of decorated links without price two

31 December 2026 UTC. This strengthens the [path bound](nonbare_path.md) when the two-edge passage is absent. The large-modulus input is [near-total service](large_gcd_service.md#data-and-conclusion). The small-modulus input is the [spacing-scale selection](polynomial_chain_prices.md#selection-at-the-spacing-scale). Interior joints need no spare incident edge.

## 1. Statement

Let \(R\ge4\) be an integer. Take slots in a linear chain with distinct joints, private interiors, each traversable between its poles. Each slot is the union of its simple terminal paths. All edges have unit physical length. No passage has length one or two. At each internal bivalent of a slot keep one private decoration to a single common site z outside the chain. It is a direct edge or a connected two-terminal graph full except for its two ends of positive degree, meeting the slot just at its base. All open decorations are disjoint, meeting the chain only at their own bases. No decorations at the chain joints are required. The order of a single slot with all its selected decorations, its poles and z is at most R.

Assume the decorated graph is simple and dyadic-free, and the one-defect order minimum \(N>R\). We need **no** order comparison on the entire chain. Require each slot to have an internal bivalent. This last requirement is automatic when each slot separately has a through menu whose lengths are congruent modulo some integer greater than two, by [the fixed-pair step](fixed_two_spare_step.md) on a nonbridge block or the path case.

Then the length of the chain in number of slots is at most \(C R^{90}\) with an absolute constant. The same follows if dyadic exclusion with the common apex is known only on contiguous lists of up to a sufficiently large fixed polynomial in R slots. Indeed take a list just above our bound.

## 2. No long run with large individual difference divisors

Suppose that on a contiguous segment the price differences within each slot are divisible by some integer \(g\ge2000\) which can depend on the slot. The singleton case is allowed. Take a maximizing terminal path in each slot, of length \(\ell\ge3\). By [large-gcd service](large_gcd_service.md) at all but at most \(100\ell/g\) internal positions we can assign a power arm to z, meeting the chosen passage only there. Its cost is at most R. The arms may be grouped in singleton or two-element sets so that different groups are private off z; the two arms of one group need not be simultaneously available. This input only uses comparisons on the individual decorated slot.

For a passage of length three the prices are constant because their maximum is three. Its two interior sites are themselves bivalent in the slot. Indeed a further incident edge lies on some terminal path, so supplies a detour between different sites of the selected path. The detour must have the same cost as its span. A detour at an internal site has span at most two. At one this duplicates an edge, at two it closes a square, and a chord would strictly shorten. Thus the two given decorations supply private power arms, without a paired conflict. The power in each decoration follows from a direct edge, a common neighbor or endpoint identification and the one-defect comparison.

Write m for the total selected length of the run and use ordinary integer coordinates. Take the first dyadic \(S>4R\). For an arm of power c at i place
\[
                             i+c,\qquad i-c+S.
\]
Between distinct groups equal signs coinciding give a forbidden doubling by a path segment, and different signs coinciding close to S. Each arm meets the full traversal only at its own interior site, and its group is confined to one slot. Within a group of two at different sites at most one image is lost, since the two images at a site sum to \(2i+S\). A length-three slot therefore supplies four images. At \(\ell\ge4\) the number supplied is at least
\[
                 \tfrac32(\ell-1-\ell/20)\ \ge\ 1.05\ell .
\]
All images lie between 0 and \(m+S\). Consequently \(m\le20(S+1)\le 200R\). In particular a list of more than \(200R\) slots cannot have this condition, regardless of its exact subruns. The argument uses only internal sites of each slot.


## 3. One movable arm and an exact small increase per block

Use \(B=10^8 R^2\). In the list measured at the summed **maximum** lengths, form successive blocks by closing whenever the length first reaches B. The length per whole block is between B and \(B+R\). Drop the possible last partial block. A slot is active in this calculation if its through menu has positive difference gcd \(g<2000\).

Let q count active slots in a whole block. By §2 the maximum length within this block is at most
\[
                            Rq+200R(q+1).
\]
Consequently \(q\ge 400000R\). In particular at least \(2R+1\) slots in it share one active gcd g. On the first use the [varying-slot power test](nonbare_path.md#what-a-varying-slot-must-offer). This gives a passage with an arm of power cost \(c\le R\) to z, missing the passage except at its base, with \(2^{\nu_2(g)}\mid2c\). It may start at a pole but cannot visit both poles. This test uses the internal bivalent and allows decorations with just one incidence at z. It and the auxiliary [armed-slot calculation](armed_slots.md) use comparisons **within one slot**, including its decorations.

On the next \(2R\) of those slots obtain two genuine total prices differing by g. For clarity this is the [primitive-sum calculation](small_gcd_chains.md#packets-of-small-gcd): subtract the individual minima and divide each set by g, giving sets containing zero with gcd one and diameters at most R. Sort by increasing diameter for the sumset argument. The first R sets together cover all residues modulo any \(d\le R\). Each added summand strictly increases a nonempty proper occupied set, since its differences generate the group. Their sumset has size at least \(R+1\) by ordinary addition. When adding any further set of diameter d, its endpoints alone increase the size by at least d, using the largest old member in each residue. Since the last R diameters contribute at least half the total, the sum contains consecutive integers. Unscale and restore the original slot order. This uses one choice per slot, on private through portions.

Choose the lower of these two totals, the designated passage in the earlier active slot, and maxima elsewhere. This is a common baseline, of length at least \(B-(2R+1)R\ge .99B\) in each whole block. It has one designated arm of cost c per block, and we may increase the block price by g on the stated later slots. The increase uses no portion preceding the arm station. This last order is needed even when an arm starts at a pole.

## 4. The spacing-scale argument with an absolute number of rounds

Let a be the number of whole blocks. If \(a=0\) the bound is immediate. Take alternate whole blocks, and within them a most frequent triple
\[
                           (g,\ c\bmod g,\ F\bmod g),
\]
where F is the integer position of the designated arm on the **already fixed** baseline. There are fewer than \(3\cdot10^9\) triples. The retained positions \(F_1<\cdots<F_n\) lie in a range of \(W\le2aB\) consecutive integers, have spacing at least \(b=B/2\), and satisfy
\[
                       n\ge a/(6\cdot10^9),\qquad
                             n\ge\beta W/b,\quad\beta=2^{-36}.
\]
The corresponding arm costs are \(c_i\). For \(i<j\) we have actual simple cycles of all lengths
\[
                   F_j-F_i+c_i+c_j+g[0,j-i].
\]
Use the indicated two private arms and the baseline between their bases, with the increases at retained blocks i through \(j-1\) independently optional. Only the two terminal arms are used. They cannot hit one another at a shared chain joint since an entire skipped block intervenes. The price-to-order argument uses no additional degree condition at an intermediate joint.

Here are the [spacing argument](polynomial_chain_prices.md#selection-at-the-spacing-scale) and its exponent. Translate \(F_1=0\), set \(y_i=F_i+(i-1)g/2\), and take a dyadic interval \([0,N_0)\) of length \(2W\le N_0<4W\). It contains every \(y_i\) since \(b\ge g\). Write \(s=41\) and choose a dyadic reciprocal
\[
                      \frac{\beta}{2048sb}<\lambda
                                  \le\frac{\beta}{1024sb}.
\]
Perform s rounds on disjoint dyadic intervals, starting with that initial one. In each current interval of length m choose a dyadic D in
\[
                    [2^{-2002}m,\ m/2],\qquad D\equiv2c_1\pmod g .
\]
The exponent period beyond the two-part threshold is at most g on the odd part. The desired residue recurs since \(2c_1\) is a power divisible by the two-part. All sizes required, including \(t=\lambda D\ge b\) in every round, hold if \(W>C' b^{42}\) for a sufficiently large absolute \(C'\). Indeed the new child length t is at least a fixed positive multiple of \(m/b\), and there are just 41 rounds.

Divide the interval into chunks of length \(2D\) and their children of length t. In each consecutive aligned subinterval of length \(D/4\) drop the last \(16t\) remaining positions or all if fewer. If two children separated by translation D in one chunk both retain positions \(y_i,y_j\), \(i<j\), then \(j-i\ge16t\) by the discard at i, and
\[
                  |D-(y_j-y_i+c_i+c_j)|\le t+2R
                             \le 3t<g(j-i)/2.
\]
The common residues give a price D in the preceding display of actual cycles, impossible. Thus at most half the child length is retained at each round by keeping just occupied children.

Across the s rounds fewer than half the n positions are dropped, since the cost is at most \(64s\lambda N_0\). But the remaining children have total length at most \(2^{-s}N_0\) and their individual retained capacity by spacing is at most twice length divided by b. This is less than \(n/2\). Therefore \(W=O(b^{42})\). Spacing also gives \(a=O(n)=O(1+W/b)\), so the initial maximum length is \(O(b^{42})\), in particular the slot count is \(O(R^{90})\). This proves §1.

[Checks](check_polynomial_nonbare_chains.py) and [receipt](check_polynomial_nonbare_chains.txt) test the local slack, increment supply and finite residue arithmetic. These are separate from the large-order statement.
