# Pass 780 — Additive trimming gives quadratic sphere-path bounds

1 January 2027 UTC. **Erdős #64 remains OPEN.** [Pass 779](Pass-779.md) found exact global cyclic descent with zero slot loss for two-track and compatible quarter-period configurations. Here we transfer its localization-and-completion argument back to ordinary **open sphere paths**, losing only a bounded number of slots at their ends, not a fixed proportion of their length. The resulting bounds for genuine period-two ancestry and four-period ancestry with at least three distinct names are quadratic in r rather than exponential. This is a general radial-layer theorem, independent of degree and order. We do not require a cycle or its closing edge.

## 1. Physical setup

Let a real simple path P consist entirely of sites at distance r from a root in a dyadic-free simple graph. Use consistent actual BFS parent arms. In a window of T complete slots of a dyadic period s, take two tracks at \(x_i=si\) and \(y_i=si+\Delta\), \(0\le i<T\) (translated by a fixed actual start), whose common ancestors a,b are incomparable and have heights \(h_A,h_B\ge1\) above the sphere. Their immediate-child names are \(A_i,B_i\), and \(H=h_A+h_B\). We keep the actual ordered pairs, and the disjoint-record crossing rule of Pass 779 §1: two disjoint actual segments with lengths adding to \(D-2H\) cannot have opposite pairs, for dyadic D. The intervening physical path sites from other tracks are retained, not removed.

## 2. Half-period additive descent

Assume \(\Delta=s/2\), \(s\mid2H\). Let D be least dyadic at least \(2H+2s\), \(M=D/s\), \(m=(D-2H)/s\ge2\). Assume \(T\ge24M\).

Exactly as in Pass 779 §2, use real short pairs \(F_i=(A_i,B_i)\) and long pairs
\[
 G_i=(A_{i+m},B_i),\qquad H_i=(A_i,B_{i+m-1}),
\]
only when all indices exist. If F contains no opposite pair, descent already holds throughout the window. Otherwise fix two opposite F anchors. All long records disjoint from both are crossed. There exist such records because the number of available G starts is \(T-m\), of which each anchor blocks at most \(m+1\).

If both crossed pairs occur among good long records, fix one of each. All four anchor segments together occupy at most \(2m+4\) complete slots in at most four intervals of the actual line. The complement has at most five runs, and \(T-2m-4\ge5(2m-1)\). Hence a clean consecutive run of \(2m-1\) slots exists. Its F pairs are diagonal and its wholly contained long G/H records crossed. As in Pass 779, steps m or m−1 along those slots require different binary states, but addition by m modulo \(2m-1\) realizes an odd cycle of such ordinary slot differences. Contradiction.

Thus all good long records have the one normal pair \((A_*,B_*)\). The G indices show that exceptional A coordinates outside the first m slots lie in at most two intervals \([a,a+m]\), one per original short anchor at slot a. Similarly exceptional B coordinates outside the last m slots lie in at most two intervals of span m. The unavailable first/last slots are kept as explicit boundary exceptions; they are not claimed to have the normal labels.

Any actual short record of price \(s/2\), in either orientation, cannot have both endpoint labels exceptional. Indeed at most \(3(m+2)\) of the \(T-m\) available G starts meet either of the two fixed F anchors or this short record. Our T bound leaves a real disjoint good G record, making a forbidden opposite-pair comparison.

Now restrict the **desired output** to the central slots obtained by deleting exactly \(10M\) slots at each end of the original window. If neither label is constant there, in particular each track has an exceptional site in that region. Choose exceptional x on A and exceptional y on B. The two short arcs incident to x exist and both have normal B labels. Their union I is a single line interval of length s excluding y. Choose the direction from y away from I: backward if y lies before I, forward if after I. For the three dyadic powers \(D_u=2^uD,\ u=1,2,3\), use actual long complements \(e_u=D_u-2H-s/2>0\). All lengths are less than \(8Ms\), so the chosen segments exist in the **original** window and avoid I. Their A endpoints lie at least M slots inside both original ends, because the B start was at least \(10M\) slots inside and the travel is less than \(8M\) slots. They therefore avoid the unavailable first m slots. The three A indices are separated by at least \(2M\); at most one lies in each of the two A exception intervals of span m≤M. Some long record has normal A and exceptional B, disjoint from either short record at x. The opposite pairs give the forbidden dyadic \(D_u\), impossible.

Consequently on the central slots at least one coordinate is exactly constant (indeed equal to its normal label in the opposite-anchor case). Replace its ancestor by that child. The common retained interval has
\[
                           \boxed{T-20M\text{ slots}.}       \tag{1}
\]
This is an additive bound, with no factor depending on radius in front of the desired surviving length. All long arcs may use the discarded margins; we only claim constancy on the middle slots for the **next** descent.

## 3. Quarter-period additive descent

Assume \(s\ge4\), \(\Delta=s/4\), \(H\equiv s/4\pmod{s/2}\). Let \(D_0\) be least dyadic at least s and strictly larger than H, \(M=D_0/s\). Assume \(T\ge80M\). Use the equal-price single orientation family at length \(d_0=D_0-H\), as in Pass 779 §4. All defining segments have length below Ms. Their starts cover a consecutive interval, with each coordinate sequence missing at most M slots at either original end; their coordinate indices are fixed shifts of their start slots.

