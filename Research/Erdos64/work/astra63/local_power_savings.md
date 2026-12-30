# Local price tests at a power of unrestricted size

30 December 2026 UTC. Written follow-up to [the extra-pole test](extra_pole_prices.md) and [power complements](arm_complements.md). Unlike an interpolation on a fixed-label projection, the tests here may use the entire x-to-apex menu of each successful fold, even if different prices land at **different** actual labels. Only one price can be used from each support in a physical test.

## 1. Data

Use actual disjoint path pieces of total n sites in a finite simple dyadic-free graph of order at most the one-defect minimum. There are f path pieces and h actual labels in H off them, with the label count strictly below the minimum. In particular one can cut a realized rail at all on-rail labels before taking the pieces. At distinct sites i on these paths take station menus \(A_i\) of positive physical prices. Each price gives a genuine simple path to one actual H label, missing the path pieces and all labels internally, with private open supports across different stations. Thinning to one conflict color is allowed before the test. Let L bound the number of powers used as Q below. The applications have \(L=O(\log m)\).

## 2. A local two-sided price count

For an integer \(J\ge1\) consider stations at a chosen dyadic Q, allowing \(Q=1\), with the signed displacement set
\[
                     D_i=\{r\in[-J,J]\cap\mathbb Z:
                                      Q+r,Q-r\in A_i\}.
\]
Within this one Q test, delete \(O(Jh)\) stations. Then
\[
                         \sum_i |D_i|\le n+2Jf.                  \tag{1}
\]
Thus after \(O(LJh)\) total losses from a list with one chosen Q per station, the number admitting at least b such displacements is at most \(L(n+2Jf)/b\). The charging scale is J, not Q. In particular the power can be much longer than the entire rail. One can even use distinct centers on one station in different Q tests and take the union bound.

Indeed place all \(i+r\) on the integer line of that piece. If \(i<j\) and \(i+r=j+t\) then
\[
                       (Q-r)+(j-i)+(Q+t)=2Q .
\]
This actual path between labels has open interior off H. It gives a forbidden simple cycle if the labels agree; its length is at least three. Greedily take a maximal family of disjoint closed horizontal intervals of these conflicts, over all the pieces. Their lengths are at most \(2J\). Since they all have true price \(2Q\), parallel pairs between different labels or a dyadic in the projection lift to a dyadic. Hence at most \(2h\) such intervals occur by the usual [fixed-power projection](first_bare_rung.md#2-low-rank-cuts-out-independent-initial-pieces). Remove stations in each chosen interval enlarged by \(2J\) on either side. All remaining placements are distinct, proving (1).

## 3. A one-sided progression

Assume a chosen power Q belongs to \(A_i\) and that station i also offers
\[
                     Q-\{j l: a\le jl\le b\} \ \subseteq A_i
                                                                    \tag{2}
\]
for a step \(1\le j\le J_0\), with \(1\le a<b<Q\), common a,b. Assume integer parameters. For the stations thus covered, allowing at most L choices of Q,
\[
           \#\text{stations}
         \ \lesssim\ L J_0\big((n/b+f)(a+J_0)+J_0 b h\big).       \tag{3}
\]
No two-sided savings and no control far from Q are needed.

Fix Q and j. Cut the path pieces into bins of at most b sites. For one residue of rail coordinates modulo j, two such starts in one bin at distance \(d\ge a\) give a genuine power at \(2Q\), using price \(Q-d\) on one and Q on the other. Charge a maximal disjoint family of their closed intervals as in §2. Its size is at most \(2h\). Removing within each bin all starts up to b steps of a selected interval costs \(O(bh)\) for this coordinate residue. In the surviving bins any two starts in that residue are less than a apart. There are at most \(1+a/j\) per bin. Sum over residues, steps and powers. In the special case \(a=1\) it suffices to have all nonnegative small discounts divisible by j. The lower endpoint need not be a multiple of j.

## 4. Charging short independent gains on a long witness

For an integer \(J\to\infty\), suppose a selected witness of price Q permits independently subtracting \(J^{.99}\) or more **different** positive gains of size at most J. This means all their subset sums can be subtracted, with all new prices staying in that station's actual menu. Then the number of these stations is
\[
                    O\big(L(n J^{-.17}+(f+h)J^2)\big).           \tag{4}
\]
The threshold for the local gains involves no comparison between the total price Q and the rail length.

Use the [small-step construction](unwinding_station.md#4-trading-a-small-price-loss-for-an-extra-logarithm). Here are parameters to justify its use without a logarithmic density hypothesis. Sort the distinct gains. Some full group of \(m=\lfloor J^{.70}\rfloor\) consecutive gains has width at most \(3m J^{.01}\), by summing the disjoint group widths. In its first half pair successive entries. At least \(m/10\) pairs have difference at most \(32 J^{.01}\) for large J. Hence a common positive difference j occurs on \(\gtrsim J^{.69}\) pairs, producing that many j-steps by taking one member of each. In the second half take a list in one residue modulo j within an interval of length \(cJ^{.69}\) for c sufficiently small compared to the last implicit constant. There are \(\gtrsim J^{.67}\) such positions by subdivision and pigeonholing. Couple the smallest with the largest and so on. These differences are multiples of j with sum \(\gtrsim J^{1.34}\) by distinctness. As in the cited calculation delete fewer than \(j^2\) couples, grouping by the lower member modulo j, to make the sum of lower prices zero modulo j. These losses are negligible and the second-family differences fit in the first progression's width. The resulting start costs at most \(mJ\) and the width is much larger than \(jJ\). Batch all gains outside the m-group in j's at a common residue, dropping fewer than \(j^2\). This extends the progression without gaps on its lattice. The initial total of the gains is at least \(J^{1.98}/2\); hence the progression covers all j-multiples between
\[
                   a=\lceil J^{1.75}\rceil,\qquad
                   b=\lfloor J^{1.95}\rfloor .
\]
The original price Q exceeds b by independence and positivity. Apply (3) with \(J_0=\lceil J^{.02}\rceil\) to get (4).

As one application take the station family of [the extra-pole test](extra_pole_prices.md). A power prefix in an exact wing crossing at least \(4 J^{.99}\) nested unused alternatives of through size at most \(J/2\) meets (4). Indeed take consecutive pairs of such crossings. Omitting either whole pair removes twice a positive coordinate difference, at most J. The gains decrease strictly by nesting and are independent by [the prefix formula](unwinding_station.md#1-a-station-with-many-nested-choices). At most two crossing positions at the ends of the selected range need be lost for alignment with the pairing of the original formula. The longer ancestors remain unchanged. The test therefore also pays for deep winding restricted to a **small terminal subexpansion**, even when Q comes mostly from another part of the prefix.

For example \(h+f\le n/V\), \(L=V^{o(1)}\) and \(J=\lfloor V^{1/4}\rfloor\) give a loss \(O(n V^{-.04})\). The same calculation allows dyadic classes of J between fixed powers of V below \(V^{1/2}\), at an additional logarithmic factor. These are exclusions of many **local** options. They do not rule out power paths with only large discounts or sparse offsets.
