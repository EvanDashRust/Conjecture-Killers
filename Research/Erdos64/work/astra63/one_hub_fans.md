# A common marked hub permits linearly many adjustable fans

**Counterexample to the discrete abstraction without connectivity or interior-degree assumptions.** Take arbitrarily large powers d of two, d≥64, and set

    M=d⁴,     m=9M/8,     k=d/32,     t=M/(128d),     q=3M/16.

Start with a unit path P from s to u of length m. Beginning at index 9M/16 put t disjoint consecutive blocks, with a single edge between successive blocks. Each block in path order has

    a₁, …, a_k, [a path of 7d/4 edges from a_k to b_k], b_k, …, b₁.

The two runs of k sites have unit spacings. Thus the distance from a₁ to b₁ in a block is h=7d/4+2(k−1), and all blocks lie in [9M/16,37M/64], since t(h+1)≤M/64.

For each i in each block add a fresh c_i with a path to a_i and a path to b_i, each of length 3d/4. In each arm replace a two-edge section away from c_i and its tip by the choice of that same section or a new internally disjoint four-edge path (a hexagon). All other sites off the backbone are private to that rung. Give c_i a third path of length q−1 to a new leaf r_i. Mark s,u and every r_i. This defines F. Attach a single fresh hub z by one edge to every mark, giving G. In fact one may also put the same hexagon switch on the r_i arm.

The supports off P are distinct components of F−P, attached at exactly two sites on P apiece. With z as third tip each supplies the three prices

    3d/2,    q+3d/4,    q+3d/4,

each with its own option two larger, using only one passage at a time within a component. The stem lengths also diverge. The tripods are disjoint except at z. The maximum degree away from z is three. There are tk=M/4096=m/4608 such supports.

## No dyadic away from z

An internal hexagon gives only length six. Any other simple cycle using it takes just one of its branches, since it is a private two-terminal piece. The hanging arms to the marked leaves contribute no other cycles. Outside those pieces each cycle is confined to one block. The block is an ordinary two-rail ladder with nested rungs, with the central path a_k to b_k regarded as an extra last rung.

A simple passage from a₁ to b₁ uses exactly one transversal. If a noncentral rung is used, take the least index i used. From both ends the rail prefixes to a_i and b_i are forced since all earlier rungs are absent. They join by the chosen rung, completing the passage. The same argument works starting at a deeper index. A cycle must use a noncentral rung. At the least such index, the other two incidences on the cycle must head inward since the outside prefixes would be dead ends. The remaining a_i,b_i passage therefore uses just one deeper transversal. This also allows a central transversal parallel to the innermost rung. Each rung costs in [3d/2,3d/2+4], and the central path costs 7d/4. Thus each cycle here costs strictly between 2d and 4d, including the two rail portions of total length ≤2(k−1).

## The marked paths

The estimates below apply to every simple mark-to-mark path in F. A block crossed from side to side costs at most h by the preceding single-transversal rule, since 3d/2+4≤7d/4. Outside the blocks the connecting path edges are bridges. Thus an s,u path has length at most m and at least m−M/64. P attains m.

A path ending at r_i must use its own hanging arm. No other hanging arm is accessible as a detour. Within either endpoint block the path may weave through arbitrary rungs, but its total length there excluding the hanging arms is at most h+k(3d/2+4)≤d². Every intermediate block is crossed from side to side, since the intervening edges are bridges. When both internal marks are in one block, the path cannot leave it by a backbone edge and return.

Consequently the lengths of simple cycles using z, obtained by adding two apex edges to the corresponding mark-to-mark paths, satisfy the following bounds, allowing optional hanging-arm switches too.

* The pair s,u gives [m−M/64+2,m+2], strictly between M and 2M.
* One outer and one internal mark give at least 35M/64+q and at most 37M/64+q+d²+4, strictly between M/2 and M.
* Two distinct internal marks give at least 2q and at most 2q+M/64+2d²+4, strictly between M/4 and M/2.

Thus P is longest among **all** mark-to-mark paths in F, and G is dyadic-free. This refutes a general o(m) estimate for two feet on P plus one common hub, even with adjustable paths on all three pairs. It is not a counterexample to #64. The construction has bivalent vertices, pendant marked arms in F and no high-connectivity claim. Its very long marked arms are pivotal.

# Positive criterion at a common hub

**Written argument.** Let P be a path of length m in a finite simple graph F, longest between its own ends and at least as long as any simple path in F between two distinct members of a marked set. A globally longest path suffices. Add z adjacent to all marks and assume the resulting graph has no dyadic cycle. Take a family of supports with two tips x,y on P and a common apex z. The supports are vertex-disjoint apart from z and each meets P only at its two tips. Require