If the family has no opposite pair, the constant coordinate already holds on every central slot at distance at least M from the ends. Otherwise fix opposite anchors. Outside the two intervals of possible intersecting starts, of spans at most \(2M\), every pair is crossed. If both crossed values occur outside, fix one of them; the other must occur within the start-neighborhood of that new anchor, a third span-\(2M\) interval. Thus there is a normal pair, and the actual A and B exception sets, separately, are confined to at most three translated intervals of span \(2M\) plus the at most M unavailable slots at each original end. The normal region exists because T≥80M.

For the two short orientations (price \(d_+=\Delta\) or \(d_-=s-\Delta\)), use complementary long lengths \(e_{u,\pm}=2^uD_0-2H-d_\pm\), \(u=2,3,4,5\). They are positive and congruent to \(d_\pm\bmod s\), exactly as in Pass 779 §5. Any actual short record of either type with both labels exceptional is forbidden: take its corresponding complement at \(u=2\), with length below \(4Ms\). At least \(T-4M-1\) long starts have both endpoints available. At most \(6(2M+1)+4M\) of those can have either label exceptional (the extra 4M counts both tracks' possibly unavailable end slots). At most another \(4M+2\) starts meet the short record. Our T bound leaves a real disjoint normal pair.

Retain the output core after deleting \(35M\) slots at each end. If both coordinates have exceptional sites in it, choose x on A and y on B. The two incident short records of x have normal B endpoints; their union I has length s and excludes y. Choose the physical direction from y away from I; this determines which of the two oriented complementary prices to use, and the corresponding incident short type at x. All four candidate long lengths are below \(32Ms\). With y in the core, these actual segments stay inside the original path window, and their A endpoints avoid the unavailable M slots at either end. They are separated on the line by at least \(4M\) slots, so at most three can lie in the three span-\(2M\) exception intervals of A. The remaining one has normal A and exceptional B, disjoint from the corresponding short record at x with exceptional A and normal B. This constructs the actual forbidden dyadic \(2^uD_0\).

Thus at least one coordinate is exactly constant on the output core. Descend its ancestor to the actual child and keep the common consecutive interval
\[
                            \boxed{T-70M\text{ slots}.}      \tag{2}
\]
No circular wrap, unavailable end slot, or previously discarded path segment is invoked as an edge.

## 4. Quadratic path-size consequences

**Period two.** For s=2 the half-period congruence is automatic for all positive heights, including mixed heights. Since H≤2r, we have \(M=D/2<4r+4\). Set \(M_2=4r+4\). If
\[
                        T\ge(40r+24)M_2,
\]
then at every one of at most \(2r\) descents, (1) loses at most \(20M_2\) slots and leaves enough for the next descent: even after \(2r\) applications there would be at least \(24M_2\) slots. Each step reduces the sum of the two actual heights by one, preserving incomparability, so some ancestor must reach height zero, which cannot be common to multiple distinct track leaves. Therefore a genuine two-track sphere path has fewer than \((40r+24)(4r+4)\) complete two-slots. Allowing incomplete ends, the number of physical path vertices has the bound
\[
               \boxed{p<2(40r+24)(4r+4)+2=O(r^2).}
\]
By the periodic ancestor argument of [Pass 692](Pass-692.md), this covers sphere paths whose actual lowest common ancestor height is odd: once the initial path is long enough for the two shifts, its two parity tracks have common children. They must differ, by the meaning of lowest common ancestor. The shift threshold is at most \(8r\), far below the displayed quadratic bound. This sharpens the earlier exponential two-track sphere-path cap of Pass 751, not merely its cycle special case.

**Three distinct period-four tracks.** With s=4, select three residue tracks with mutually incomparable common ancestors. As proved in Pass 779 §6, among every three residues some pair is eligible for half-period descent (opposite residues and equal height parity) or quarter-period descent (adjacent residues and opposite parity). This remains true after replacing one of the three chosen ancestors by its child. For half-period \(M<2r+4\); for quarter-period \(M\le r\). Use \(M_4=2r+4\) as common upper bound. If \(T\ge(210r+80)M_4\), then at most \(3r\) steps each lose at most \(70M_4\) slots and leave at least \(80M_4\) slots. The common contiguous interval survives all descents, so height zero on a multi-site track is again impossible. Consequently
\[
                 \boxed{p<4(210r+80)(2r+4)+4=O(r^2)}
\]
for paths with three distinct actual incomparable common ancestors on period-four tracks, including any top four-period palette with at least three distinct labels. After aligning the period there are at most six incomplete end sites; since the complete-slot bound is strict, the displayed +4 allowance is sufficient.

These explicit bounds are conservative. The key is that the price per ancestor step is O(r), not a multiplication of the remaining path length. This is a genuine polynomial improvement for the specified radial ancestry patterns. It is a theorem about actual physical paths on a sphere and hence can constrain more general layer components than a cycle-only theorem. It does not prove that all hypothetical counterexample balls exhibit those patterns.

## 5. Next obstacle

The two-node genuine four-period A,A,B,B and A,A,A,B palettes remain separate: lowering a single track with a shared old ancestor can make the two tracked ancestors comparable and the physical disjoint-passage premise fails. For larger periods, half/quarter arithmetic may not find a new eligible incomparable pair after descent. We must not treat the O(r²) bound as universal until these cases are closed. It is also not automatically a lower bound for volume growth of every ball: one needs a guaranteed amount of branching or forced long layer paths as the complementary obstruction.

[Controls](check_pass_780.js) and [receipt](check_pass_780.txt) verify 19,556 actual endpoint-safe margin computations and 20,000 exact additive induction budgets, including the clean-window and available-record inequalities. These controls check the deterministic geometry, not a graph-order census or an end-to-end Lean proof. No new numerical radius floor, unrestricted vertex ceiling, or full solution. Native Dot compute only.
