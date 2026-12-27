# A bounded gcd instead of a unit left step

This concerns the count of free choices in [exterior potential](exterior_potential.md) under a proposed **uniform bound C on the lengths of exact clean connections**. It does not prove that bound. Assume the logical descent and contact conditions of [slot signed](slot_signed.md), except that two-lead decorations need not be charged as exceptional. The following argument allows arbitrary bounded positive left and right movements. It gives a residue criterion and some sufficient local conditions.

## Windows in the actual ladder

Use a D,E chain with an inherited common fold and strictly increasing contacts x_i and y_i on two disjoint rails. The retained rung prices R_i are in [D,2D). Write l_ij,r_ij for distances on the two rails. As in the earlier proof,

                   R_i−R_j = l_ij+r_ij                   (i<j).

Only the inequality ≥ is needed between different windows. The rungs have disjoint interiors missing the rails and folded apex. Keep the earlier first three exempt clean choices after each bin change as guards. Split each remaining portion of a clean run into windows of 43 consecutive rungs, numbered 0,...,42. Charge at most 42 leftover rungs per portion. All advances **within** a window are positive integers at most C. Call the 40 links j→j+1 for j=1,...,40 the central links on each rail.

A single left-rail excursion crossing out at i and back at j yields exactly twice

                h_ij = R_i−l_ij = R_j+r_ij,             D≤h_ij<2D.

The normalized gains of one window include 0 and all h_ij. Choices in different windows are independent. Put g=gcd{h_ij}. Varying just j, or just i, gives

              h_ij−h_i,j+1 = l_j,j+1,
              h_ij−h_i+1,j = r_i,i+1.

Thus every central left and right movement is divisible by g, in particular 1≤g≤C. The same holds for the central R_i. Write q for the largest power of two dividing g, including 1. No congruence of the full rung menus is required.

## A grid with no residual gap beyond g

Take n≥D^.88 interior windows with the same g and the same Δ=l_1,2. Both range over a fixed finite set. Their normalized sums contain all multiples of g between O_C(D^1.8) and nD/2, for large D. One h_01 from each window is distinct, since h_01 lies strictly between R_0 and R_1 of that window. In particular n≤D.

Put s=ceil(D^.8). Use s windows with either h_01 or h_02. They give a progression of step Δ and width sΔ. In a second batch of s windows group h_01 by residue modulo Δ and consecutive bins of width s. There are O_C(D/s) bins including residues. In a bin of v prices pair the lower and upper halves in order, omitting the median. Activate exactly one member per pair. The differences are at most s and are multiples of Δ, so each extends the progression by the difference. Their sum in one bin is at least floor(v/2)^2. By Cauchy the total extension is Ω_C(s³/D)−O(s), exceeding any fixed multiple of D. The lower endpoint thus far is O(D^1.8).

Use Δ further windows to fill residues. Each window's gain set contains zero and generates the multiples of g modulo Δ. If addition fails to enlarge the accumulated residue set, the latter is invariant under all these generators and already contains the whole subgroup. Thus the Δ windows suffice. Each residue representative costs at most 2ΔD. The common part of the translates now contains a progression of step g and width exceeding 2D. Every remaining window extends it by at least D using 0 or h_01. This proves the assertion. The actual left-rail increments are twice that progression, with step 2g.

## Closing with bounded powers

For a window suppose we can choose a site x on a central left link and a path from x to the common folded apex, otherwise off the chosen left passage, having price a which is a power of two and satisfies

                         q ≤ a ≤ O_C(D^1.8).                 (1)

The passage through an exact link can be chosen separately before using a window as a closer. Its total length is unchanged. Require the spoke to miss the rest of the intervening ladder except for its own start. The interior of the link and its private decorations have this property.

If there were m≥D^.94 windows with such a choice on a D,E chain, retain the largest class with common g, Δ, a and left coordinate of x modulo 2g. These data have O_C(log(2D)) possibilities. Two extreme windows leave n≥D^.88 interior windows of this class for large D. The two closing spokes and the intervening left route give all integers in one residue

                           2a mod 2g

