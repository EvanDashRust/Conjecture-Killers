# Local charging on an extremal perimeter and the density of genuine aligned rungs

Work in a finite simple graph. A packing of disjoint cycles of length at least L maximizes their total order. A return is an actual simple path between different sites of the packing, with interior outside its union. In a family of returns every tip is distinct and different interiors are disjoint. Prices count physical edges. Different choices for an individual return can be made before applying the argument, provided privacy holds. There is no degree restriction.

## Preserving every exterior gap at once

On any number of the perimeters select pairwise vertex-disjoint subpaths called bins, allowing a single site. Their widths count edges. Use returns whose two tips lie in the selected bins and whose prices are at least L. Form the multigraph on bins with these returns as edges; a loop uses two distinct sites of one bin. For every even edge set F in this multigraph,

    sum of prices in F ≤ sum of the widths of the bins used by F.             (1)

To see this, on each touched perimeter put its selected tips in cyclic order. An occupied bin contains an even number of tips. Use the alternating set of disjoint arcs between consecutive tips that contains the incoming gap to the first tip of an occupied bin. It also contains the outgoing gap from its last tip, and the same is true at every occupied bin around the perimeter: an even number of tips intervenes. With only one occupied bin this includes the wraparound gap. Omitted arcs lie wholly inside single bins and have total length at most their aggregate widths. This argument uses the cyclic order of the physical sites and works if different bins are consecutive on a rim or cover the rim. Join the chosen arcs to all transits in F. Their union has degree two everywhere it is used and consists of simple, vertex-disjoint cycles. Every new cycle contains a return and has length at least L. Replacing the touched perimeters and keeping the untouched ones proves (1). In particular this proof does not require the auxiliary cycles to merge.

In the whole graph of these long returns, every nonbridge edge, including a loop, belongs to a uniformly chosen binary even edge set with probability one half (toggle one cycle through it). Thus the sum of all nonbridge prices is at most twice the total bin width. One can localize to any designated subset of bins and returns. For links all within a single bin, take them all in (1), so there is no factor two. For two bins having k links between them, with total width w, the sum of those prices is at most w for k even. For k odd and k≥3 omit the cheapest link to get a bound kw/(k−1). One isolated link is an exception of uncontrolled price. This localization uses only physical intervals, independent of the sizes of the complete perimeters.

## Consequence for physical even-power rungs

Take two vertex-disjoint unit-edge stretches, with sites x_0,...,x_(n−1) and y_0,...,y_(n−1), lying on extremal perimeters, possibly the same perimeter. A served index i has a private return from x_i to y_i with some price 2c_i, where c_i is a power of two including 1. In a dyadic-free graph the number r of served indices satisfies

    r ≤ n/2 + O(L + sqrt(n)),

with an absolute constant, on **every** such window. Neither a bound on the orders of the interiors nor comparability between n and the rim length is needed. The same calculation applies in reverse rail order by indexing the second stretch backwards.

Indeed the rail subpaths and returns at i<j make a simple cycle of length 2(j−i+c_i+c_j). Thus the [two-image power count](power_columns.md) gives 2r ≤ n+2K−2+2r_(>K)+r_K for each power K. Choose K≥max(1,L/2,sqrt(n)) as the smallest such power. The returns with c_i≥K have prices ≥L. If there are h≥2, keep the largest even number of them: the two bins have total width 2(n−1), so 2K(h−1)≤2(n−1). Consequently r≤n/2+K+(n−1)/K, which also holds for h≤1. This is the asserted bound. In particular complete aligned service has length O(L). The inequality remains useful when the packing threshold grows sublinearly in n.

**Ordinary two-foot pieces supply these prices.** Suppose the ambient H attains the [one-defect minimum](terminal_comparison.md). A connected piece, otherwise disjoint from the perimeters and the other pieces, has nonempty interior of degree at least three *within the piece* and two feet on the stretches; both feet have an incidence with the interior. Exclude a direct foot-to-foot edge from the piece. If the feet have a common neighbor, use price two. Otherwise identify the feet, which have disjoint nonempty neighborhoods. The simple quotient is smaller than H, has minimum degree at least two and at most one bivalent (the merger). Its forced dyadic must open through opposite feet, since H itself is dyadic-free. This is a real even-power crossing before the identification. It is unnecessary to compare the orders of different pieces or to bound either foot degree.

Consequently a purported generic extraction of nearly full *aligned* true two-foot components off extremal perimeters would contradict dyadic-freeness, at any fixed packing threshold. The [modular ladder controls](nested_unit_switches.md) do not supply the full interior degrees. For nonuniform matching orders the two-image argument in this form no longer applies. Scattered disjoint adjustable patches need not have full two-foot interiors.

## Small numbers of spacing errors

On two stretches matched in monotone order let r tips on each rail occur in increasing coordinates. Let E be the total skipped unit steps in the gaps on both rails, the sum over successive pairs of the two gaps minus two. For fixed L, if E=o(r) then r stays bounded along any purported growing example with every matched pair served as above: split at a gap with either width greater than one, giving at most E+1 consecutive runs with total order r. Sum the window estimate over these runs and use Cauchy–Schwarz. It gives

    r/2 ≤ O(L(E+1) + sqrt(r(E+1))).

Thus, quantitatively, growing complete monotone service needs at least order r/(L+1) skipped steps. This deduction refers to the actual two-rail gap costs; it does not assume that a monotone subsequence of an arbitrary permutation has nearly unit gaps.

These are written extremal and integer arguments. Run `python bin_pairing_replay.py` for a finite test of (1)'s physical rerouting. It tests the routing and its price accounting directly, without imposing Erdős #64 or assuming extremality in the test graphs.

