# Partial matching on two routes with excess length

Let P,Q be internally vertex-disjoint simple s–t paths in a finite simple square-free graph H. Write d=dist_H(s,t)≥2 and |P|=d+e_P, |Q|=d+e_Q. Suppose m mutually private physical paths join distinct internal sites of P to distinct internal sites of Q, their interiors avoiding both rails and s,t. Write b for the maximum simple terminal path length. Set E=e_P+e_Q. Suppose that b≤2d.

On each rail retain the first visit to every physical distance level 1,…,d−1 from s, and the actual endpoints s,t. These visits occur in increasing order since each physical edge changes the level by at most one. Treat the subpaths joining consecutive retained sites as virtual unit edges. Each of the two virtual rails has length d. Precisely e_P and e_Q original interior sites are omitted by this operation. Hence the number of virtual rail edges representing more than one physical edge is at most E. Keep every cross-rung both of whose ends survive. Write m' for their number, so m'≥m−E, and U'=d−1−m'.

Then

    d ≤ 49U' + 12E + 14.

For P geodesic and Q of length d+e, if U_P=d−1−m is the number of sites of P initially lacking a cross-rung, this implies d≤49U_P+61e+14. More generally for the two arbitrary routes one has U'≤d−1−m+E. A large relative excess of route length can make the estimate vacuous.

Indeed each original physical rung length is at least the absolute difference of its ends' retained levels. One may linearly interpolate this potential along the rung, so each virtual rail is geodesic in the measured two-rail construction. Simple virtual paths expand to physical simple paths, with at least their virtual length, because the suppressed rail pieces are disjoint apart from intended ends and rung interiors are private. All descending-run, signed-displacement, and interval-splicing inequalities in [PartialGeodesicMatching.md](PartialGeodesicMatching.md) apply. The only steps there requiring square-freeness are the size-two block bonus and the bonus for a disjoint consecutive pair of singleton ranks. Both assert that when the intervening rank gaps are unit on both rails, the two involved rungs cannot both be unit. This remains true unless the particular unit virtual rail step on at least one rail expands physically. The charged rank gaps in that proof are disjoint on each rail. Consequently at most E extra nominal bonuses can fail, in addition to the existing bound 2U' for holes in rank gaps.

With Λ the sum of nominal nonsingleton margins and paired singleton bonuses, the signed singleton mismatches cost at most U', exactly as for the two equal-coordinate virtual rails. Thus b≥2d−1+Λ−4U'−E. Narrowness gives Λ≤4U'+E+1. The same purely rank-based count m'≤12Λ+1 now gives d=m'+U'+1≤49U'+12E+14. The empty matching is also covered. No assumption that the physically longer routes themselves are geodesic is being made. This is a written corollary, with the graph-level input bounded as in its cited proof.
