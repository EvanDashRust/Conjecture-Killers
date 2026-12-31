# Linear ordinary crossing counts with arbitrary positive rung prices

31 December 2026 UTC. A nonlinear descent in the **ratio of the menu size to the number of rungs**. The cost allowance grows at most geometrically down the descent. The menu ratio drops much faster. We use [the four-region proof for power rails](power_rail_count.md), including its order and sumset inputs, but no pair condition on the prices in the new count.

## 1. Statement

Take two disjoint paths X,Y with a specified end on each. In their coordinates take m additional rungs with all X tips distinct and all Y tips distinct. Rung interiors avoid the two rails and one another. All lengths are positive integers; equivalently one may work with subdivisions or specified physical realizations. No maximum, minimality or forbidden-cycle condition is required.

Write K for the number of different ordinary lengths of simple paths between the two specified ends in this union. Write Z for the largest sum of **rung prices alone** used on a simple path between the two ends of X in the union. For \(m>0\),
\[
                   \frac K m \ \ge\
           \frac{10^{-64}}{(1+Z/m)^2}.                         \tag{1}
\]
In particular \(Z=O(m)\) gives a linear count of actual ordinary lengths. One may reverse either choice of specified end in K. The Z test does not require keeping any part of Y as a second track during its measurement.

Two billing observations are useful. A list monotone in the two rail orders, increasing or decreasing, allows an X-end path using an even number of its rungs, all but at most one. Take consecutive pairs in X order, replacing each X interval by the two rungs and the Y section. These Y sections are disjoint in either order. Also for several sublists with disjoint closed coordinate ranges on **both** rails, their Z values sum to at most Z. Indeed one may trim their rails to their two hulls, and simultaneously replace the disjoint X sections. The order of the Y hulls is immaterial.

## 2. A descent step

