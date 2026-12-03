# Matching contractions, physical chords, and common periods

Let J be a finite simple matching-covered bipartite graph with parts X,Y. For a perfect matching M, contract its matched pairs and orient every remaining edge from its X endpoint's pair to its Y endpoint's pair. The resulting digraph D is strongly connected. A directed simple cycle of length l corresponds to a physical M-alternating cycle of length 2l. Write p(M) for the directed period, the greatest common divisor of these lengths l. Assume that J has a cycle.

## Aperiodicity of a cubic graph

A period p gives a map φ from the pair sites to the integers modulo p with φ(j)=φ(i)+1 on every directed arc i→j. Give physical vertices x_i and y_i values φ(i) and φ(i)−1. Every nonmatching physical edge now has equal endpoint values, while each matching edge has a difference of one. Consequently p=1 whenever the ends of some matching edge are connected by any path avoiding matching edges.

Roland Häggkvist proves that every edge of a cubic bipartite graph outside two-edge cuts is a chord of a cycle in some 2-factor, and that every cubic bipartite graph has some 2-factor with a chord. Taking the complementary matching gives p=1, with any prescribed eligible matching edge as witness. The two-edge-cut exception is required in the prescribed-edge assertion. The cycle containing the chord's ends is a single component of the 2-factor. [Häggkvist, 2009](https://doi.org/10.1016/j.endm.2009.07.032). [Diwan, 2021, p. 1](https://arxiv.org/pdf/2110.12584#page=1).

Independently there is an elementary local switch. In cubic J, take a longest directed simple path in D. The last vertex u has two distinct outneighbors on the path. Its arc to the earlier gives a cycle C of length a, and its arc to the later gives a subcycle E of length b. In the physical alternating cycles the intersection is precisely a path with 2b−1 edges: the b matched pairs of E and its b−1 edges following C. Their symmetric difference is a simple cycle of length 2(a−b+1). The perfect matchings M, M switched along C, and M switched along E therefore have periods dividing respectively

    gcd(a,b),    gcd(a,a−b+1),    gcd(b,a−b+1).

These three integers are pairwise coprime. In the cubic case every period divides the number of pairs, since D is 2-in/2-out regular and each consecutive pair of periodic classes has equal size. This switching argument alone gives an aperiodic matching when the class size has at most two distinct prime factors. The same three-matching conclusion holds in a subcubic J whenever a physical directed cycle and its directed chord can be found.

## What carries across a physical completion

Consider first an elementary bipartite pole with only two opposite-color sockets u,v. Suppose the simple cubic completion J+uv has an eligible original edge e incident to u. Prescribe e as the 2-factor chord. Its complementary matching uses e, hence avoids uv and restricts to a genuine perfect matching in J. At least one of the two arcs joining the endpoints of e on the factor cycle avoids the single added edge. The preceding physical path criterion proves p=1 in J.

A related local transfer applies in a graph with any number of sockets. Suppose a connected cyclic socket-free shore A has exactly three distinct boundary sites in the same part, and capping them with one hub makes a cubic bipartite graph. For any eligible real edge e of that cap, pick a chorded 2-factor. Its complementary matching uses one prescribed cap site. The original elementary graph has a matching through that site's boundary edge, and every matching uses exactly one such edge by the bipartite class imbalance in A. Combining its exterior with the cap matching through the chosen site extends the cap solution to J. One chord arc avoids the cap hub, giving an actual physical path and p=1. The least six-port setting excludes such a socket-free cyclic shore by the deficiency bound. For six arbitrary added socket bonds, a cubic witness supplies neither an internal perfect matching nor an untouched physical arc automatically.

## An exact identity for general elementary bipartite graphs

One always has

    gcd over M of p(M) = (gcd of lengths of all physical simple cycles of J)/2.

For two perfect matchings M,N put d(M,N)=|M△N|/2. For a fixed M, the gcd of these distances over all N is exactly p(M): a symmetric difference splits into alternating circuits, and any one directed cycle can be switched individually. Let k be the gcd over all M. All matching distances are multiples of k. On edge-indicator vectors the polarization identity is

    ⟨1_M−1_N,1_P−1_Q⟩ = d(M,Q)+d(N,P)−d(M,P)−d(N,Q).

Every matching difference has squared norm divisible by 2k, and any two such differences have dot product divisible by k. Therefore every integral combination has squared norm divisible by 2k.

The matching differences span the whole integral circulation lattice, orienting all physical edges consistently from X to Y. Contracting a fixed matching gives a bijection of this lattice with the signed integral circulations of D: the value on each missing matching edge is recovered by flow balance. Strong connectivity supplies a strictly positive integral circulation, by summing one directed cycle through each arc. Add a large multiple of it to a signed circulation and decompose both nonnegative vectors into directed simple cycles. Each is a perfect-matching difference in the physical graph. In particular the signed ±1 vector of every physical simple cycle has squared norm equal to its length, hence divisible by 2k. The reverse divisibility follows from the physical lifts of all directed cycles.

For the twelve-socket ordinary graph of the minimum reciprocal pole, this common gcd is exactly one. Distinct cycle circulations meeting exactly in a series class have dot product equal up to sign to the size of that class. Such a pair exists by cosimplifying the cycle matroid and taking two edge-disjoint alternative paths between the ends of its representative edge; the signed orientations agree along the entire class up to overall reversal. Therefore k divides every physical series class size. After suppressing the twelve degree-two sites, a bridgeless cubic kernel with v cubic vertices has at least v+1 series classes by the two-edge-cut decomposition in the modular audit. The whole physical graph has only 3v/2+12 edges, so k≥2 would give v≤20. The actual graph has at least 110 vertices. This argument fixes the common gcd and permits different nontrivial primes for different matchings.

## Limits of passing from all matchings to one

The elementary theta graph with three length-five arms has exactly twelve degree-two sockets, equally split by color, and every perfect matching has period five.

For arbitrarily complicated examples, start from any connected simple cubic bipartite base. Give each of its finitely many perfect matchings M a distinct odd prime q_M. Subdivide each edge e to a positive odd length w_e with w_e congruent to +1 modulo q_M for e in M and −1 otherwise. These simultaneous congruences are consistent by the Chinese remainder theorem. Odd subdivision preserves the bijection of perfect matchings and their alternating cycles. Each M-alternating physical cycle then has length divisible by 2q_M.

It even suffices to change edges off one spanning tree. Give an oriented edge from X to Y the sign +1 in M and −1 outside M. Integrate these signed unit values on the tree as vertex potentials modulo q_M. For each other edge choose its signed w_e to equal that edge's potential difference modulo q_M. An alternating circuit has constant product of its traversal sign and matching sign, so the signed potential identity again forces its physical length to vanish modulo q_M. The final paths can be long despite the prescribed cubic base having high connectivity.
