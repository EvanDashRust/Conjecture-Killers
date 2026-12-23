# Adjustable fans on a maximum packing of long even cycles

Let G be a finite simple dyadic-free graph. Among packings of mutually vertex-disjoint simple **even** cycles each of length ≥L, fix one maximizing total length m. Write q for the number of cycles, called rims, and A for their union. Thus q≤m/L.

Suppose fans have three distinct tips each on A. For each pair a fan supplies two simple ears with these tips, internally disjoint from **all** of A, with lengths p and p+2, p≥R. Different fans have disjoint supports including tips. Alternatives or different tip pairs of one fan need not be disjoint. Assume within each fan with all tips on a single rim that the largest p is at most K times the sum of the other two, for fixed K. No price comparison is required on a fan touching two or three rims.

Then for R sufficiently large the number of fans is

    O_K(m/L + m R^(−2/9) log^(14/3)(2R)).

In particular it is o(m) as L,R→∞ with no relative growth condition. This follows from [the single-path estimate](fan_scales.md) on single rims and [the adjustable projection bound](adjustable_projection.md) for short inter-rim passages.

## One rim per fan

For each rim C delete one of its edges uv, and delete all sites of the other rims. The remaining u,v path along C is longest in its parity between its ends in this graph. Indeed any longer same-parity path closed by uv would be a simple even cycle longer than C and missing all other rims, contradicting maximality. Every fan supported on C still has all its options, since each ear avoids all rim sites internally and has length at least two. Apply [the single-path estimate](fan_scales.md) and sum. The additive constants cost O(q), and no circular Helly argument is necessary.

## Fans meeting several rims

Choose just **one** inter-rim tip pair per such fan, arbitrarily, and call its shorter price p. There is no need to sort the three prices. Fix cyclic integer coordinates on each rim. Either arc between x and x' on a rim has parity x+x' modulo two, since the rim is even. Give a selected pair x,y the bit p+x+y modulo two.

### Prices below L

Group by dyadic D≤p<2D, restricting to p<L. On every rim cut the cyclic coordinate list into consecutive bins of D/128 sites, the last possibly shorter. There are O(m/D) bins because every rim has length ≥L>D.

A bin pair has at most two selected records. Otherwise two have the same bit. On each of the two rims omit the short within-bin gap between the two tips and keep the complementary arc. These two disjoint arcs and the two chosen ears make **one** simple cycle, regardless of tip orders, since both ears go between the two rims. Its parity is even by the bit agreement. The two omitted gaps together cost less than 2D, while the ears add at least 2D. This cycle is longer than the sum of the two old rims, so meets the threshold and improves the packing. This is impossible.

Keep one record per bin pair, losing at most a factor two. Apply [the adjustable projection bound](adjustable_projection.md) to the resulting simple bin graph with price bound 2D. It gives O((m/D) D^(7/9) log^(14/3)(2D)) original records at this scale. Summing over dyadic D≥R/2 gives the second term of the bound.

### Prices at least L

Use the multigraph on rims, one edge per selected pair in this price class. Give the rims independent fair bits. Keep an edge just when its bit is the sum modulo two of the rim bits at its ends. Since there are no loops some choice keeps at least half the edges.

Delete at most q edges from the retained graph to get even degrees everywhere. In each component use a spanning tree and process it from the leaves up, deleting the parent edge at a vertex exactly if the current degree there is odd. The remaining root has even degree by parity. Parallel edges cause no difficulty.

At each touched rim list the surviving tips cyclically and pair them by one of the two alternating sets of consecutive arcs. Use the set with larger total length, at least half the rim. For two tips this just chooses a longer arc. Take the selected arcs and the shorter ear of each surviving edge. All used sites have degree two, arcs are vertex-disjoint on each rim, and all ear interiors are private off the rims. Thus the union is a packing of simple cycles. Each cycle uses at least one surviving ear and consequently has length ≥L. Each cycle is even separately. Its arc parities sum to the sum of its tip coordinates, so its total parity is the sum of its selected edge bits. Each visited rim occurs with even incidence multiplicity **on that cycle**, because its turns pair up the visits, so the rim bits cancel.

If the touched rims had total length M and h edges survived, replacing those rims by these cycles gives at least M/2+hL length there. Maximality implies h≤M/(2L)≤m/(2L). The original class therefore had at most 2(h+q)≤3m/L members. This step needs no adjustability and no upper price bound.