Put \(\epsilon=K/m\) and \(b=Z/m\). Assume
\[
                 \epsilon\le 10^{-64},\qquad
                 b\sqrt\epsilon\le 10^{-8}.                   \tag{2}
\]
Then \(1/m\le\epsilon\). Discard rungs of price below \(D=\epsilon^{-1/2}\). At a single fixed price there are at most \(K/10^{-14}\) records by [the equal-price case](power_rail_count.md#1-statement-and-the-only-pair-test). Indeed the pair condition there holds trivially at each common price. This costs at most \(10^{14}\sqrt\epsilon\, m\) records in all. We retain over half. In the retained system **any** monotone sublist has size at most
\[
                       T=1+Z/D\le10^{-7}m .                    \tag{3}
\]
All later menu calculations still give legal paths of the original problem with the discarded rungs unused.

Use [the ordered endpoint lemmas in the power-rail proof](power_rail_count.md#2-set-up) on this list. In particular orient X from its prescribed end and orient Y suitably to obtain four successive collections \(F_1,F_2,F_3,F_4\), each with at least \(5\cdot10^{-4}m\) members, on disjoint ranges in those orders on both rails. Their working graphs use their own two ranges and the indicated rungs. Let J span from the two beginnings of \(F_2\) to the two ends of \(F_4\).

Within any one collection F we can use the pivot blocks from the same lemmas. They are in strict order on both rails. Each pivot is first in X and last in Y, or the reverse, among its own block. Let \(T_i\) denote its other records. With t pivots,
\[
                  t+4\sum_i |T_i|\ge |F|.
\]
The pivots form a monotone list, so \(t\le T\) and \(\sum |T_i|\ge10^{-4}m\). In particular we do not need to deduce a bound on the number of pivots from one-rung prices.

We will produce one or more nonempty smaller instances with total size at least \(10^{-5}m\), with summed crossing menu sizes at most \(2\cdot10^5\epsilon^{3/2}m\), and with summed X-end bills at most Z. They retain the same distinctness and privacy conditions.

## 3. When the specified Y end is last

Let A be the menu from first X to last Y in \(F_1\). Let B be the menu between the two Y ends of J. All concatenations in a translate of \(A+B\) are actual simple paths with the required ends: join the working intervals along Y with the fixed outer tails on X and Y. We show
\[
                             |B-B|\ge10^{-5}m .
\]

Use the blocks in \(F_3\). Drop blocks with fewer than two partners. The dropped partner count is at most t. Take alternate remaining blocks, selecting at least half the remaining partner mass, with a spare intervening rung between successive selected blocks.

Within one selected block reverse both orders temporarily if necessary so the pivot f goes from X coordinate zero to the last Y coordinate v. Let u be the X range length and write \(x,y,p_e\) for the coordinates and price of a partner e. Use two lists of choices
\[
                U_e=p_f+v-y+p_e+u-x,\qquad
                V_e=x+p_e+v-y.
\]
The first goes on f, back on Y to e, across e and forward to the end of X. The second goes along X to e and across to finish on Y. Undoing a reversal by traversing a path backwards is permitted. The entry and exit rails for each family are fixed. The paired differences are \(u+p_f-2x\), hence all distinct, regardless of the individual variation in either list.

Use all the U families, connecting by rail sections with a switch at a spare intervening rung as needed, using also \(F_2,F_4\) at the ends. This places a translate of the sum of their sets inside B. Do the same separately for V. Taking the difference of these translates gives
\[
                |B-B|\ge1+\sum_{\text{selected }i}(|T_i|-1)
                             \ge10^{-5}m .
\]
We used the elementary integer sumset inequality and the lower bound on retained mass. No strict pair inequality was invoked at a pivot.

By [the two-summand bound](power_rail_count.md#2-set-up), \(K^2\ge |A|\,|B-B|\). Thus \(|A|\le 10^5\epsilon^2 m\). Use \(F_1\) alone for the smaller instance.

## 4. When the specified Y end is first

Take A to be the sums of lengths of pairs of disjoint paths from the two first sites to the two last sites in \(F_1\), in either pairing, allowing a trivial path. Take B to be the crossing menu between the two first sites in J. Again a translate of \(A+B\) consists of actual paths: use the two disjoint paths in \(F_1\) and join their far ends by the B passage after the two fixed rail connectors.

For coordinates \(x_e,y_e\) of a rung put \(\lambda_e=x_e+y_e+p_e\). When \(x_f<x_e,\ y_f>y_e\), the paired swap has signed decrease
\[
            \Delta(f,e)=x_e-x_f+y_f-y_e-p_e-p_f .
\]
A zero decrease is allowed. In \(F_3\) scan by increasing x. Apart from the running maxima in y, which form a monotone list of size at most T, take for e the earlier f of maximum y. Using a fixed g in \(F_4\) and the coordinate sum c of the first sites of J, one has
\[
         \lambda_e-c,\quad \lambda_f-c,\quad
                              \lambda_g-c-\Delta(f,e)\in B .
\]
The last route uses the two disjoint tracks swapped by f and e and closed by g. The first two prices plus the negative of the last give \(2(x_e+y_f)-\lambda_g-c\), strictly increasing along the scan of nonmaxima. Thus \(|2B-B|\ge10^{-5}m\). By [the three-term bound](power_rail_count.md#2-set-up),
\[
              K^3\ge |A|^2|2B-B|,\qquad
                    |A|\le10^5\epsilon^{3/2} m .             \tag{4}
\]

Use the pivot blocks in \(F_1\), now **without deleting any zero decreases**. For each nonempty \(T_i\), prescribe the ends for its crossing so that the pivot itself and an arbitrary such crossing with the fixed short outer rail tails give disjoint paths through the block. For a pivot from first X to last Y the crossing is from last X to first Y. The partner tips avoid both pivot ends. Write \(K_i\) for its ordinary crossing count. Whole block choices concatenate independently in either pairing. Therefore
\[
                        |A|-1\ge\sum_i(K_i-1).
\]

Here the singleton blocks need care. In axes directed **from the two prescribed ends of the partner problem**, a singleton crossing menu means every one-rung length \(\lambda_e\) is equal. If three records 1,2,3 in X order have their Y coordinates strictly decreasing, there is also a simple crossing on these three rungs. It goes to 1 on X, crosses, goes from 1 to 2 on Y, crosses, goes from 2 to 3 on X, crosses and finishes at the first Y site. Its length is
\[
                    \lambda_1+\lambda_3-\lambda_2+2p_2.
\]
This differs from the common value. Thus a singleton menu forces the partner list to split into at most two increasing lists in these local axes. For example color each record by the longest decreasing subsequence ending there.

On the larger of these two lists, a simple X-end path costs at least \(D(|T_i|/2-1)\) on rungs alone. The X-end bills sum across blocks even after undoing all local reversals. Hence the singleton blocks together have at most \(2Z/D+2t\le4T\) partners. Discard those blocks. At least \(10^{-5}m\) partners remain, and on them \(\sum K_i\le2(|A|-1)\) by (4) and \(K_i\ge2\). These partner lists are the smaller instances, proving the promised bounds.

## 5. Completing the descent

Among the smaller instances in either case there is one of size \(m'\) with parameters
\[
            \epsilon'=K'/m'\le10^{11}\epsilon^{3/2},\qquad
                     b'=Z'/m'\le10^6 b .
\]
Indeed the first inequality fails on total size at most \(2\cdot10^{-6}m\) and the second on at most \(10^{-6}m\) by the sums in §2, with the zero-bill case automatic. The size is positive and strictly smaller than m. Under (2) we have \(\epsilon'\le\epsilon^{5/4}\) and \(10^6\epsilon^{1/8}<1\). Thus \(b'\sqrt{\epsilon'}\le b\sqrt\epsilon\) and (2) is inherited. This would give an infinite strict descent of positive integers. In particular the two conditions in (2) cannot both hold. This proves (1).

Only common-price sublists used [the earlier pair-condition theorem](power_rail_count.md#1-statement-and-the-only-pair-test). The inverse inequalities used real concatenations of disjoint choices, and the signed three-term set was not claimed as a menu of physical passages. The statement at this point assumes **distinct tips on both rails**.


## 6. A cutoff version

In a sequence with \(m=\Omega(H)\), \(Z=O(H)\), there are \(\Omega(H)\) different crossing prices whose **rung part** costs at most \(H/8\). Prices here still count the entire physical crossing, with the two specified ends. There is no restriction on the largest single price.

Fix a sufficiently large constant l depending only on the constant in \(Z=O(H)\). Form \(3l\) disjoint rectangles of size \(\Omega_l(H)\) ordered on both rails, with X directed from its specified end and Y directed suitably. Indeed first take \(r=(3l)^2\) rectangles mutually disjoint on both axes. Split each order into \(8r\) groups of nearly equal ranks and retain cells with at least \(m/(128r^2)\) records. The retained cells have at least half the mass and choosing one excludes at most \(2\lceil m/(8r)\rceil\) by requiring different rows and columns. Then use the monotone subsequence bound on the two orders of the chosen rectangles.

Use the middle rectangle of each successive triple as a test, retaining the other two as guards. Take a crossing of maximum rung bill in each test rectangle, from first X to the end of Y nearest its originally specified end. If this is last Y, keep the through crossing. If first Y, split at the **furthest X site** on the crossing and retain whichever portion has larger rung bill. Read it starting at first X or first Y accordingly. Extend from the splitting site to last X on X. These extra steps meet the retained portion only at the split, by the choice of site. We have a passage from a first site to a last site carrying at least half the bill in either case.

The selected passages all fit on a single X-end path. Whenever entry is on Y, switch from X to Y at a rung of the left guard. Whenever exit is on Y, switch back to X using the right guard. The guard and test ranges are disjoint in the two chosen orders, so all intervening turns are private and the path is simple. This is the [alternating-rectangle test](affordable_power_matching.md) with separate guards.

The sum of the l maximum crossing bills is therefore at most \(2Z\). Some whole test menu costs at most \(H/8\) in rungs. Its X-end bill is also at most Z by fixed extensions on X, so (1) gives linearly many different prices there. Extending the original test crossings by fixed tails to the prescribed ends proves the assertion. No successive same-side crossings are concatenated.

[Independent finite checks](check_unpriced_rail_count.py) and their [receipt](check_unpriced_rail_count.txt) cover orders through six, variable prices, same-side splits, the signed identity for inversion blocks, decreasing triples and the descent constants. They test routing and numerical steps separately from the induction.
