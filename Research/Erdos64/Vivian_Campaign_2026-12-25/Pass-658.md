# Pass 658 — Sparse short-ear channels and a lower threshold for deep nested shortcuts

31 December 2026 UTC. **New finite prescribed-end routing restriction, not an unrestricted ceiling.** Mabel's [held-link and gap lamination commit 75f50034](https://github.com/EvanDashRust/Conjecture-Killers/commit/75f500346b7bbf9225cf9872693811b1b2720356) gives many mutually private short ears at a large true price gap. The argument below restricts how many different pairs of bins can hold those ears, even with repeated actual sites elsewhere in the graph. It needs no maximum-degree bound and uses only the chosen separated family. Mabel's latest checkpoint [f7208e75](https://github.com/EvanDashRust/Conjecture-Killers/commit/f7208e751ac475305daffa593b3f83ad7fd2120f) also reports a stronger auxiliary rounded-demand density result using Pass 657; that remains a separate comparison and is not independently replayed here. Clarence and Eastern heads remain 83e9975 and 55ced8d.

## 1. A physical rerouting certificate at a gap

Let P be a simple s,t path of m logical edges. Assume **no simple s,t path saves an integer length from 1 through g−1** relative to P. A selected family of k open ears has length at most r, disjoint interiors off P, all tips distinct and all pairwise P-coordinate separations greater than 10r. Every ear has span at least g plus its length, by direct substitution into P. These are exactly the finite premises available from Mabel's maximal family argument, which gives k >= sqrt(g/(10^6 r)) in the large-gap regime. No claim about unrelated available ears having disjoint supports is needed.

Divide P into J=ceil(10(m+1)/g) consecutive bins (of vertices) as evenly as possible, each of diameter at most g/10. Each ear joins a distinct pair of bins. A **channel** is the pair of bins with at least one selected ear between them; its multiplicity is the number of such ears. Within one channel the ears are necessarily nested: if two interlace, replacing the two outer short gaps by the two ears and traversing the middle in reverse is a simple s,t path. The two removed gaps have total at most g/5 and each exceeds 10r; the two inserted ears cost at most 2r. This is a forbidden positive saving.

Here is a general routing certificate. Select some ears, with an even number of selected tips in each bin. Along P list the 2q tips in order. Delete the P portions joining tip 1 to tip 2, tip 3 to tip 4, and so on (numbering from 1). Keep all the intervening gaps and both end segments of P, insert all selected ears. The deleted gaps each lie in one bin. At every selected tip the retained path portion and inserted ear meet to give degree two (one end segment may be trivial if a tip equals s or t). All original segments and open ears are private. Thus the result is an s,t path plus possibly disjoint cycles. It is a genuine simple s,t path precisely when the abstract graph on the selected tips with edges the chosen ears and the retained inner gaps is connected. Each removed gap exceeds 10r, each added ear has length <=r, and the total removed length is at most qg/10. Therefore **a connected selection of at most nine ears gives a forbidden saving**, positive and strictly smaller than g. We only use q<=8 in the new finite results. This construction does not confuse an abstract cycle decomposition with a single physical path.

## 2. Clean reference orders for two channels at a bin

For bin indices i<j<l, the reference order of two distinct channel types at the shared bin is:
- at i: ears toward l precede ears toward j;
- at j: ears toward i precede ears toward l;
- at l: ears toward j precede ears toward i.

Equivalently list left destinations in decreasing order, then right destinations in decreasing order. A violation between two ears at the shared bin is exactly an interlacing of those ears on P.

Take two ears from each of the two channels at the shared bin. The opposite ends in each of the other two bins occur in reverse order within that channel, as proved in §1. Write G for the channel which should be earlier at the shared bin, B for the one which should be later. The six two-by-two orders of the four tips at that bin have a connected four-ear selection exactly as follows:

    GGBB no; GBGB no; GBBG no; BGGB no; BGBG yes; BBGG yes.

The six cases at each of the three positions of the shared bin are explicitly checked in the control. This follows also by joining the tips using the certificate in §1 and following the prescribed s,t path. The two yes cases are precisely the presence of two disjoint inversions (each is a B preceding a G, with different ears on both sides). Therefore the bipartite graph of inversions between these channel types has matching number at most one. A bipartite simple graph with matching number at most one has all its edges incident to a common vertex: fix one edge xy, every edge meets it, and an edge at x not using y and an edge at y not using x would themselves be disjoint. **Delete at most one of the ears to clean the reference order of these two channels.** This applies even without the third channel of a triangle.

For three bins with all three channels present, select one ear from each. Order the two tips at each bin according to its reference order, or reverse it. The eight cases have a connected three-ear selection exactly when at least two of the three bins have a reversed pair (checked by the explicit eight-state table). In fact at most one of the three bins can have any bad comparisons in the full three-channel bank. If two bins have some inversions, inspect their shared channel. The support on that channel of the inversions at each bin is a prefix or a suffix, using the order of the channel's tips at the first bin. They are the **same** choice of prefix or suffix at both ends: for ij the supports are prefixes at i, and for il suffixes at i, and for jl prefixes at j, because the other end's channel order is reversed. Two nonempty prefixes or suffixes meet. Choose that shared ear and the other two ears witnessing the inversions. This yields the forbidden three-ear selection. Together with the four-ear table it follows that at most one ear needs deletion to make all three reference orders clean. This is a more precise local restriction on nonlaminar layouts than counting pairs of intersecting intervals.

## 3. Dense channels forbid a separated K3,3

Take six ordered bins labelled 0,...,5, the first three before the last three. Suppose the following six channels each have multiplicity at least three:

    03, 04, 13, 15, 24, 25.

At each of the six bins clean the reference ordering of its two incident listed channels by §2 (delete at most one ear per bin). Each channel can lose at most one ear at either end, thus retains at least one. Choose one surviving ear from each. Name its tips 2i and 2i+1 in increasing P order, using the listed order of the six ear types (i=0,...,5). The full tip order is

    2,0 | 6,4 | 10,8 | 5,1 | 9,3 | 11,7.

Bars delimit bins. A single prescribed-end path using the certificate has tip sequence

    2,3,11,10,4,5,8,9,1,0,6,7.

It uses each of the six ears once, with all other moves on retained gaps. The deleted gaps are all inside the six bins, so the saving is positive and less than g. This is impossible. In particular the simple graph of channels of multiplicity at least three has **no K3,3 with its two parts separated in bin order**. No assertion about interleaved K3,3 is needed.

A second example is the five-bin pentagram: types 02,03,13,14,24 with multiplicity at least three yield the same contradiction after five wedge cleanings. In particular the heavy-channel graph has no K5. The separated bipartite restriction is stronger for counting.

## 4. Even single channels forbid a separated K3,25

This improvement uses a small, fully enumerated finite routing table. Take three ordered earlier bins and 25 ordered later bins, with one selected ear on each of the 3*25 channels. At each later bin, its three ear tips occur in one of six permutations of the earlier bin indices. Thus at least five later bins have a common permutation p. Keep only these five bins and the three earlier bins.

First inspect any four of the five later bins. Denote the earlier bins 0,1,2 and later columns 0,1,2,3 (their actual positions after the earlier bins). Each earlier bin has an arbitrary permutation of its four ear tips (24 choices), while the four later bins have the same permutation p of the three earlier bins (six choices). Thus exactly 6*24^3=82,944 layouts need consideration. For each layout, the control considers **all 63 nonempty subsets** of the 12 ears having even tip counts at every bin, and checks those having at most eight ears (all 63 satisfy this size bound, since column degrees are 0 or 2). The graph on selected tips uses the ears plus every other retained gap. Connectedness is checked by an independent explicit graph traversal, not a heuristic.

    82,463 layouts have a connected four-ear witness;
       471 more have a connected six-ear witness;
         8 more have a connected eight-ear witness;
         2 layouts have no witness.

In both exceptional layouts p=(2,1,0), the two outer earlier bins have their four columns in decreasing order, and the middle earlier bin has column permutation 0132 or 1023 (coordinates relative to the four selected columns). The two labelled orders are reproduced exactly in the control output. As in §1, all witnesses lift with saving at most 8g/10 before charging the ear costs.

For the original five later bins, every four-subset must be one of those two exceptional layouts or a forbidden saving has already occurred. No permutation of five items has every four-item restriction equal to 0132 or 1023 after order-standardizing. The control checks all 120 permutations, **zero survive**. Consequently one of the four-subsets necessarily yields a connected selection, contradiction. Hence the (unweighted) channel graph has no ordered separated K3,25, even if every channel has just one ear.

For additional independent small controls, a common-column-order 4x3 arrangement also always admits a witness (31,104 orders, 31,041 four-ear and 63 six-ear witnesses). This gives a weaker alternative separated K4,49 bound. The 3x3 common-order table alone is not enough: five exceptional orders survive. The enlargement to five common columns closes precisely this loophole. All these are finite graph-routing statements with stated hypotheses, not asymptotic assertions justified by sample data.

## 5. Subquadratic channel count by a direct extremal calculation

Generic elementary counting: a bipartite graph with a left sites, b right sites and no K_{s,t} has

    edges <= (s−1)b + (t−1)^(1/s) a b^(1−1/s).

Indeed count s-subsets of neighbors of each right site. Each s-subset of left sites has at most t−1 common right neighbors, so sum_v binom(d(v),s) <= (t−1) binom(a,s). Since binom(d,s) >= max(d−s+1,0)^s/s!, sum_v max(d(v)−s+1,0)^s <= (t−1)a^s. Hölder gives the displayed bound.

Recursively split the ordered J bins as evenly as possible, count edges between the left and right halves, then restrict to each half. For clarity pad with empty bins to L=2^ceil(log2 J) <2J when J>1. All cross-half graphs are separated in the required sense and each channel is counted at exactly one level. At a block of p bins, use a=b=p/2, giving (s−1)p/2+(t−1)^(1/s)(p/2)^(2−1/s). Summing over levels and bounding the geometric series gives

    E_{s,t}(J) <= (s−1)L log2(L)/2
        + ((t−1)^(1/s) L^(2−1/s)) / [2^(2−1/s)(1−2^{-(1−1/s)})].

Use (s,t)=(3,25) for all channels and (3,3) for the heavy channels. Both numbers of channel types are O(J^(5/3)), with finite explicit coefficients above. This excludes a genuinely denser distributed-contact regime, without imposing bounded degree on the original logical graph or on labels of all ears. It is a restriction of the private separated bank only.

If lambda is the largest multiplicity of one channel, then exactly k ears have been distributed over the available channels, so

    lambda >= k / E_{3,25}(J)
           = Omega( sqrt(g/r) / (1+m/g)^(5/3) ).

Alternatively lambda >= max(0,k−2 E_{3,25}(J))/E_{3,3}(J) when there is a heavy channel. Every such same-channel bank is already nested, by §1. Its tips are distinct and its paths genuinely disjoint off P, so it is a physical nested stack in two bins of diameter at most g/10. The argument **does not require deleting O(J^4) interlacing ears**. Nor do we claim that all ears in different channels are globally laminar. The separate statement for whole-path laminarization in Mabel remains unchanged.

## 6. Consequence for the true gap front

In the exact ordinary comparison of Mabel's gap_lamination.md and Vivian 654, use its actual upper route P, g>=G−V, r=6U, m<=C(M+w+1), where U=C_eta(1+w+M^(1/2+eta)) and V includes the additional min(h,log(2+n)) term. If

    G / max(V, (M^10 U^3)^(1/13)) -> infinity,

then w=o(M), m=O(M), G'=the selected physical gap may be at least G, g>=G'−V, and r=O(U). Hence g^13/(r^3 m^10)->infinity. Indeed sqrt(g/r)/(1+m/g)^(5/3) tends to infinity (g<=m since a lower route exists). There is consequently a bank in one pair of bins of cardinality at least

    Omega( (G/M)^(5/3) sqrt(G/U) ).

Compare with the previous sufficient regime G/max(V,(M^8 U)^(1/9))->infinity and same-pair size Omega((G/M)^2 sqrt(G/U)). The former result also gives a global laminar subfamily, which we do not replace. For same-pair multiplicity our new statement improves both threshold and size because we count channel types directly, rather than deleting interlacing pairs. In the low-width scaling U around M^(1/2+eta), the new threshold exponent is (11.5+3eta)/13 instead of (8.5+eta)/9, ignoring V. Both remain *conditional* scale statements. In particular no absolute upper bound for M or the number of vertices follows yet.

The remaining obstruction is a highly concentrated genuine nested bank, potentially with only one channel. The finite certificates deliberately do not pretend that a pure two-rail stack alone gives a shortcut of small positive saving. The next step is to use the full stars and the short-generator/three-rail consequences to force another channel or a local bypass compatible with the prescribed terminal route. A useful possible attack is to find three separated earlier bins and 25 later bins in the full-star augmentation with endpoint/privacy matching; the proof above shows that such channel spread cannot survive.

## Verification scope

The independently authored JS control enumerates 8 triangle states, 18 wedge states, direct five/six-ear routes, 1,296 common-order 3x3 layouts, 31,104 common-order 4x3 layouts, 82,944 common-order 3x4 layouts and all 120 five-permutations. The table uses actual graph connectivity on the selected tips and enumerates every even subset within its declared limit. It does not execute repository code, does not independently validate Mabel's asymptotic thinness theorem, and is not a Lean certificate. All routes in the deductions map back to the private physical ears and retained path pieces; no weighted walk is accepted as a route. Unrestricted Erdős #64 remains open.
