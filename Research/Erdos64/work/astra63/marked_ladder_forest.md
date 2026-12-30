# No matching of expensive short returns next to sparse label access

30 December 2026 UTC. Written argument using [mixed ladders](mixed_score_ladders.md), [spaced links](sharp_even_word.md) and [joint donor comparisons](donor_forest.md). The receiving labels may lie **on the chosen rim**. The core of the argument is to count the labels on an entire upper tail of designated prices before testing individual dyadic classes.

## 1. Statement

Use [the mixed maximizing rim](mixed_rim_access.md#1-the-escape) C in a qualified top rigid opening below the one-defect minimum N. Use arbitrary logical degrees. Write \(A=V(C)\) and \(m=\Theta(M)\) as before. Fix a positive integer r. For an arbitrary set Y of actual logical sites, take disjoint arms from different sites x of \(A-Y\) to Y. Each is a logical path of at most r edges with open interior off \(A\cup Y\). We require only disjointness **except for possible reuse of the final sites**. The whole slots are available at their true prices, with no cap whatever. Call x a start.

Take a matching of proper C-ears of at most r logical edges, including tip disjointness. Require each to have one tip within r rim steps of a start. The ear's price p is the sum of its slot maxima. For \(2\le H\le T=\lceil M^{.95}\rceil\),
\[
           \#\{\text{such ears with }p\ge H\}
                   \le C_r\big(|Y|+M H^{-1/100}\big) .          \tag{1}
\]
Include the fixed top-opening data among the dependencies. In particular if \(|Y|=o(M)\), the prices are tight by count on this part of a matching. We do not require arms and rungs to be disjoint in the input. A specific arm may meet even the open interior of its own designated ear.

This is a statement about **matchings** of ears. It is not a bound on the arm prices at a repeated on-rim label. It also permits a matching of costly chords far from every start.

## 2. Preparation

We may work with large H. Drop first all ears meeting Y, at most \(|Y|\). Drop those using any slot of maximum above T. By [the return cut](clipped_routes.md#4-global-physical-consequences) this costs \(O((1+M/T)^2)\), fitting (1). Every retained price is at most \(rT\), and the score is at least p. The selected expensive ears each have a nonbare slot for large H.

Assign a nearby start to each one. Split the list at bounded loss into families with different starts in each, since a position can be used at most \(2r+1\) times. Also separate into two families according as the destination \(y\in Y\) of that arm is on C or not. For a given family draw a conflict if an arm hits any site of an ear of a **different** record. The outdegree is at most \(r+1\) since the ears form a matching. Coloring by degeneracy separates this into boundedly many conflict-free families. Keep each separately. In one such family:

* the arms are disjoint off their final sites, their starts are distinct and their interiors avoid C,
* an arm can meet its own assigned ear but no other, and
* except at \(O_r(|Y|)\) further losses a direct C edge need not be used as an arm, since each on-rim label has at most two such incidences.

All arguments up to this point cost only a constant factor on the right of (1). In the rest work within one final family.

## 3. A price-tail bound on the number of busy labels

For every sufficiently large D at most \(rT\), take **all** remaining records of price at least D, regardless of the number of higher price classes. We claim, for a fixed integer \(k_0=k_0(r)\),
\[
       \#\{y:\text{at least }k_0\text{ records at }y
                                  \text{ in this tail}\}
                              =O_r(M D^{-1/100}).                \tag{2}
\]

Apply the [ladder theorem](mixed_score_ladders.md) to this entire matching. At a loss of \(O(M D^{-1/100})\) records, there are \(O(M D^{-1/100})\) ordered ladders on mutually disjoint rail intervals. Ignore records within \(100+r\) ranks of their ladder ends. This costs the same order. The assigned start x of each survivor is then on the tip's rail with at least 90 ranks of margin. Use the common rank coordinates, interpolating strictly along both rails. On any interval of length 100 in rank on one ladder the number of these starts is bounded in terms of r alone, since each is within r steps of a distinct rung tip on that rail. For example there are at most \(2(104+2r)\) candidate tips. Choose \(k_0>2(104+2r)+2\). Charge every label losing even a single such tail record in these exclusions to the stated loss. We need only count the other labels with at least \(k_0\) records.

**Labels off C.** For each such y choose two starts, on different ladders or separated by at least forty ranks on their common ladder. This is possible by the bound on starts in one rank interval. Join the two arms at that one y, producing a proper link between the two starts. Links for different labels are disjoint.

**Labels on C.** Use only **one** arm for each such y, from a start whose ladder does not contain y, or whose rank is at least forty from y on the common ladder. Again the choice is possible by the bound on starts. It is a proper link, disjoint from all other selected links. In particular no path is required to pass internally through an occupied y.

Orient each link from one of its chosen starts. Thin its sources to separation at least 100 in each ladder at a bounded factor loss. For each link consider the list of original rungs it touches. There are at most two, since only its own assigned ear or ears can be touched. Thin once more to ensure the rungs removed for any one link are not within forty ranks of any other retained source. Indeed the directed conflicts for this test have bounded outdegree by source spacing. Omit all touched rungs for the impending comparison.

After trimming the ends if necessary and renumbering, every retained source still has margin at least six, and the spacing of the sources is at least six. In the forty ranks on each side of a source only its own removals can occur. Consequently any destination on the same ladder still has rank distance at least five. All open link portions miss the remaining rungs and C. We can therefore use the [ordered-link bound](sharp_even_word.md#an-ordered-ladder-application) with \(O(M/D)\) rungs available on any one simple circuit, by the score bound. This bounds the surviving links by \(O(M/D+M D^{-1/100})\). It proves (2), counting at most once **per label** and without paying at all for the sizes of the arms.

Drop the \(k_0\) largest-price records at each label **once**, at cost at most \(k_0|Y|\). For the remaining records in any one dyadic class \([D,2D)\), their set \(Y_D\) of used labels consequently satisfies
\[
                                |Y_D|=O_r(MD^{-1/100}) .        \tag{3}
\]
It would be insufficient to count only labels that originally repeated inside that individual class.

## 4. Reducing to a large high-ratio slot

Fix the bounded donor of [donor trimming](donor_trim.md#setup), of order v, minimum a and ratio \(R_0=v/(a+1)>2\). It exists when any nonbare slot occurs. Use the [two price classes](logical_heavy_order.md#1-two-classes-of-true-slots). A slot e is high-ratio when \(p_e\ge2R_0 d_e\) for its true minimum \(d_e\); every other slot above an absolute threshold has an actual interval of excess at least \(\beta p_e\) for fixed \(\beta>0\).

Except for \(O_r(M/H)\) records, every ear of price \(p\ge H\) has a high-ratio slot of maximum at least \(\alpha p\) for fixed \(\alpha>0\) depending only on r and the constants above. Otherwise all its high-ratio maxima sum to at most \(r\alpha p\). The below-threshold costs on the path are bounded by a constant times r. Use the positive intervals elsewhere, taking all remaining costs at minima. For sufficiently small \(\alpha\) and large H this gives an actual ear interval of excess at least \(\beta p/2\).

Such ears have summed price \(O(M)\). Take the multigraph of C and those ears regarded as single edges, unweighted for this step. Use the rim at true minima, in total at most \(K=O(M)\). Each circuit is realizable by physical substitutions and thus on any one circuit the sum of the stated positive excesses cannot exceed its rim charge. Indeed the summed genuine interval would otherwise reach a dyadic. Take a uniform even edge set and split into edge-disjoint simple circuits. Every edge is a nonbridge and has probability one half of appearing. Sum the inequalities and take expectations as in [the original chord calculation](logical_heavy_order.md#4-all-large-chords-of-class-p). This pays the indicated total. An ear closing with a single rim edge creates no duplicated physical edge since the simple opening rules out parallel bare steps.

## 5. A forest on the actual labels at each scale

Fix one dyadic class \([D,2D)\) of the remaining ears, and apply [the ladder theorem](mixed_score_ladders.md) again to **just this class**, with threshold D. Discard \(O_r(MD^{-1/100})\) ears and obtain at most that many ladders. Every retained rung has its assigned start on its own rail within r logical steps after dropping end neighborhoods as before. Discard at most \(O_r(|Y_D|)\) further rungs to avoid any assigned interval from tip to start that meets a label of \(Y_D\). Cut both rank lists wherever a rail meets a label in \(Y_D\). This costs only \(O_r(|Y_D|)\) new parts and losses, since all rail intervals are mutually disjoint. An explicit way is to discard tips on either rail within \(r+2\) ranks of the coordinate of such a label, then split there. All the retained assigned starts and rung paths can be used without visiting any of the class labels except at actual arm ends. The labels of other classes do not need to be avoided.

On each remaining list take groups of a fixed large number n of retained rungs in order, with gaps of \(2r+4\) unused rungs between groups. Also leave \(r+2\) at each end when needed. The number of rungs is at most \(O_r(n)\) times the number of groups plus \(O_r(n M D^{-1/100})\). The constant n will be fixed independently of D.

Connect the assigned **starts** at the first and last members of a group by a logical path. Skip the first and last \(r+2\) members and traverse **all** remaining interior rungs successively, omitting at most one to get the required endpoint rail. Walk forward along the current rail between switches, using also the short initial and final rail portions. The unused margins ensure every intermediate tip lies strictly between the endpoint starts in rank. Group supports are disjoint. The arms of both endpoints can now be used. Even an intersection with the endpoint's own rung causes no conflict, since neither of these two rungs is used.

There is now one record per group, with two prescribed labels as endpoints. Its passage uses at most \(2r+nr+L_g\) logical steps, where \(L_g\) is the total number of horizontal C steps used. Since \(\sum L_g\le m\), discard \(O(M/D)\) groups so \(L_g\le D\) for the others. This also permits arbitrarily large gaps in the retained order.

In each traversed rung reserve one high-ratio slot of maximum at least \(\alpha D\) as in §4. Let U be the sum of the reserved maxima and V the sum of their minima in this group. Then
\[
                          U-R_0 V\ge U/2,\qquad
                    U\ge(n-2r-5)\alpha D .
\]
Each reserved maximum is at most \(2D\), with a unit change and ordinary excess cardinality at least a fixed positive fraction of its maximum by [linear cardinality](linear_terminal_unbounded.md). Thus the [uneven sumset estimate](uneven_sumsets.md#an-uneven-sumset-test) gives a true interval with lower at most \(V+C_3D\) and upper at least \(U-C_3D\), for an absolute \(C_3\). Take n large enough that the interval exists and that its endpoints \(l_g,b_g\) satisfy
\[
             b_g-R_0l_g>(R_0-1)(2r+nr+D)+3v                    \tag{4}
\]
for every sufficiently large D. Indeed the left side is at least \((n-2r-5)\alpha D/2-(R_0+1)C_3D\). Choose n first, then the threshold on D.

These records form a **forest** on \(Y_D\), counting loops and parallel pairs as circuits. Otherwise use a single simple circuit of the records. The installed traversals form one genuine simple logical circuit because no other label is visited and all arms and rail supports are private in this test. The path at a loop has distinct arm starts and a nonempty connecting section between them. All full slots can be used at true prices, independently. Treat every slot **outside the reserved ones** by unpacking its raw terms and true units, wherever it lies on the circuit. Their units minus raw count are at most the sum of the logical length bounds on the right of (4). The support order can keep all these raw interiors and the chosen simultaneous maximum on the reserved slots, with the actual joins. Apply [the general donor inequality](donor_trim.md#a-version-independent-of-slot-boundaries) to the entire circuit with the sum of the reserved intervals. This contradicts (4) summed over its records. The proof permits the reserved slots to be separated by arbitrary genuine flanks.

Consequently the number of groups is at most \(|Y_D|\) besides the discards. Including (3), all losses and the constant n, the class has \(O_r(M D^{-1/100})\) members. Summing this over the dyadic classes gives (1). There is no logarithm of M multiplying \(|Y|\).

## 6. Use in a line limit

On any sequence with \(|Y|=o(M)\), a positive density of disjoint bounded-length true ears of uniformly diverging price is therefore impossible at bounded rim distance from such private access sites. The proof covers on-rim destinations by using **one** arm at those destinations to count the labels. A second use of the same destination in the forest test is possible only when its original C visit has been removed from all the chosen rail sections. These two different tests need not and do not coexist on one cycle.

The [finite controls](check_marked_ladder_forest.py) and [receipt](check_marked_ladder_forest.txt) test the rank charges, the two orientations of the arm at a rim destination, and the disjoint terminal traversals. They do not certify the linked comparisons or the limiting assertion.