in a range from O_C(D^1.8) up to at least nD/2. The unchanged left distance is at most D. The upper-to-lower ratio tends to infinity. This residue contains arbitrarily high powers with a bounded gap between exponents. Indeed 2a is divisible by 2q and is itself a power. Multiply by powers of two congruent to one modulo the odd part of g. That odd part is bounded by C. A dyadic therefore occurs on one simple physical cycle in the common fold.

The same proof permits a fixed pair of bounded arm options in repeated windows. Use a reference point at each window entrance and include signed offsets to the selected contacts, negative on the earlier window and positive on the later. The two corrected costs must sum to a residue of arbitrarily large powers mod 2g. One may choose different routes or even different alternatives of one exact link in the two copies. Only these two far-apart uses need be simultaneous. There is no justification for testing the odd component of this congruence only modulo 2q when g has an odd factor.

If g=1, the grid gives all even increments directly. Use the shifted-power closures P_i−t_i of [exterior potential](exterior_potential.md), matching the powers and the bits of t_i plus the left coordinate, exactly as there. For m≥D^.94 windows of this type use a common Δ, A=ceil(mD/L²) for the closure comparison and O_C(L) groups after the two matchings, where L is the ambient logarithm. The extremes leave n=Ω_C(m/L) interior windows. Since D>L^200, D^1.8=o(A), A=o(nD) and n≥D^.88, the grid covers the required parity and size.

## Access to the common apex

There is a small extension of the earlier no-new-mark argument here. Keep the guards as above. A central link after its guard uses only elements inside the current clean piece. Any lost incidence or new internal mark since the first clean common fold in this D,E chain has an exit to a discarded open rail at an earlier paid cut in the chain. Just as for a later kept rung, take two preceding guard rungs at maximum prices, returning to the left rail after the second passage. Their endpoints have moved inward. Continue on the left to the start of the later link. Reach the exit start inside the connected link or one of its attached components, avoiding the rest of the route, then use the exit to the old discarded rail and finish along it. The new portion misses both guard rungs and the already traveled left rail, since the link lies strictly inside the chosen branch after the guards. The exit has no internal meeting with that retained task. This would exceed the earlier maximum below 2E. Thus the link interiors and decorations used here are available in the common fold, not just in separate smaller folds. Only genuine logical labels have been identified. No new slot is inserted at the apex.

## The low 2-adic cases

Use the following policy within each clean run. If an alternative ends the run before a next free choice, take it. Otherwise each alternative has a constant left connection to the next free choice. Take a unit connection whenever possible. If neither is unit, prefer an alternative with a bounded exceptional direct slot at a strict internal bivalent of its left connection. These are the V slots of [slot signed](slot_signed.md) whose menu contains no interval of excess at least four, with maximum at most T=max(J₀,4/δ₀). No exceptional-incidence charge is assumed here.

If g>1 there are consecutive nonunit central left movements. Some retained central left link must then have such a V. Otherwise at the middle junction both available outgoing nonunit links and the incoming one lack exceptional contacts by the policy. The local clean tests in [slot signed](slot_signed.md) make each a path with strict internal sites bare bivalent in the larger core. The three nearest neighbors violate the three-bivalent-neighbor test. The incoming and two hypothetical outgoing links all lie in that earlier clean node, so the test concerns one common fold.

The retained V can be reached on a through path since its base is in the exact terminal core. Its price set P+2 contains a dyadic by the fresh two-edge comparison, and the dyadic is at most T. Hence (1) holds whenever q≤4. The argument also works if q is larger and one of these available powers is at least q.

## Reflections at nested parallel parts