* a choice of simple x,y ears avoiding z, with lengths p+T for a finite set T of nonnegative integers containing zero and of gcd one or two,
* a simple x,y ear avoiding z of length b≥p+max T, possibly one already supplied,
* from at least one tip a simple path to z of length q, missing all other P sites.

No disjointness between options of one support is required. Allow T to vary in a fixed finite list. If b≥R→∞ and q≤C b^(2−δ) for fixed C and δ>0, then the number of supports is O(m/log R), with constants depending on the finite list, C and δ. No upper bound on the P-span is imposed. Even a bounded shorter price p is permitted. The crossing of price b need not admit an adjustment. Path lengths to z include the edge at z. Two accesses used together are always from different supports and can only meet at z.

## The common finite menu and the projection estimate

It suffices to treat a single fixed T, by summing the bounds. For each r the r-fold sum of T contains every even integer in

    [K, r max T − K]

for a constant K. Divide first by the gcd g and write h=max T/g. For each residue modulo h choose a nonnegative sum of terms of T/g in this residue. Such sums exist since these residues generate the finite cyclic group as a semigroup. To realize a sufficiently large integer in this residue append copies of h to the chosen sum. If it is also below rh by a sufficiently large constant, this uses at most r terms. Pad with zeros and multiply by g. Thus r independent switches always give an even grid of width at least r−O(1), starting at a bounded nonnegative offset from the chosen baseline.

In particular the adjustable projection bound from adjustable_projection.md holds for this translated menu with the same exponents. If max T=1 use its one-unit case. Otherwise filter the baseline bit p+x+y as there. A physical cycle using h ears has an even baseline. With center computed using p+1 per ear, it realizes every even value within h−O(1) of its center by the sumset bound. One does not need every individual option to preserve parity. In the small-order regime of that proof the target error O(BD) is at most half the number of ears on increasing its absolute threshold constant. In the large-order regime the error ≤U/(32B) is at most one eighth of the number of ears, and that number tends to infinity at the tested scales. Thus the bounded endpoint loss has no effect (increase the large-order threshold in terms of T if necessary). All other uses involve only the baseline price and the common tips, retaining the same disjointness hypotheses.

## Counting by long price

Prove the estimate at any dyadic D with b in [D,2D), writing L=log₂D. It suffices to exclude more than m/L² members for all sufficiently large D. We have q≤Q=O_(C,δ)(D^(2−δ)); in particular Q=o(D²/L^a) for every fixed a. Retain the power saving in the first bound on Q for the final comparison using (3). All asymptotic comparisons below are as D→∞. P coordinates are measured from its left end.

## Dense ladders

Orient P so at least half of the supports have the available z route at their left tip x, writing y for their right tip. Keep one common triple of bits

    p+x+y mod 2,       b+x+y mod 2,       q+x mod 2.

This leaves more than m/(16L²) members. Their spans are at least b by longestness. Divide P into consecutive bins of D/128 sites, allowing a shorter final bin. There are O(m/D) bins since m≥D. Each support runs between two distinct bins.

Bin pairs with at most four records contribute O(m D^(−2/9) log^(14/3)(2D))=o(m/L²) by retaining one member per pair and applying adjustable_projection.md with bound 2D. The remaining bin pairs form a noncrossing simple graph by the two- and four-ear comparisons of fan_scales.md. Here no parity restriction on P is needed. Use price b in the order comparisons, although the projection argument on light pairs uses p+T. For two ears on the same pair, agreeing orders would omit only two within-bin gaps and lengthen P. Thus in each pair we can index the k supports so

    x₁ < … < x_k < y_k < … < y₁.

Two strictly interlacing bin pairs with at least two supports each give the four-ear replacement in the cited proof. Hence there are O(m/D) remaining pairs. Pairs with fewer than D/L³ members cost only O(m/L³), and we discard them. Call each surviving pair a ladder. It has at most D members and the simple graph on its bins has maximum degree at most L³, by distinctness of the tips. Greedy matching now gives a collection of at least

    N₀ = m/(D L⁶)

ladders with all bins distinct. Their closed hulls from the first x to the last y form a laminar family, because the bin pairs do not interlace.

For any one ladder, use the first and last z accesses at their x tips. Between them one can use an arbitrary even-sized subset of the strictly intermediate rungs in increasing order, starting and finishing on the x rail. In detail each consecutive pair i<j of selected rungs replaces the x_i,x_j interval by rung i, the y_i,y_j turn and rung j. The intervals on both rails are disjoint. Use an even number of short rungs (baseline p) and an even number of long rungs (price b). The change of parity is the sum over the selected rungs of their prices plus their two tip indices. It is even by the common first two bits, and the cycle through z is even by the third bit. This also permits the two types to be interspersed. It is simple since the endpoint supports are separate from all used rungs. Removing z leaves a path between distinct marks, so its length is at most m. Using long prices on all but at most one of the intermediate rungs proves for large D

    m ≥ D²/L⁴.                                                    (2)

