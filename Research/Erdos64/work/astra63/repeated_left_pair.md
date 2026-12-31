# Repeated contacts on the side with the distinct starts

31 December 2026 UTC. This supplies the remaining orientation of the cut problem. It uses the [ordered wing bill](ordered_wing_bill.md), [repeated three rails](repeated_three_rails.md), and the [tripod sumset inequalities](tripod_rails.md#tools-and-small-selections). The budget used for induction concerns only **the specified crossing**. No unrestricted X-to-X bill is summed over disjoint P intervals.

## 1. Setting

Use disjoint paths X,Z of positive integer edge lengths and prescribe an end of each. In each of m records there are two different X sites x,y and one Z site z. The x sites are distinct and no y site is an x site, including across records. Arbitrary repetitions of y and z are allowed. The direction of y from x on X is the same in all records. The statement is valid for either direction relative to the specified X end.

Each record supplies three designated positive-price transits \(x\to y,\ x\to z,\ y\to z\). Each visits just its own two tips on the rails. Their interiors are private between records and each record may be used for at most one transit in one test. A transit may be read backwards. In these terms require, for a fixed \(C\ge1\),

* at each y, the values \(x+p_{xy}\) and \(x-p_{xy}\) are separately injective, and \(p_{xy}\ne|y-x|\) on every record,
* at each z, the values \(x+p_{xz}\) and \(x-p_{xz}\) are separately injective, and \(p_{xz}\le C|y-x|\).

Here positions on X are in physical length. Either orientation can be used in testing the two signs. No numerical condition is placed on the designated y,z transit.

Let K be the number of distinct lengths of simple paths between the prescribed ends with the allowed uses. Define
\[
      B=1+\operatorname{length}(X)
           +\max\{\text{price of such a prescribed crossing}\}.
\]
One may increase B. For \(m>0\) we have
\[
                              K\ge c_C m^2/B .                    \tag{1}
\]
In particular if X and Z are the two portions of a reference path P at a cut and the prescribed sites are the original P ends, the last maximum is bounded by its actual P-end maximum in the system. In recursive use of (1) within this proof we can take B at its defining value. Notice \(B\ge m\).

## 2. Preparatory choices

Induct on m. Let \(c_C=c\le1\) be sufficiently small in terms of the fixed numerical constants and C. A single crossing handles any required bounded initial m. Suppose \(K<c m^2/B\).

A Z tie of size t gives at least t prices, by varying just the x,z crossing to that site. At a Y-position tie, meaning t records with the same y on X, there are at least \(t-1\) prices. Orient X from the specified end. If \(x<y\), reserve one of the y,z transits from the common y and vary the x,y arrival on a different record. If \(x>y\), cross to Z from the latest tied x and vary the preceding X detour from y to any earlier x of that tied list. In both cases the other used tip lies outside the open detour and the required sign is injective. Thus under the denial all ties can be assumed smaller than any needed fixed fraction of m.

If linearly many records split their two X tips between two fixed disjoint rail ranges, use [repeated three rails §§2 and 4](repeated_three_rails.md#2-three-rails) with the nearer of these ranges and Z as the prescribed rails. A fixed initial X portion preceding the nearer range is disjoint from both. The result is \(K\gtrsim m\), contradicting the denial. The coefficient here and below may depend on a fixed positive fraction, never on m.

Consequently the [two-axis bin selection](repeated_three_rails.md#3-two-different-y-options-at-each-x-site) gives, for some absolute \(\nu>0\), six groups of size at least \(\nu m\) in disjoint ordered ranges on X and on Z. Indeed form sufficiently many constant-load bins of individual X and Z incidences, never splitting a tie. If at least half the records split their X tips, fix the two X bins on a linear subfamily as just ruled out. Otherwise the usual cell selection keeps whole records with both X positions in the same bin. Orient X from its prescribed end and Z in the order of the groups. All subsequent tests in one group keep both X sites within the group's prescribed X range.

If the specified Z end is last, take the first group for induction, entering at first X and leaving at last Z. Its crossing set A has size at least \(c\nu^2m^2/B\), since a local crossing extends by fixed outer tails, giving the required bill inequality. Use one link from Z to X in group 2, then the signed test on X,Z from [repeated three rails §1](repeated_three_rails.md#1-a-signed-through-count-on-two-rails) with groups 3,4,5, then switch from X to Z in group 6. In these five groups use only the x,z transits. The Z-to-Z continuation menu D has \(|D-D|\gtrsim m\). A translate of \(A+D\) consists of actual prices. Hence \(K^2\ge |A||D-D|\gtrsim c m^3/B\). This contradicts the denial for small enough c, since \(B\ge m\).

## 3. The first-end orientation on Z

Both specified ends are now first in the group orientation. Let A be the total prices for two disjoint tracks between the two first sites and the two last sites in group 1, in either pairing, and let D be the crossing prices between the first sites in the other five groups. The latter problem may always use a fixed x,z closing arm of the last group. A translate of \(A+D\) is available. The straight two tracks in group 1 show that the local D problem has bill at most B. Thus
\[
                        |D|\ge c\nu^2m^2/B.                       \tag{2}
\]

Use the following consequence of [the ordered wing bill](ordered_wing_bill.md). In any of groups 1 to 5, every list with x increasing and z weakly increasing has size
\[
                      r\le \sqrt{10^5(1+C)BK}
                       <\sqrt{10^5(1+C)c}\ m .                    \tag{3}
\]
The x,y sites of every record in the list precede the chosen final group on X, and z precedes it on Z. This gives the required fixed closing arm. We use (3) only on lists in one whole earlier group, with all their auxiliary sites retained. In particular a local block does not have to contain a spare closure.

Scan group 4 by increasing x. The positions at which z is at least the preceding maximum are a weakly increasing list and are negligible by (3), meaning below any required fixed fraction of m by choosing c sufficiently small. Every other record e gives an inversion against an earlier record f at the previous greatest z. Using their two x,z joins for a swap and a fixed later crossing in group 6 gives in \(2D-D\) the [inversion signature](unpriced_rail_count.md#4-when-the-specified-y-end-is-first)
\[
                     2(x_e+z_f)+\text{constant}.
\]
It uses the two single-rung prices with positive signs and the swapped closure with a negative sign. The actual three paths are separate comparisons. The signatures strictly increase, so
\[
                              |2D-D|\gtrsim m .                    \tag{4}
\]

## 4. Ordered blocks paying for A

The target is
\[
                  |A|\gtrsim c m^2/B
                         \qquad\text{or}\qquad |A-A|\gtrsim m .    \tag{5}
\]
All implicit constants are independent of c.

Place two tokens per record on each rail, one representing the x,z join and the other the y,z join. Rank X by increasing physical position with ties broken by **decreasing Z position**. Rank Z by increasing position with ties broken by **decreasing X position**. Among tokens having both positions equal, break ties by a fixed index on X and its reverse on Z. Thus the ranks inside any one tie on either rail are in reverse order on the other rail, even for entirely repeated y,z pairs.

For any current whole-record family use fresh ranks and let d be the maximum absolute displacement. A tie on either rail has size at most \(d+1\), since the two extreme members have rank separation at least one less than the tie size on each axis, in reverse order. The two tokens of one record have Z ranks at distance at most d, so their X ranks differ by at most \(3d\). These facts are invariant under simultaneous reversal.

For \(d\ge16\) reverse both orders locally if needed, making an extreme token have X rank a and Z rank \(a+d\). There are at least d later X ranks at earlier Z ranks. Keep d of these with the pivot and take the **whole records** represented by them. This forms one block. The chosen partner tokens have X ranks at most \(a+2d\) and Z ranks above \(a-d\). Both copies of all included records thus lie in
\[
                  [a-3d,a+5d]\ \text{on X},\qquad
                  [a-2d,a+2d]\ \text{on Z}.
\]
Recurse on whole records with both X ranks below \(a-10d-20\) and on those with both above \(a+10d+20\). Only \(O(d)\) records have been charged to this step since no record can skip the removed rank band. The recursive ranges are strictly disjoint in **actual coordinates** on both rails from this block and each other, in common order. This follows from the displacement and tie bounds, including when the global ordering is restored after a reversal. For \(d<16\) use one whole record as the block, charging it a unit and clearing 300 X ranks each way around one of its ranks before recursing on either side. Thus ordered disjoint blocks have total charge at least a fixed positive fraction of m, counting d per large block and one per small block.

Every block has at least two attainable track totals, using its nonzero x,y change on X and leaving Z straight. The large blocks each have at least \((d-1)/2\) **other whole records** with an X contact no earlier than the pivot and Z contact no later, in their local order. The pivot need not be the distinct x role. Take these records for the following allocation, using every record only once.

1. **An X contact tied at the pivot's X site.** This can only be a y contact by the disjointness and distinctness assumptions. Their individual x,y changes on X give separately different track prices by the required sign at that y. The same sign argument holds after reversing the block. The block's ordinary count pays the class.
2. **Z equal to the pivot Z.** Set this class aside. In the original order all such classes across the disjoint blocks in group 1 concatenate in a weakly increasing list of x and z, after sorting by x within each tie. Apply (3) once to their union.
3. **Both X sites strictly later than the pivot's X site and Z strictly earlier.** Use the pivot's indicated crossing as one track with the preceding X and following Z portions. For the other path use this entire class as a smaller crossing problem from first Z to last X. All X sites of those records are on the permitted side, and the same holds in Z. The opposite matching of the two track ends is permitted. The x and y roles still have a common orientation, whether or not the orientation relative to the new prescribed X end has changed. All sign requirements survive. The smaller problem uses full restricted rail hulls, with mandatory connections to the ends of the block.
4. **X sites on opposite sides of the pivot's X site, Z strictly earlier.** These give the [split test of repeated three rails §5](repeated_three_rails.md#5-the-two-x-split-test). If the largest Z tie exceeds the fraction \(\delta\) required there, discard this whole class in this block. The union of just one such largest Z tie per discarded block concatenates in global order exactly as in item 2. Thus (3) charges the discarded mass up to the fixed factor \(1/\delta\). Every remaining class of this type gives linear growth of the block's difference set.

All exceptions paid using (3) together cost less than half the available charge in the sense of the retained whole-record counts and the small blocks, by choosing c sufficiently small. Hence some one of the following four totals is a fixed fraction of m: the count of small blocks, the mass of item 1, that of item 3, or the retained mass of item 4.

Concatenate block choices by the fixed gaps in the two rails. The two tracks may exchange at any block. In particular all ordinary counts minus one add into the ordinary excess, and differences can be added by two separate such tests. The small blocks or item 1 yield linear ordinary growth, and item 4 yields linear difference growth, since singleton ties and bounded blocks are covered by the block's elementary two choices.

For item 3 let the partner sizes be \(m_j\), with their own prescribed bills \(B_j\). Their X ranges are disjoint closed segments of the old X. Their maxima add on the corresponding second tracks with the pivots, one legal pair per block. Join all the other blocks straight and close at the later group as in §3. This is a **single actual path between the original specified ends**. Thus
\[
                 \sum_j B_j\le B .
\]
For the constants one in the bills use that disjoint closed integer intervals have summed lengths plus one per interval at most the entire X length plus one. Induction gives at least \(c m_j^2/B_j\) different partner prices. Each gives a different block total with the fixed pivot, and every block has at least two totals. Therefore
\[
                  |A|\ge \frac{c}{2}\sum_j m_j^2/B_j
                      \ge \frac{c}{2}\frac{(\sum_j m_j)^2}{B}.
\]
This proves (5), without a bound on the combined costs of arbitrary paths between the two X ends.

## 5. Conclusion

If the first alternative of (5) holds, [the sumset argument](tripod_rails.md#tools-and-small-selections) gives
\[
              K^3\ \ge\ |A|^2 |2D-D|
                      \ \gtrsim\ c^2 m^5/B^2 .
\]
Indeed the usual bound \(K^{s+t}\ge |A|^{s+t-1}|sD-tD|\) applies to the translate inclusion with \(s=2,t=1\). In the second alternative use
\[
              K^2\ \ge\ |D|\, |A-A|
                      \ \gtrsim\ c m^3/B .
\]
Either contradicts \(K<c m^2/B\), since \(B\ge m\) and c is sufficiently small. This proves (1).

For an actual cut of an ordered P test with \(x<y<\text{cut}<z\), take the first half as X and the second as Z. The prescribed ends are the old P ends. If a local system uses only designated contacts, every test in this proof remains on those contacts. If the application also keeps further choices, its P-end maximum can be used to upper bound B and its P-end count includes all the tested prices. The complementary cut \(x<\text{cut}<y<z\) uses [repeated three rails §3](repeated_three_rails.md#3-two-different-y-options-at-each-x-site) provided a nonzero y,z change is available.

[Finite controls](check_repeated_three_rails.py) and [receipt](check_repeated_three_rails.txt) check the doubled-rank order, tie and split classes, separation of blocks and the inversion arithmetic. They do not verify the inductive price bound or certify an asymptotic physical conclusion.
