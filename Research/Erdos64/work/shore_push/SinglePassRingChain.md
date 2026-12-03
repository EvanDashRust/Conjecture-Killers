# Both mates on one passage through a chain of βγ rings

Use two distinct marked factor rings U,V as in `UnboundedRingExcursions.md`. Both t sites and the two sockets of one true X-mate end belong to U. The two sockets of the other end belong to V, which has no t. Fix **any one** of the four socket choices g∈U, h∈V. The real f path and the real X-mate connection between the selected midpoints have physical length three each. All ordinary projected edges have physical length two.

Suppose the quotient contains a simple ring sequence U,T₁,…,T_N,V. On each T_i the α sites are partitioned into L_i and R_i according to whether the link goes to the preceding or following ring. Assume these exhaust T_i, both sides have at least four sites, and L_i is not a full parity class in the cyclic order on T_i. The latter follows, for example, if its two group counts differ by at most two, since each neutral ring alternates A,B. Edges elsewhere in the graph are immaterial. Put h_i=|T_i|, let H be the largest h_i, and set r=H/2. All h_i are even and at least eight.

There is a physical power-of-two cycle through both true mates at the fixed sockets whenever

    N ≥ 2r+2   and   2N ≥ 3r(H−2) + 20 + 2(|U|+|V|).

Here rim sizes count projected branch vertices. The theorem allows arbitrary bijections along each interface. In particular it rules out sufficiently long chains when their widths and the sizes of both end rings are bounded. If all interfaces have at most w α links, then H≤2w.

## Selecting and varying the passage

Use one α link at each interface and one of the two ring arcs between the selected feet. At U, the two t sites and the chosen α exit and socket midpoint are distinct (a t has no α link). There are two disjoint ring arcs connecting the set of t sites to the set consisting of the exit and the midpoint: among the two alternating matchings of four circularly ordered sites, at least one pairs different sets in both pairs. At V, join the α entrance to the socket midpoint using either rim arc. These choices and the mate connections make one simple physical cycle. At V the two physical alternatives both have odd length and sum to 2|V|. Since V has no t its β links match all its vertices, so |V| is even. Its two arcs have opposite residues 1 and 3 modulo four. All complete mate cycles are even, since the two midpoint legs are odd, all other ordinary paths are even, and the mate links contribute six. Thus one fixed V-arc makes the full cycle a multiple of four. It may pass the other, unused socket midpoint on V; that site is distinct from the mate ends.

The two choices at T_i have physical lengths 2s_i and 2(h_i−s_i), where 1≤s_i≤h_i/2 is the shorter projected distance. The physical midpoint is h_i, the half-width is w_i=h_i−2s_i, and the length switch is 4d_i with d_i=h_i/2−s_i. In particular rerouting inside neutral rings preserves the chosen residue modulo four. Although adjacent rings share interface choices, the arc switches become independent after all the α links have been fixed.

On either parity class I of indices, the two incidences at its rings can be prescribed independently because these rings share no interfaces. Choose I maximizing Σ_(i∈I)(h_i−4). Reserve r indices of I. On each reserved ring choose s_i=h_i/2−1, giving d_i=1. To see that this is always possible, put L=L_i⊂Z/h_i. A displacement j has no L-to-R pair exactly if L+j=L. Its stabilizer therefore consists of the multiples of some divisor s of h_i. The period s is neither one nor two, since both sides are nonempty and L is not one entire parity class. As gcd(h_i,h_i/2−1)≤2, the required displacement is not in the stabilizer.

On every other selected ring choose adjacent L and R sites, giving w_i=h_i−2. There are at least two distinct possible L feet of such an adjacent pair: if L is a single run its two ends differ, and otherwise one may use distinct runs. Process I from left to right. If the preceding unselected ring already has its entry fixed, at most one candidate L foot on the next selected ring corresponds across the α matching to its antipode. On a nonreserved selected ring avoid that candidate. This ensures w_i≥2 at each intervening unselected ring except possibly just before reserved rings. Also allow loss at the at most two end indices outside I. Complete any still unchosen boundary link arbitrarily. The two marked end constructions work for every such choice.

## Covering an integer interval

The total physical midpoint of the varying lengths is M=Σh_i+E, where E≤2N+8+2(|U|+|V|). This counts N+1 ordinary α links, the two three-edge mate connections and the selected disjoint end arcs. Their total half-width W satisfies

    W ≥ 2N + Σ_(i∈I)(h_i−4) − r(H−4) − 2(r+2)
      ≥ (Σh_i)/2 − r(H−2) − 4.

Every multiple of four between M−W and M+W is attained. In units of four, the r reserved increments give all sums from zero to r. Every remaining d_i is at most H/2−1, so adding each further choice 0 or d_i preserves a gap-free integer interval and extends its upper endpoint by d_i.

Since h_i≥8, the stated bound gives

    3W−M ≥ (Σh_i)/2 − 2N − 3r(H−2) − 20 − 2(|U|+|V|) ≥ 0.

Consequently M+W≥2(M−W). A positive interval whose endpoints are multiples of four with this ratio contains a power of two at least four. The proof constructs it with the specified mate contacts and one α link per interface. The hypotheses do not bound a general reciprocal shore's ring sizes or require its α quotient to be a chain.
