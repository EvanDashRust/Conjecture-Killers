# A logarithmic bound for ladders whose physical rectangles are pinned near powers

Let an actual subdivision of the two-rail r-column ladder be embedded through pairwise disjoint regions with private links. Each link has a positive physical minimum of at least one. At each logical node the minimum turn prices are distances between its ports in its own region. Ports may coincide. Every rectangle formed by two rungs and both intervening rail segments is a logical simple circuit and its physical minimum A_ij is attained. Suppose that for all i<j there is a power of two D_ij (not necessarily the same power) with |A_ij-D_ij|<=K, where K>=0. No bound on link or transit prices and no relation between their sizes is assumed. Let T bound the maximum rung price defined below.

Then, with an absolute C,

    r <= C (K+1) (1+log_2(2+T/(K+1))).

In particular if every rung costs at most a fixed multiple of K+1, the right side is just O(K+1), even for arbitrarily costly and unequal intervening rail segments. This is a statement about the actual simultaneously realized rectangle circuits, not an assumption that all circuits of the host have near-doubling spectra.

## Exact coordinates

Every node of the subdivision uses at most three ports. Split distances at a three-port node into nonnegative half-edge stumps by the tripod formula in [three physical prices](three_physical_prices.md). At a node using only two ports split its one distance arbitrarily and nonnegatively between them. This is an accounting device only. Together with the link minima this gives honest additive positive prices on the subdivision. Let b_i be the sum along the i-th rung, including its end stumps, and s_i the cumulative sum of both rails through column i, with s_1=0. Thus b_i>=1 and s_(i+1)-s_i>=2. Exactly

    A_ij = (s_j-s_i)+b_i+b_j.

A rectangle visits its regions once; its minimum requires no compatibility of routes between *different* rectangles. If the two rails and connections are actual vertex-disjoint physical paths, the same formula holds with their edge counts, without stumps.

## Small rungs

Put k=K+1 and take all positions with b_i<=4k. Every positive difference of two such positions is within E=9k of a power by the displayed identity. Four positions at successive distances >12E are impossible. In any three ordered positions with adjacent gaps >12E, approximate the two gaps and their sum by powers U,V,W, respectively. Each gap exceeds 12E, so W>U,V. If U and V differ, both are <=W/2 and the smaller is <=W/4. Thus W-(U+V)>=W/4>3E, a contradiction to the three approximations. So U=V and W=2U (the error is <3E and U>11E). For four such positions, applying this to both successive triples gives one common power U for all three gaps (a gap >12E has a unique approximating power). Their sum is within 3E of 3U. No power is within E of that sum since its distance from 3U is at least U>4E. By greedy leftmost selection the small positions are therefore contained in at most three intervals of length 12E, and their number is O(k).

## Rungs on one large price scale

Consider the positions with T0<=b_i<2T0, for T0>=4k. If three of these, i<j<l, have both successive separations of s-coordinate greater than 2T0, their three rectangles have arms

    b_j,   b_i+s_j-s_i,   b_l+s_l-s_j.

The latter two exceed b_j+2K and b_j>3K/2. The [bounded-error theta criterion](three_physical_prices.md) contradicts the three approximations. Thus all the positions in this price band can be covered by two intervals of coordinate length 2T0, by greedy leftmost choice.

Within either interval use its first and last occupied indices i,l. For every intermediate j, both A_ij and A_jl are in [2T0,6T0]. Their nearest indicated powers therefore have only an absolute constant number of possible values since K<=T0/4. But

    A_ij-A_jl = 2s_j-s_i-s_l+b_i-b_l.

Consequently all intermediate positions lie within K of one of an absolute constant number of fixed real numbers. Their spacing is at least two. Including the endpoints gives O(k) positions in this band. Sum over the dyadic bands up to the largest rung. No quantity involving the total physical length of the rails enters the count.

## Consequence for genuine adjustable regions

Suppose on each rectangle the actual menu sums fill all integers in [A+C,B-C], where C is fixed and B is the independently realizable maximum. If the host is dyadic-free and 2A-B<=F on every rectangle, its minima are within O(C+F+1) of powers (increase that constant to cover bounded small baselines or empty intervals). Indeed the dyadic immediately above or equal to A+C lies above B-C, or else it is attained. Its half lies below A+C and above (2A-F-C)/2. This applies in particular to bounded integer port menus of difference-gcd one by the bounded sum lemma on circuits with sufficiently many turns; short circuits have bounded minima when link and transit prices are bounded. A balanced step-two version applies on any subladder whose rectangles have all the required even parities. Under a fixed finite gain signing normalize along the rails and take a subsequence of rungs of the same normalized gain, with loss at most the group order, when parity is split consistently by ports.

Hence in a bounded-menu network with minimum cost estimates, r well-routed rungs of total cost at most O(n) force some *rectangle* to have deficit 2A-B at least c r/log(2+n)-O(1), with constants depending on the menu bound. If every logical node is a genuine cubic three-pole below the comparison minimum with unit links, the written [turn classification](cubic_three_margin.md) identifies triangle turns and one turn of mask 439472 as the only positive contributors. This gives a correspondingly large number of such actual turns on one rectangle of any deep ladder. Their mere presence, or a ladder minor without the required cost control, is not yet a dyadic certificate. The lemma explains the remaining alternative: a ladder can keep very many baselines pinned only by paying for geometrically separated rung sizes or by accumulating deficits on an actual rectangular circuit.

For a matching of return paths between two open rails in arbitrary order, take an increasing or decreasing subsequence in the second rail's order (reverse that rail in the second case). The Erdős–Szekeres bound gives at least the square root of the matching size. Thus the square of the above bound controls a scrambled matching satisfying the same assumptions for its compatible two-rung rectangles.

## A sharp physical control with bivalent sites

For a positive integer r>=2 let u_i=4*2^i for columns i=0,...,r-1. Replace the top junction at each column by a separate triangle and keep the bottom junction bare. The minimum link prices are u_i on rung i and u_i/2-1, u_i/2 on the top and bottom forward rail links from i to i+1. Realize each such link by a path of its stated length. For each unit edge add a fresh two-edge bypass forming a triangle, except at the first two unit edges of each rung. All sites are private apart from the indicated junctions. Each top junction triangle uses different corners for its two or three links. The drawing has simple edges and is connected.

Every simple cycle either stays inside a bypass or junction triangle, or projects onto a simple rectangle. Indeed each link is a chain of edge or triangle blocks and each top junction has at most three exterior incidences; a visiting cycle must use precisely two there. An open two-rail ladder's simple circuits are exactly rectangles: on every vertical cut between its extreme columns both rail edges must be used, so no intermediate rung can be used. For columns i<j the effective rung price is u_i+1/2, and the change in s from i to i+1 is u_i. Thus its minimum A_ij=2u_j+1. Every link can double its traversed length except for two missing unit increases on each used rung. Each top junction can double its one-edge transit. The exact attained interval is [2u_j+1,4u_j-2]=[A_ij,2A_ij-4]; all integer prices occur by independent switches. No such rectangle and no internal triangle is dyadic. This is a genuinely dyadic-free physical realization with r of order log(max b_i), including the near-doubling hypothesis, and not a minimum-degree-three graph. Its bivalent bypass tips and ends are genuine deficits. The three-arm obstruction has its two shortest arms equal at every interior rung.
