# A linear grouped two-rail count

30 December 2026 UTC. Written extension of [the grouped tree argument](priced_two_rails.md) by using [tripods](tripod_rails.md) and keeping two X positions together in the induction. This removes the power of the logarithm multiplying the tree count. It concerns ordinary individual lengths. We use the order and sumset arguments cited in those notes. No order comparison, degree bound, dyadic exclusions or bound on the sizes of the trees is required.

## 1. Grouped pairs

Let X,Y be disjoint paths with a specified end on each. Each of b sites on Y is the leaf of a tree with further leaves on X, no other rail intersections, and all trees mutually disjoint. Every X leaf occurs just once. In the same tree assume
\[
                            d_T(x,x')\le |x-x'|
\]
for X leaves, using coordinates along X. Count n X leaves. Put M equal to the number of different simple path lengths between the specified ends in the union. Then for some absolute \(c>0\),
\[
                            M\ge c(n-2b).                       \tag{1}
\]

Here is a more precise assertion. On each tree with Y site y choose pairs \((x_i,z_i)\) of X leaves, \(x_i<z_i\), with their closed X intervals mutually disjoint **within each tree**. Require that \(d_T(x_i,z_i)<z_i-x_i\). For m such pairs in total, \(M\ge\rho m\) for an absolute \(\rho>0\). This implies (1). Indeed group each tree's X leaves in their order into disjoint consecutive triples, using the outer two of each. Their distance via the middle leaf overcounts by at least two since that leaf is pendant, giving the strict inequality. At least \((n-2b)/3\) pairs result.

Two facts will be used about a tree. The lengths from a third leaf r to X leaves x and z differ by at most \(|x-z|-2\). Hence the single crossing lengths via a common y are distinct as the X leaf varies. Also in t pairs at a single y one can make at least t different strictly positive savings on X. Use the first X leaf of the first pair as initial site and its tree path to the last X leaf of any pair. The first saving is positive by hypothesis and they increase strictly by the same distance inequality. No such path uses y internally.

## 2. Four ordered groups

Prove the pair assertion by induction on m, with an absolute \(\rho\) small enough for all bounded initial sizes used below. Discard unused leaves and trim trees as needed. The hypotheses of a pair survive restriction to whole pairs with their original rail positions in any smaller rail box. Coordinates for X are read from its specified end. A simple path of either orientation can always be reversed.

For a counterexample no y can carry \(m/1000\) pairs, by the single crossing count. Partition X into at most 1000 consecutive bins by its \(2m\) feet, with at most \(3m/1000\) feet per bin for large m. Partition Y in its pair counts, preserving ties, into at most 1000 bins with at most \(2m/1000\) pairs apiece, ending a bin on first attaining \(m/1000\), with a possible short last bin.

If at least half of the pairs split across distinct X bins, fix two bins carrying at least \(m/(2\cdot1000^2)\) such pairs between them. No two chosen pairs can use the same y since their X intervals straddle a common cut. Each gives a tripod by keeping its minimal three-leaf subtree. These tripods are disjoint. The [three-rail estimate](tripod_rails.md#three-rails) on the two bins and Y, with the necessary initial X portion fixed, contradicts \(M<\rho m\).

Otherwise keep only pairs within one X bin. Discard bin pairs carrying less than \(m/(4\cdot1000^2)\) pairs. At least \(m/4\) remain, with each bin on either axis incident to at most \(3m/1000\). Greedy selection gives at least ten disjoint bin pairs. A monotone subsequence gives four groups \(F_1,\ldots,F_4\), of at least \(\eta m\) each where \(\eta=1/(4\cdot1000^2)\), in that order on X and in one order on Y. Both X feet of each retained pair are in its X range. Distinct groups have disjoint trees since the Y ranges are disjoint.

Whenever a translate of \(A+B\) is physically attainable we may use the [sumset inequalities](tripod_rails.md#tools-and-small-selections)
\[
            M^2\ge |A|\,|B-B|,\qquad M^4\ge |A|^3\,|3B-B| .    \tag{2}
\]
Signed expressions are used only to count, never as path choices.

If the specified Y end is last in the group order, use the first group from first X to last Y for A, and the last three groups for B from first Y to last Y. These concatenate, with fixed flanks, and induction gives \(|A|\ge\rho\eta m\). Use the signed count in [specified end last](priced_two_rails.md#specified-end-last-on-y) with one X leaf from each pair of \(F_3\) and the two flanking groups as guards. More explicitly, apply the second order lemma there with t pivots in strictly disjoint ordered blocks. If \(t\ge\eta m/100\), independent nonzero changes on successive disjoint pivot triples already give a linear number of lengths. Otherwise the pivot blocks have at least \(\eta m/8\) additional records. Across alternating blocks keep the larger mass. For a pivot f from coordinate zero on X to the last Y site of its block and a moving leaf at coordinate i, the two local routes U,V in that proof have difference
\[
                  p_f+r-2i\quad\text{or}\quad p_f+r-2i-2h_i ,
\]
with r the X span. Only at equal y does the second expression occur. Here \(h_i\) is common initial tree length from y. Its change between two moving X leaves is bounded by their tree distance minus two, so these values are strictly decreasing. For equal y the U route uses the direct tree path between X leaves. The local difference set has cardinality at least half the number of additional records, keeping the larger of the two lists. In adding these sets the one-unit losses total at most t. The surviving mass was at least \(\eta m/16\), so these losses still leave a positive multiple of m. This needs no separate variation at singleton blocks. Using the intervening pivots and outer guards gives \(|B-B|\ge c_1 m\), with \(c_1>0\) absolute. This proves the contradiction by (2), choosing \(\rho\) small enough.

## 3. Specified Y end first

Use A for the totals of two disjoint paths through \(F_1\), from both first sites to both last sites, in either pairing. Use B for any path between the first X and Y sites of the remaining three groups. Include fixed rail portions between groups whenever needed. Joining the two ends of either A layout by the path for B gives a translate of \(A+B\) physically. In particular neither tree contacts nor a prescribed matching across \(F_1\) are reused. Induction gives \(|B|\ge\rho\eta m\) by using \(F_3\) alone.

### Signed prices in B

Use \(F_3\), with a fixed closing crossing in \(F_4\). For two X leaves \(u<u'\) with Y sites \(v>v'\), the two crossing lengths and the two-track exchange followed by that closer give \(2(u'+v)\) in \(3B-B\) up to a common shift, by [the tripod identity](tripod_rails.md#arbitrary-tripods-with-two-x-feet). The trees are different. This requires no condition on the sign of the exchange.

Scan first feet \(x_i\) in increasing order. At a strict drop below the preceding maximum Y site, use a preceding maximizing first foot. The values \(2(x_i+v_{\max})\) increase strictly. The remaining records have nondecreasing y. In that list, each group of r equal values of y contributes at least \(r-1\) positive savings by using X between its first and each subsequent **first foot**. For \(r\ge2\) the second foot of the very first pair lies strictly between its first foot and the next first foot. It ensures strict saving by the pendant argument. These X intervals for different groups are disjoint. The changes thus add on X before the fixed closing crossing, so \(|B|\ge 1+\sum (r-1)\).

Retain just one record per distinct y from that nondecreasing list. If its first foot is before a preceding second foot, use the maximum preceding second foot as the later X site in the inversion identity. The values are now twice the sum of that maximum second foot and the current y, again strictly increasing. On the remaining records the X intervals are disjoint, so their individual nonzero changes add on X before the fixed closer. The two Y ties counted above concern different paths than these later tests. In total
\[
                              |3B-B|\ge\eta m/4.                 \tag{3}
\]
This just uses \(|3B-B|\ge|B|\) and counts each of four classes by a separate experiment.

### Keeping entire pairs in A

We detail the extension of [the displacement selection](tripod_rails.md#a-displacement-selection-keeping-the-two-x-feet), including ties in Y. Work within \(F_1\), recursively. Rank every X foot and give each y as many copies in the Y ranking as it has X feet, **breaking ties in decreasing X rank**. The two Y ranks of any pair are consecutive by disjointness in each tree. If d is the largest absolute displacement between corresponding ranks, the X ranks of any pair differ by at most \(2d+1\). Also every y accounts for at most \(d+1\) ranks. Indeed the first and last of r equal Y entries have X ranks in the opposite order and separated by at least \(r-1\), whence \(2(r-1)\le2d\).

For \(d\ge16\) reverse both rankings if needed to obtain a pivot X foot of rank a with corresponding Y rank \(a+d\). There are at least d later X feet at earlier Y ranks. Select d. They have X ranks at most \(a+2d\), and Y ranks greater than \(a-d\). Keep the entire pairs containing them, along with the entire pivot pair, as one block. All these X ranks lie in \([a-2d-2,a+2d+2]\) and Y ranks in \([a-d,a+d+1]\). Recurse on pairs wholly below \(a-6d-10\) in X rank and those wholly above \(a+6d+10\). Only \(O(d)\) pairs are removed from these calls, by the bound on separation of the two feet. The X and Y ranges are both strictly separated from the retained block, in order, including strict separation of the actual y sites by the tie bound. For \(d<16\) take one pair as the block, clearing 200 X ranks each side of its first X rank before the next calls. This costs \(O(1)\) pairs and has the same separation. Ranking reversals are undone in inserting each block. The total charge of the ordered blocks, d for large ones and one for small ones, is therefore at least \(c_2 m\) for some absolute \(c_2>0\).

A large block contains at least \((d-1)/2\) further pairs with one X foot after the pivot and Y site no later than the pivot's. One of the following classes has at least \(d/10\) pairs.

* At the **same y as the pivot**, all the pairs use one tree. Vary the X track alone by the direct tree paths in §1 and leave Y straight. This gives at least \(d/10\) actual two-track totals, without visiting the Y leaf.
* At **strictly earlier y** and with both X feet after the pivot X rank, use that pivot's X-to-Y crossing for one track with its X prefix and Y suffix. For the other track apply induction to these pairs, entering at initial Y and leaving at final X. Extend by the necessary initial and final rail segments. The Y sites used in that induction all strictly precede the pivot's, and the X sections are strictly later. Thus the pivot tree and its rail portions are disjoint from the companion. We obtain at least \(\rho d/10\) actual totals.
* At **strictly earlier y** with X feet straddling the pivot position, the pairs have distinct y by their within-tree disjointness. Use the [signed split-family lemma](tripod_rails.md#a-split-family-for-the-two-track-count) on the disjoint minimal tripods, with their X feet split at the pivot. This supplies at least \(c_3d\) elements in the difference of the local two-track totals for an absolute \(c_3>0\). Here no pivot crossing is needed.

Every block, even a small one, has at least two actual totals. Use a strict X change inside one pair and keep Y fixed, or keep both rails fixed. All block totals add independently up to translation, in either track order, because their X ranges, Y ranges and tree sets are disjoint. Summing the contributions minus one and using that each local count is at least two, we get
\[
                        |A|\ge c_4\rho m
                           \quad\text{or}\quad |A-A|\ge c_5m
\]
for absolute \(c_4,c_5>0\), by taking the class with at least half the total charge. The first alternative contradicts \(M<\rho m\) by (2) and (3). The second uses \(M^2\ge |B|\,|A-A|\) and the inductive bound on B. All constants other than \(\rho\) can be fixed first, since the order selections, same-tree tests and split-family lower bound use no inductive coefficient. This finishes the induction.

## 4. Contact form

At any cut of a longest path P, assign some X sites to off-path components which also have at least one assigned Y site, keeping all assignments distinct. For each component choose one such Y site. Take a spanning tree there together with one incidence at each assigned X site and that Y site. Its tree distance between any two X leaves is at most their separation on P by longestness. Thus the number of assigned X sites across the cut is at most \(M/c+2b\), where b is the number of straddling components. Reflect for the Y count. Any crossing path between the two specified outer ends is an actual simple terminal path in this subsystem. No term for the cost or volume of a component has entered. This assertion permits different Y choices on reflection. It does not allow distinct component trees in (1) to use the **same** Y site.