## Local dispersion of the savings

For rung i write s_i=y_i−x_i−p_i, the saving from its use in the original line. Thus s_i≥max T≥1, and savings in one ladder have common parity and range at most 3D. We prove that for

    D^(−1/12) ≤ h ≤ L^(−12),

no savings interval of width hD contains at least aD rungs, where a=h^(1/3).

Suppose it does. Discard the two endpoint rungs from the count. Partition the span values y_i−x_i into intervals of width a^(3/2)D. Their total range is at most 2D/128, so one interval has at least c a^(5/2)D of the indicated rungs, with c>0 absolute. This interval defines a consecutive cluster in the full order, of cardinality ≤a^(3/2)D+1 because consecutive spans differ by at least two. Each of its rail widths is at most a^(3/2)D. Put f=floor(c a^(5/2)D/5), decreasing c if needed. The first f indicated rungs can be paired with the last f, one to one. The earlier shorter prices exceed their partners by at least f, by the span gaps and the savings tolerance a³D=o(f). The price differences are at most 2a^(3/2)D. Here and below a→0 and a≥D^(−1/36).

In the even cycle construction above use one member per pair and fix another r=a^(5/4)D+O(1) intermediate rungs outside the cluster, with r+f even. Use short prices for all these rungs. This is possible since k≥D/L³ and a≤L^(−4). For now use no other rungs. For each choice the fixed r switches alone give a step-two interval of width ≥r−O(1) beginning at a fixed bounded offset above the baseline with shorter prices. Change one pair choice at a time from all cheaper to all dearer. The price change for a single switch of representative is O(a^(3/2)D), and the change in total rail cost has the same bound. Indeed the selected count in the cluster stays fixed, so outside turns are unchanged except the turns incident with the two ends of the cluster. Those change by at most the respective rail widths and the internal turns sum to at most the two widths. Thus successive baselines differ by o(r) and have the same parity, even if they are not monotone. The final baseline exceeds the initial one by at least f²−O(a^(3/2)D), which is Ω(a⁵D²) and much larger than D. This gives a contiguous even grid over at least that width.

Now add the remaining intermediate rungs outside the cluster in successive pairs **at their long prices b**, leaving at most one unused. Repeat the same interval argument for each addition, keeping the same variable group and the same r switches. Between consecutive stages the all-cheaper baselines differ by O(D), since only two rungs are added and all rail turns combined cost at most 2D/128. The successive integer grids therefore overlap. Initially total price is at most 2Q+2D(r+f)+2D/128=o(D²/L³). Finally at least k−O(a^(5/4)D+1) rungs are used at their long prices, giving Ω(D²/L³). This even grid contains a dyadic, proving the dispersion assertion.

Two consequences will be used for every ladder.

1. Its savings range is at least D/L¹², by h=L^(−12).
2. There are two savings separated by between D^(11/12) and D^(79/80). To see this divide the range into O(D^(1/80)) intervals of width D^(79/80). One contains Ω(D^(79/80)/L³)>D^(1−1/36) rungs. Apply the assertion there with h=D^(−1/12).

## Many disjoint ladder hulls

Use the rooted inclusion forest of the matched ladder hulls. Let H=ceil(L⁵). In any run of H consecutive unary nodes, meaning each has exactly one child and the next node in the run is that child, the x-span from the first to the last ladder must exceed D²/L. Take x₁ as the representative of each ladder.

Indeed, otherwise close this x-span by the two corresponding z accesses. The baseline cost is at most 2Q+D²/L and even. Each strictly intervening ladder has its x-bin inside the span, and its y-bin outside it. Use disjoint consecutive pairs of rungs there, each pair replacing the intervening x-gap by two rungs and a y-turn. All these operations are independent across ladders and within each one. There are Ω(L²D) available pairs, each with an even gain between D and 5D **at the long prices**. Insert 10D pairs to start at the short prices, keeping their individual translated menus. Even if some replacements shorten the path, the resulting even grid begins at O(D²) and has width at least 20D−O(1). Insert the other pairs one by one at the long prices. The grids overlap and reach Ω(L²D²), forcing a dyadic. This proves the x-span bound.