Here is a way to obtain an exact high residue without a high individual power. Work inside one central left link of exact length d. Fix a bounded V decoration at a vertex i inside a six-cycle, with the cycle split as two alternative length-three paths. Order i along a chosen path. Consider a chain of enclosing exact parallel parts, including this cycle. Put w_j for their widths, meaning their common through lengths, and a_j,b_j for the distances from their left and right poles along the chosen path to i. Then w_j=a_j+b_j. Both distances increase strictly with containment because both alternatives of a clean parallel part have only one initial and one final incidence. To pass a parent from either side, the other parallel alternative is disjoint from the chosen one except at its poles.

Normalize an approach to i by subtracting its direct distance and halving the excess. Start both sets A,B of such half-gains at {0}, for left and right approaches respectively. A parallel part has the following update, using the **old** sets on the right.

            A' = A union (b_j+B),       B' = B union (a_j+A).

Straight approaches between levels add no gain. To see the first update, one can traverse the unused alternative in full, then approach from the right. The cost before adding the inner half-gain is w_j+b_j, exceeding a_j by 2b_j. The reversed construction proves the second. Each such path is simple. The two approaches are used on distinct windows, so they need not be disjoint inside this formal calculation.

Put S=A+B. Then

    S' = S union (w_j+S) union (a_j+A+A) union (b_j+B+B).

Consequently later levels always allow an arbitrary subset of their widths to be added to a previously obtained sum. At a six-cycle the distances are 1 and 2 in some order. This supplies all of [0,3]. At its first enclosing part of width 5,6 or 7 the result is the full [0,3+w₂], for **every** distribution of its two positive flanks. This is a small check with a₁,b₁ equal to 1,2, substituting A={0,b₁}, B={0,a₁} in the preceding formula. In particular the otherwise missing 4 at width five is supplied. Subsequently whenever w_j≤1+Σ_{r<j}w_r, the old interval and its translate cover [0,Σ_{r≤j}w_r]. An easy sufficient condition is successive width increases of at most four. Through t stages the sum is then at least t(t+2). One can instead check the actual sumsets if the width condition fails.

Let c be any actual price of the bounded V at i. In two separated copies of this local data, take a right approach from the earlier window and a left one from the later. The two closure costs on top of the ordinary left distance between the two window reference points have combined signed correction

                           2c + 2s,     s in S.

Indeed the two direct distances, with the appropriate fixed outer portions, sum to the length of the link. This cancels exactly upon subtracting its length at the earlier end. More generally identical internal position offsets relative to the window reference points cancel. These approaches are entirely inside the two closing windows, no excursions there being required. The two windows need only agree on these bounded numeric data and the reference coordinates modulo 2g. There are a fixed finite number of choices when the link lengths and V maximum are bounded, including both ends of a possible reversal.

In particular it suffices that c+s is a power of two at least q. This uses the same progression of arbitrarily large powers modulo 2g as (1), including for an odd factor of g. The following numerical criteria are useful.

* At V the menu P+2 has a power a≥4. If a≥q use s=0. Otherwise S containing [0,q−4] suffices by taking s=q−a.
* The triangle cap of [unbounded group strands](unbounded_group_strands.md) supplies a price c=U−e, where U is a dyadic and e is 1 or 2. If the power in the first test is four, then P contains 2. In the latter case P cannot also contain 1. Otherwise two bivalent ends in a triangle could be removed, pruning their common neighbor if a leaf, contradicting the one-defect test. Therefore U≥8 in this case. Take s=e for U≥q, or s=q−U+e when U<q. Combining these observations, for q≥8 it suffices to have S containing [0,q−6]. More explicitly if a≥8 and a<q, use q−a; if a=4, use the triangle cap just described.

