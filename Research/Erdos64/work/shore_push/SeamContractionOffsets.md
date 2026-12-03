# Three offsets at the same physical two-edge cut

In a globally least counterexample consider a two-edge cut ac,bd with
distinct terminals a,b on the connected shore P and c,d on the other
connected shore Q. Put S=S(P)+S(Q), using genuine simple terminal
paths. Then both S and S+1 contain powers of two at least four, while
S+2 avoids all such powers. This holds even if one pair of terminals
is adjacent and at arbitrary original degrees.

If both pairs are adjacent, the two seam edges and the two terminal
edges already make a physical square. Otherwise contract just ac, or
both ac and bd. With one contraction there are no repeated edges: the
other seam edge has disjoint ends. With both contractions the sole
possible parallel pair would be the two old terminal edges, just
excluded. Remove the contracted edges themselves. All unmerged sites
keep their degrees and every merged site has degree at least four.
The two smaller comparison graphs thus each have a dyadic by global
leastness. A cycle staying on one original side would be physical and
is impossible. With one fusion any remaining simple cycle must use bd
and our merged site exactly once; with both it must visit both fused
sites and use one route of each shore. This supplies the two stated
offsets. Conversely any sum in S+2 gives one actual cycle using exactly
the original seam edges. In particular a witness p+q=D in S cannot
have p−2 in S(P), q−2 in S(Q), or *both* p−1 in S(P), q−1 in S(Q).
For a witness p+q=D−1 neither side may shorten its own route by one.
The two forced powers need not coincide.

For a different way in which the order comparison constrains actual
cycles through the individual ports see `SeamLocalCycles.md`, covering
the stated nonadjacent-terminal cases and both positions of a smaller
shore. These deductions do not require a universal cubic reduction.