There are at most twice as many nonunary nodes as leaves and O(number of leaves) maximal runs of unary nodes, by the rooted forest degree count. Partition each run into successive groups of H nodes, losing fewer than H per run. The x-spans for the complete groups are pairwise disjoint. In particular a descendant of a unary run can escape the run only through its unique last child, whose entire hull is to the right of the last representative and nested inside the last hull. Incomparable hulls are already disjoint. The number of nodes in complete groups is at most HmL/D²=o(N₀). Hence there are Ω(N₀/H) leaves. Keep just these pairwise disjoint ladder hulls. For large D their number is at least m/(D L¹²).

## Combining leaf blocks

Use alternate leaf ladders in path order as endpoint candidates and the others as adjustable blocks. A candidate's endpoint is its x₁ and the accompanying z route. In each adjustable block g one can choose any one rung to replace its corresponding P interval, achieving any saving in s−T for a baseline saving s from that block. The rest of the block stays as on P. Write c_g for the midpoint of the least and greatest s, and τ_g for the common parity. For an endpoint candidate i of coordinate x_i form

    t_i = x_i − Σ_{adjustable g before i} c_g.

The t_i lie in [0,m] and are increasing with gaps at least D/(2L¹²). Indeed the length of a complete adjusted block is its original length minus the midpoint of its extreme savings, hence at least half its savings range, and at least one such block separates consecutive candidates. Keep candidates of a common bit q_i+x_i+Σ_{g before i} τ_g modulo two, where only adjustable g are counted. There remain Ω(m/(D L¹²)) candidates. Between any two of them, using one rung at its baseline p in every intervening adjustable block and closing through their z paths gives a simple even cycle. Menu changes of even total preserve this parity. The sum of the two access prices is at most 2Q.

We need two candidates i<j and a dyadic U such that

    |t_j−t_i−U| ≤ U/L⁴⁰,       r ≥ floor(U/(D L¹⁶)),           (3)
    U ≥ m · 2^(−(log₂ L)³),

where r counts intervening adjustable blocks. Here is a direct count. At each dyadic U between the displayed lower bound and m, partition [0,m] into intervals of length U/4 with the last possibly shorter. Discard the last floor(U/(D L¹⁶)) candidates in each cell, discarding the entire cell if fewer. Take all these discards using the original lists. Their union costs O((1+(log L)³)m/(D L¹⁶)), negligible. If two surviving t's have the required difference at U, the earlier one had enough later candidates still in its original cell. These give the lower bound on r whether or not the intermediate candidates were discarded.

To find such a difference, put [0,m] inside a half-open dyadic interval starting at zero of length in (m,2m]. At a parent of length 2U split into P' children where P' is the smallest power of two at least 2L⁴⁰. Paired children translated by U cannot both receive surviving candidates if no desired difference exists. At most half survive per subdivision. After ceil(40 log₂ L) rounds the final child width is m·2^(−O((log L)²)), still much greater than D by (2). Every tested U met the scale restriction for large L. By spacing D/(2L¹²) the number of surviving candidates is O(m/(D L²⁸)), impossible. This proves (3).

By (2) and (3), r≥D^(1−o(1)). Set aside r₀=ceil(r/L¹⁴) intervening adjustable blocks and use in each the two savings of consequence 2. Use the minimum and maximum savings as options in the other blocks. With any selected savings, the individual translated menus give an even grid of width ≥r−O(1) beginning a bounded distance above the corresponding baseline. Toggle the r₀ small changes successively in the length-increasing direction. Each is ≤D^(79/80)=o(r), so the grids overlap and the resulting width is at least r₀D^(11/12)≫D. Toggle the other changes one at a time. Each is at most 3D, so this remains an unbroken even grid.

If every block had used its two extreme savings, the two extreme baseline lengths would be centered at t_j−t_i+q_i+q_j and differ by at least rD/L¹² by consequence 1. Restricting the r₀ small blocks costs ≤3Dr₀ at either end. Thus the even grid covers U, since

    3Dr₀ + 2Q + U/L⁴⁰ = o(rD/L¹²)

by (2), (3) and fixed δ>0. This contradiction proves the common-hub criterion after summing the dyadic bounds.

## A sufficient graph condition for access

If F is 2-connected and a connected component W of F−P has precisely two distinct outside neighbors x,y, any mark inside W lies on a simple x,y path with interior in W. Indeed use two internally disjoint paths from it to the set {x,y} with distinct ends by Menger and trim at first hits. Therefore one can choose an x,z or y,z access of cost at most b_W(x,y)+1, where b_W is the maximum physical crossing through W. This can be done independently across disjoint components with distinct tips. Thus if each W has any crossing with a translated menu as above and b_W≥R, the number of these supports is O(m/log R) by taking b=b_W. No price comparison with p is required.