As a consequence **q=8 is handled without a bound on the hanging sizes**. A clean six-cycle with four strict internal bivalents must contain at least one bounded exceptional V, or the local length-three test of [slot signed](slot_signed.md) excludes it. The preceding criterion uses only the initial [0,3]. If there is no six-cycle, there is no W with at most one lead in an exact central link of length at least eight. Here is the local justification. Three consecutive decorated bivalents cannot have such a W at an end. Also no bare strand from a parallel pole to such a W through only bivalents is possible. Retain that parallel part, the strand and their decorations and move the last W lead as in [constant w2](constant_w2.md) to suppress the last base. The initial pole is repaired, all sites except possibly the other pole are full, and all cycles lift. Thus in a flattened series having a parallel factor, all W sites must be inside parallel factors. Descending to a pure arm, a W can therefore occur only on a path of length at most four. Four would give an octagon and three is the forbidden six-cycle case. Without W, the bounded-spoke count in the next section applies. The identical conclusion holds at larger q if every window with any such six-cycle contains one V satisfying the displayed nested criterion.

## A high-divisibility case without giant nested hangings

Suppose q≥8. Assume for this paragraph that in each central left connection all but at most one of the strict internal bivalent sites can be furnished with direct or hanging decorations of maximum at most C₁D^1.8, where C₁ is fixed. The number of exceptional **sites** here is counted on the whole core of that link, not only on a chosen rail. Every direct true slot in such a bounded link is uniformly bounded as soon as a second such decoration occurs, by closing their two routes on a bare path of length at most 2C in the common fold and applying the circuit bound. The issue is the logical hanging components, whose orders the bound on the bare core need not control.

Choose a route through the possible exceptional bivalent in each link. Use the [bounded spoke](bounded_spoke.md) assignment at every other strictly internal position. For a bivalent this is a direct or private power. For any other site use an unused parallel alternative of the exact series-parallel expression, remove its other endpoint and identify the present endpoint with the apex. That alternative has at least two internal bivalents and a single incidence at either end. Thus an opening of price two or a dyadic is forced by the merger. It avoids the other endpoint. Its boundedness follows because the exceptional site lies on the chosen route, so the unused interior has only bounded decorations. A simple opening uses at most one such decoration. Its bare part is bounded in terms of C, even using the crude order bound obtained by binary series-parallel recursion with bounded span. Different spokes are compatible except possibly the two uses of one unused parallel alternative, a matching. This invokes exactly the hypotheses of [bounded spoke](bounded_spoke.md) for the local assignment, allowing nonbare direct slots as hanging components.

Let l be the total length of the 40 links. The number k of assigned positions satisfies

                      l≥40g,        k≥l−80≥3l/4.

This allows one omitted position and one junction per link. If (1) fails, each power a_i is at most q/2. At its rail coordinate i write the two images

                         i+a_i,       i−a_i+2q.

A same-sign collision forces a cycle of twice the larger power, unless the two spokes are the exceptional pair from one unused arm. A mixed collision forces 2q with the same exception. Self-collisions are impossible. Within one exceptional pair at most one collision can occur, since same-sign collisions require separation less than q/2 and mixed collisions at least q. Thus at least 3k/2 distinct images occur, all in an integer interval with at most l+2q sites. But 3k/2≥9l/8>l+2q. This forces (1).

The same counting works whenever assignments of bounded power can be made on more than 2(l+2q)/3 positions with only the stated matching of possible conflicts.

## Consequence and limit

Constant windowing loses only a fixed multiple of the earlier exemption count. If every window satisfies one of these closing alternatives, the count and summation of the D,E chains in [exterior potential](exterior_potential.md) go through with constants depending on C and the fixed slot parameters. Otherwise the argument isolates chains with many windows whose central movements on **both** rails are divisible by sixteen and where the bounded-power or modular closure is unavailable. No claim that bounded lengths of constant cores bound their hanging decorations has been made. The no-W strand reduction uses the suppression argument in the separate [constant w2](constant_w2.md) analysis, reproduced above in the case needed here.

Run python -B check_window_gcd.py. It verifies the two-rail identities, residue generation, small actual sumsets of window choices, the collision count and the initial nested updates. See check_window_gcd.txt. All asymptotic estimates and transfers to actual folded systems remain written arguments.
