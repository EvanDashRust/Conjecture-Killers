# Charging the two exterior arms of a short tripod

2 January 2027 UTC. At a middle angular position the tripod test [already charges the middle leg](radial_angle_fan.md#2-a-fan-retaining-a-prescribed-discharge). We charge many positions that are **extreme** in their own tripods, by keeping the first branch point and the price of the first leg. Different tripods are allowed to intersect inside their owners.

## 1. Finite signed test

Use an oriented rail Q with integer edge coordinates. In a fixed interval of its starts use actual proper ears with two distinct ends on Q and no other Q visits. For one ear from a to c of price p, its saving is \(c-a-p\) when \(a<c\). For interlaced ears with disjoint open parts use also their actual reversal saving. Let S include these tested savings and zero, or use the union L of differences of the individual physical menus containing each such saving and zero. Suppose
\[
                   10 L\cap[1,g]=\varnothing,\qquad
                        g\ge 10^6 .                             \tag{1}
\]
Here L is symmetric and contains zero. It is enough to take \(L=S-S\) when all these choices hold on a common window. The [signed list calculation](signed_halving.md#4-one-simultaneous-test-after-selecting-only-a-few-windows) supplies this guard on the angular windows, using a fixed number of terms. The support tests retain it by the same common translation as for two differences.

At different positions x suppose there is a tree off Q except at its three leaves
\[
                        x<p<q
\]
with initial leg of length d from x to its degree-three vertex a, and other leg lengths u and v to p and q. Prescribe
\[
                             1\le d\le 2 .
\]
Require the strict interior of every initial leg to miss all other trees. The three single savings on the leaves are in L. We assume also that whenever two such trees meet away from Q the additional tripods formed by joining inside their union as in §2 have their savings in L. Each such test is a single genuine tree. For disjointly supported interlacing first ears, test the genuine reversal as well.

Exclude the aligned case \(p-x=d\) in this count. Let the extreme starts x and the middle leaves p be in an interval of length m. The outermost leaves q may be elsewhere. Then the number of different starts is
\[
                              O(1+m/g).                         \tag{2}
\]
It suffices to use \(500(1+m/g)\). The same holds in reverse order. An entrance leg of length two is useful when the very first foot has just one further exit before branching.

## 2. Two arithmetic charges

Retain a fixed d, writing \(e=f-d'\) for the excess of a leg pair of price f over its coordinate span \(d'\), the negative of its saving. For a tree with middle leaf p the three excesses give
\[
                 2u=e_{xp}+e_{pq}-e_{xq}\in3L,\qquad
            2(p-x-d)=2u-2e_{xp}\in5L .                         \tag{3}
\]
Thus every remaining first span \(p-x\) exceeds \(g/2-d\). More generally no two different first spans can differ by a positive amount at most \(g/2\), by (1).

Take two starts \(x<x'<p\). If the first tree meets the second internally then
\[
                             2(x'-x-d)\in 5L.                  \tag{4}
\]
Indeed approach the first tree along the second from \(x'\) to first internal hit. The hit cannot be strictly inside the initial leg of the first tree by the privacy hypothesis. This is automatic for \(d=1\), and will hold by separation of a private branch for the use at \(d=2\). Subject to this condition reach a along one of the old legs after the hit and use the opposite old leg as the outer branch, or use either when the hit is at a. The three leaves of the new tripod are x, \(x'\) and one of p,q beyond them. Formula (3) proves (4). No comparison between the two longer leg prices is needed.

Otherwise suppose also \(p<p'\) and that the two first ears from x to p and \(x'\) to \(p'\) have no common open site. Write their prices \(a_0=d+u,\ a_1\), their savings \(s_0,s_1\), and the reversal saving w. The unchanged flanks, the first ear, Q backwards from p to \(x'\) and the second ear give
\[
                         w-s_1+s_0=2(x'-x-a_0).
\]
Add \(2u\) from (3) to obtain
\[
                             2(x'-x-d)\in6L .                  \tag{5}
\]
The displayed term counts can be improved. In (3) the representation of \(2(p-x-d)\) simplifies to \(e_{pq}-e_{xq}-e_{xp}\in3L\). And adding \(2u\) to the reversal cancels \(s_0\) against \(e_{xp}\), so (5) belongs to \(4L\). We may compare any two quantities in (4)–(5) under (1). The signs in (4) and (5) coincide. The permitted equality at zero is why alignment was set aside.

## 3. From the charges to a short list

At each d keep the five classes of x modulo five separately. Within one such class partition the x range into bins of length \(\lfloor g/8\rfloor\). The first spans are longer. In a bin the middle leaves are nonincreasing with x. For an increase, the two first intervals cross, so (4) or (5) supplies a nonzero quantity of magnitude at most g. Use here that \(x'-x\ge5\).

An earlier first interval cannot strictly interlace two of the intervals of one bin from the left. The two later starts would give (4) or (5) at that same earlier x. Subtraction costs at most eight elements of L by the simplified expressions. The difference has positive magnitude at most g because the two later starts differ by at least five and the two offsets differ by at most four. Remove the first start in each bin. Any strict crossing still left would have an earlier interval also interlacing the deleted first interval of the later bin. Indeed the earlier start is outside that bin, and the first middle leaf in that bin is at least the current one. This is impossible.

The remaining intervals are laminar in edges. At a leaf the spent length is greater than \(g/2-2\). At a unary parent its length minus the child length is positive since left tips are distinct. It exceeds \(g/2\) by (3). The charged edges are disjoint and branching nodes are fewer than leaves. Adding the first tips and summing over the ten classes proves (2), with the claimed coefficient.

## 4. Exterior tips beyond a tested subarc

Use a designated P on a longer geodesic R at the supported state. Write \(Z_0\) for a set of \(o(m)\) extra sites such that R is geodesic off \(Y\cup Z_0\), P lies on the reference terminal path \(\bar P\), and every site of \(\bar P\) outside R belongs to \(Z_0\). We allow R to have endpoints outside \(\bar P\). Use starts in a central interval at distance at least \(m/10\) from both ends of P, where \(m=|E(P)|\). Take Q in the finite statement to be \(\bar P\), with its order fixed through P. Use trees of price at most \(m/1000\), missing Y. The whole support permits all tests through four times this price outside \(\bar P\). Then the number of starts is \(O(1+m/g)+O(|Z_0|)\), even if the middle and last leaves are outside P.

The starts whose middle leaf lies on P are covered by (2). Among the others, first take those with their middle leaf in \(Z_0\). Apply the same proof through the removal of first tips. The remaining intervals now all cross the right end of P in the right-going case. They therefore form a nested chain in each class with repeated right ends consecutive. At one repeated right end the starts differ by more than \(g/2\) by (3). Summing the within-group gaps and allowing one per right end proves the bound. Reverse for the other orientation.

For each remaining tree its first ear has an interior visit to \(Z_0\). Otherwise a middle leaf on R outside P would be reached off \(Y\cup Z_0\) at too little cost by geodesicity. Assign one such interior site per tree. At a shared site the two trees intersect. Group by the assigned site. For each fixed d drop the last start in each group, and for every earlier start in that group use the construction of (4) with the last start as new middle leaf. This changes the trees and **not** their extreme starts. Those leaves are now on P. All new prices are at most twice the original cap. The strict interior of the initial leg at each surviving start is still private, since it was not in a different original tree. Discard pairs at distance d from the last start first, costing at most one more per assigned site. Thus one more use of (2) at most doubles the coverage constant. The extra tests between two new trees fit the fourfold allowance. This also applies to left-going trees using the opposite orientation.

The accepted angular windows in the first-kind case may instead use (2) on consecutive segments of length \(B/10\), each with a margin \(B/10\) on either side. All trees of price through \(B/1000\) starting in those segments stay inside the margin at all their end contacts by geodesicity off Y. On segments outside the excluded collars the same physical costs therefore fit one clean signed window for each use. The total charge is \(O(m/g+m/B)\). Alternatively use [one simultaneous union of differences](signed_halving.md#4-one-simultaneous-test-after-selecting-only-a-few-windows). The fixed number ten in (1) costs only a logarithm in the collision budget, within all earlier power margins.

A pair of true outward branches, rather than just two different available last labels, is essential in this argument. An arbitrarily long approach to the first common branching point has not been assigned the cost one or two.

The [finite checks](radial_extreme_check.py) and [receipt](radial_extreme_check.txt) verify the signed formula including the zero exception.
