# A cut with a second destination, repeated on both destination rails

31 December 2026 UTC. This is the cut analogue of [the tripod count](tripod_rails.md), with a different choice of the auxiliary rail. Only the starting sites must be distinct. The two other sites can each be shared among arbitrarily many records. All tests use actual simple paths. Distinct transits of one record are alternatives and never need to be compatible with one another.

## 1. A signed through count on two rails

Take disjoint paths X,Z and rungs between them, with distinct X tips, Z tips allowed to repeat. Interior supports are private and have no rail visit. Use positive prices and coordinates on X denoted by x. At a fixed Z tip require separately injective \(x+p_x\) and \(x-p_x\). For three groups with strictly separated hulls, in the same order after orienting both rails suitably, use the two outer groups as guards and take m rungs in the middle. The set B of X-to-X prices between the extreme X ends has
\[
                              |B-B|\ge c m .                    \tag{1}
\]
Any one entry or exit can be changed to the corresponding Z end using an additional guard outside the tested range.

Indeed apply the [ordered blocks and U,V calculation](priced_two_rails.md#specified-end-last-on-y) with **private** interiors. A linear number of pivots gives independent changes in successive triples because the first two consecutive changes less the outer one give twice the middle price. Otherwise compare the two lists in each of the retained alternating blocks. With the pivot from \(X_0\) to \(Z_q\), final X coordinate t and a partner at \(X_i,Z_j\), the paired difference is \(p_f+t-2i\). The path returning by the second rung is still simple when \(j=q\), using that vertex of Z exactly once. Thus each additional partner in this block gives a different paired value. When adding the difference sets it suffices to subtract one per tested block. To be explicit, use the first alternative if there are at least m/100 pivots. Otherwise the ordered blocks have at least (m−m/100)/4 partners in all. Retain the heavier alternation of nonempty blocks. The total subtracted units are at most m/100, which leaves a fixed positive fraction of m. No variation in a one-partner block is assumed. Connect the U choices separately from the V choices, using a skipped block for changes of rail and the outer guards at the ends. Distinct blocks have strictly separated Z ranges even under ties by [the reverse-X tie convention](priced_two_rails.md#order-tools). The differences add in \(B-B\), giving (1). The same proof is valid when a rung is one chosen turn in a private record with an unused third contact.

In fact (1) holds on the full two rails with m rungs, without the separated-group assumption. If one Z site carries a fixed positive fraction, use two of its rungs on X as a detour, fixing the first X tip in the list and varying the later one. The prices differ by one of the two injective signs. Otherwise the [separated groups](priced_two_rails.md#order-tools) exist.

## 2. Three rails

Take three disjoint rails X,Y,Z. There are m private records, each with one site on each rail, all X sites distinct. In each record allow at least one actual passage per pair of these three sites, avoiding the third and all other rail visits. Arbitrary internal overlaps between the three alternatives in one record are allowed. Require (1)'s two injectivities separately at each Y and each Z site for the designated passages from X to that rail. No test on the Y-to-Z price is needed. Let K count the different lengths between a specified X end and a specified Y end. Then
\[
                              K\ge c_0 m                         \tag{2}
\]
with an absolute positive constant. Y and Z may be exchanged.

A linear tie at Y pays directly by single crossings. At a linear tie at Z, fix a Y-to-Z passage of one record there and vary the X-to-Z entrance in every other tied record. Since the two supports meet only at the Z site on this use, the resulting prices are distinct. Thus we may assume that both maximum tie counts are below a fixed small fraction of m.

Take **six** groups of size at least \(\nu m\) for some absolute \(\nu>0\) in strictly disjoint ranges on all three rails, orienting X from its specified end and Y,Z suitably so that the group order agrees. This is the [tuple selection](tripod_rails.md#tools-and-small-selections), closing each rail bin at a sufficiently small fixed fraction of the mass and never splitting a tie. For example use \(10^5\) as divisor, tie threshold \(10^{-6}m\) and bins of load at most \(2\cdot10^{-5}m\). Discard cells of mass below \(m/(4(10^5+1)^3)\); at least three quarters remain. Greedily choose more than \(5^4\) cells with distinct bins on each rail since each choice costs at most \(6\cdot10^{-5}m\). Sort by X and apply the ordinary monotone subsequence theorem twice.

Use induction on m as in [three rails](tripod_rails.md#three-rails), with \(c_0\) sufficiently small for bounded m. If the specified Y end is last in the chosen orientation, use the first group for the inductive crossing from first X to last Y. Switch from Y to X in the second group, use groups 3,4,5 for the X-to-X signed count (1) **on X,Z**, and switch back from X to Y in the sixth group. If the specified Y end is first, use groups 1,2,3 in (1) on X,Z, keep Y straight on the return, and make the inductive crossing in the last group from first X to first Y. No use of a signed count on Y,Z has been made, since both of those rails could have repeated tips. All joined choices are simple: each joins two consecutive disjoint group ranges, and the Y return in the second case is separate from the whole X,Z test.

In either orientation the full menu contains a translate of \(A+B\), with \(|A|\ge c_0\nu m\) by induction and \(|B-B|\ge c\nu m\). Thus \(K^2\ge |A||B-B|\) by [the sumset inequality](tripod_rails.md#tools-and-small-selections). Choosing \(c_0<c\nu^2\) with slack proves (2).

## 3. Two different Y options at each X site

In a two-rail problem between X and Y, keep one distinct X site x per record. Its two Y sites \(y<z\) are different within the record, but can be repeated without restriction between records. As in §2 assume the three alternative transits. At each Y site the chosen prices from X give the same two injectivities, across all records using that site in either role. The y,z passage in the record must give a nonzero change from the Y interval. For the number K of paths' different lengths between specified ends of X and Y we have
\[
                              K\ge c_1m                           \tag{3}
\]
with an absolute positive constant.

Use the induction of [the two-rail tripod proof](tripod_rails.md#arbitrary-tripods-with-two-x-feet), with the following changes. A large tie on Y already gives the result by (1)'s two signs. Thus divide X,Y into sufficiently many constant-load bins as before, keeping Y ties. If linearly many Y pairs split bins, fix those two bins on a linear subfamily. The X crossing to the nearer bin with the other bin auxiliary is exactly §2 and gives (3) by original outer leads. Otherwise select sufficiently many separated ordered groups in the two axes, taking whole records with both Y tips in the same bin. In each group orient X from the prescribed end and orient Y according to the order of groups. Write \(\nu>0\) for a small absolute lower bound on the fraction in each group.

If Y's end is last, use induction in the first group and (1) on the next three groups with one chosen Y endpoint per record. The latter gives an X-to-X signed count with the necessary Y entrance and exit via two more groups as in §2. This proves the desired bound by the same inequality. If Y's end is first use the usual A and B. Here A is the sum-of-two-paths menu for disjoint passages, in either pairing, between the left and right sites on the two rails in the first group. B is the menu between the two left sites of the remaining groups. Concatenating gives a translate of \(A+B\) since the B path joins the far ends of the A layout.

### The B contribution

Have \(|B|\ge c_1\nu m\) by induction. We also have \(|3B-B|\gtrsim m\). In a middle group scan x in increasing order. When the earlier maximum z strictly exceeds the current y, use the earlier X-to-z and the current X-to-y joins in the [inversion signature](tripod_rails.md#arbitrary-tripods-with-two-x-feet), with a fixed later closing join. This gives \(2(x+z_{\rm previous\ max})\) in \(3B-B\) up to fixed shifts. The values strictly increase. The Y intervals of all other entries have disjoint interiors, in order. Vary them independently on Y by their prescribed nonzero y,z turns, keeping X straight and using the later closing join. Even endpoint coincidences between consecutive intervals work, as only one original Y position is then visited. The true B prices from this second experiment pay the remaining entries.

### A split set in A

Suppose in a given block of A, t of the records have their y,z on opposite sides of one **strict** common split. Then the difference of the two-track totals in this block has at least \(c_2 t\) members, for an absolute \(c_2>0\). If the lowest y occurs in at least a quarter of these records, use the highest-Y arm at the first X of this tied list, and the common low tip on a later X as a strict inverted partner. This is an actual swap of the two tracks. The prices are distinct by the signs at the common low tip, giving the bound after decreasing \(c_2\). Otherwise take one y-to-z passage at that lowest y for the Y track. It frees the whole low range strictly above that y and below the split. On X use all the remaining records with strictly higher y's as alternative joins to just that freed range. Section 1 gives a linear difference count **on X**. The Y track remains straight except for the one fixed passage. The X alternatives never visit a high Y site, and the fixed passage does not touch X. This proves the claim without a requirement that all y's or z's in the block be distinct.

### The A contribution

Rank the two copies of each X tip consecutively and rank Y contacts in their order, breaking ties by **decreasing X**. Within an X pair take the reverse Y order. A simultaneous reversal maintains the tie rules. Repeat the [whole-pair displacement selection](grouped_linear.md#keeping-entire-pairs-in-a) with X,Y interchanged in the geometry. Explicitly let d be the largest absolute displacement of any matched rank. Each Y tie has size at most \(d+1\) because its occurrences have reversed X rank order. When \(d\ge16\), reverse if necessary to use a pivot of X rank a and Y rank \(a+d\), and take d partners of strictly later X rank and earlier Y rank. They have X ranks at most \(a+2d\) and Y ranks above \(a-d\). Keep all the corresponding pairs **whole**, including the pivot record. Their X ranks are in \([a-1,a+2d+1]\) and their Y ranks in \([a-d-1,a+3d+1]\). Recurse on pairs wholly below \(a-6d-10\) and wholly above \(a+6d+10\) in X ranks. Only \(O(d)\) records are removed and the resulting ranges are strictly separated even in actual Y coordinates by the tie bound. For smaller d take one pair as a block and clear 200 ranks each way as in the cited selection. The sum of d over the large blocks plus the count of the small blocks is \(\gtrsim m\).

Omitting the pivot record, a large block retains at least \((d-1)/2\) **records** with strictly later X than the pivot and some Y tip at or before its Y position. Separate these as follows, in the current orientation.

* If many of the records have a Y tip **at** the pivot Y position, split them by whether their other Y tip is earlier or later. In the earlier class, fix the last record in X order and its earlier Y tip. Every earlier record of the class can use the tied tip for a strict inversion against this fixed record. In the later class fix the first record at its later Y tip and use the tied tip at any subsequent record. In either case all totals are distinct by the two signs. A singleton is harmless since every block has at least two actual totals via a y,z change. Thus the ordinary menu pays this class up to an absolute factor.
* If both Y tips are strictly before the pivot's tip, use the pivot as one crossing with its X prefix and its Y suffix. The other path has exactly the inductive crossing problem on this class from the first Y site to the last X site, with fixed tails. All its X sites are strictly later and its Y sites strictly earlier than those of the pivot. Thus the ordinary block count is at least \(c_1\) times this class size.
* The remaining class has the strict common split at the pivot Y site. The preceding split assertion supplies linear **difference** count in its size.

In each block use the largest applicable class. Since even a single block admits a nonzero change, its excess count is at least half its ordinary count and at least one. The two-track totals on the disjoint ordered blocks add independently. The same holds for their differences by separate choices on two traversals. Hence either \(|A|\gtrsim c_1m\) or \(|A-A|\gtrsim m\), with coefficients independent of \(c_1\). As in [the original induction](tripod_rails.md#arbitrary-tripods-with-two-x-feet), use
\[
                K^4\ge |A|^3 |3B-B|\qquad\text{or}\qquad
                K^2\ge |B|\,|A-A|,
\]
respectively. Both contradict \(K<c_1m\) for sufficiently small fixed \(c_1\). A single record handles the bounded sizes after adjusting constants. This proves (3).

## 4. In §2 both prescribed rails can be the ones with repeated tips

One more orientation of (2) is useful. Prescribe ends of Y and Z, leaving X as the auxiliary rail. The same linear lower bound holds.

If the Y tie at v is linear, take one X-to-Z record as anchor. At least a fixed fraction of the tied X sites lie strictly to one side of its X site, after dropping at most one. From the prescribed Y end go to v, take the arm to a variable such X site, go along X to the anchored X site and take its arm to Z, finishing at the prescribed Z end. The anchor can be one of the tied records. Its X,Z turn avoids v. The two signs at v give distinct lengths since the variable portion lies on a fixed side. A large Z tie is identical.

Otherwise use six separated groups as before, this time in order from the prescribed Y end, with X and Z oriented in that group order. If the Z end is last, take an inductive Y-to-Z crossing in group 1, switch from Z to X in group 2, use the X-to-X signed test of §1 in groups 3,4,5 on X,Z and switch back to Z in group 6. If the Z end is first, switch from Y to X in group 1, use the signed test on X,Y in groups 2,3,4 and switch back from X to Y in group 5. Close by an inductive crossing from first Y to first Z in group 6 and keep Z straight on its way to the prescribed end. In either case the signed test still has a distinct X coordinate and the required signs at the other coordinate. The choices meet only at the prescribed joins. The same product inequality and choice of induction coefficient as in §2 finish the proof.

## 5. The two-X split test

Take two rails X,Z. Each record has two X sites x,y, with x distinct across records, and one Z site z. The y's and z's may be repeated but no y equals any x. Require the two sign injectivities separately at each y and each z on the arms from x. All three genuine turns are available as before within one record. Suppose the X sites split at a common cut into a first interval of x's and a second interval of y's, or the reverse. Require that every Z tie have size at most \(\delta m\) for a sufficiently small absolute \(\delta\), where m counts records. For the menu A of sums of prices of two disjoint through paths from the two left ends of X,Z to their two right ends, in either pairing, we have
\[
                              |A-A|\gtrsim m.                    \tag{4}
\]
A reflection of both rails permits taking x before y.

If one y supports a linear fraction of the list, use just the X-to-y turns, holding Z straight. The X changes are distinct by the sign at y. The separate hypothesis about Z ties is needed because Z lies on the other track. Otherwise obtain five groups by the tuple selection of §2, ordered by x and in one order or its reverse in the y and z ranges.

When the y order agrees with x, use the signed test of §1 on the two separate X ranges, with the last group available for a final switch. The X path goes from the beginning of the low range to the end of the high range, so its outer tails fit on X and Z stays untouched. This yields (4).

When the y order is reversed, take a pivot in the first group. Its x is left of the last group's x range and its y is right of that group's y range. If its z is earlier, use the pivot from Z on the left to X on the right, via y. The companion uses the three rails of the final group from the first X-low site to the last Z site. If its z is later, use the pivot from X on the left via x to Z on the right. The companion now runs from the first Z site to the last X-high site, with X-low as its auxiliary rail. In either case all three ranges are free of the pivot path and the outer tails are legitimate. The companion has a linear ordinary count by §§2 and 4, giving (4).

[Finite controls](check_repeated_three_rails.py) and [receipt](check_repeated_three_rails.txt) check the doubled-rank order, tie and split classes, separation of blocks and the inversion arithmetic. They do not verify the inductive price bound or certify an asymptotic physical conclusion.
