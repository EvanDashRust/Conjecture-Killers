# Pass 476 — Transfer the repeated-label approach and long-ear counts using nearly linear prices

29 December 2026 UTC. Major new written input: Mabel's [nearly linear prices](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/nearly_linear_prices.md) proves
```
    K <= C M log^4(2M),       R <= C M log^C(2M),
```
without either raw V or W, where M is the greatest opened logical circumference and K,R are the greatest true minimum and maximum circuit prices. This closes the earlier superlinear-minimum parameter obstruction by the deep plain subtree and palette depth argument (the subpower price ratio gives too few colors). The absolute bound on M itself remains open. We use the new result to eliminate the lingering average bin-minimum price problem in [Pass 473's adjustable projection](Pass-473-Addendum.md) not by assuming the former linear mean, but by paying an explicit polylogarithmic cost. We also extend the new price cut to the actual ring roots, resolving the old class-P bridge exception at this higher global price input, and isolate exactly where the remaining long-window proof still requires one-apex growth/gcd.

Every result here is a written consequence of the cited inputs, which include earlier comparison and computer-assisted dependencies. No Lean or numerical absolute ceiling is claimed.

## 1. Actual enclosure and the high-price cut, including former bridge exceptions

Write L=ceil(log_2(2M)); constants may enlarge the absolute exponent C. Work in an actual ordinary derivation below N, or in the family of such derivations for the genuine bivalent minimum's primary or triangle-deleted block ring. In all comparisons use the actual physical expansion and no virtual closing cost. For multiple actual roots take the same upper bounds M,K,R across their derivations. The new near-linear theorem applies uniformly to each ordinary body strictly below N, so these common upper bounds obey the announced inequalities. All physical cycles within a root have price at most R. The logarithm of all bounded physical path prices is O(L) by [polynomial pricing](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/polynomial_logical_prices.md).

In a **proper opening**, every actual terminal route has maximum price at most R: close it by the true parent circuit through the incoming slot, including genuine flanks. The ten-cycle covering theorem used in [nearly linear prices §4](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/nearly_linear_prices.md#4-removing-even-the-serial-bridges) therefore bounds every simple logical path's full weighted price by 5R/2, bare and nonbare slots alike.

For a root block with a genuine exterior in the actual one-defect ring, the improved marker-to-marker price estimate [Pass 473 (9)](Pass-473.md#6-improvement-to-the-entire-genuine-defect-ring-order-ledger) is O(R L^2). This applies because all other ring blocks are actual independent ordinary menus; the exterior unit charge is at most three. Cycles of the completed rigid opening either avoid its marker and cost at most R, or become these actual terminal routes when the marker is removed. The same ten-cycle covering theorem then proves

    sum of full prices on every simple logical path
        <= U,   U=O(R L^2)                         (1)

in the ring roots as well. No claim that the auxiliary marker itself is an actual edge is used. For proper openings keep the sharper constant 5R/2.

For a union of q disjoint base paths and a positive cutoff J, subdivide every slot of true maximum >J once for the calculation only, marking its midpoint. Every simple path in the subdivided graph has at most 2+U/J marked sites by projection to the original simple path and dropping the possible two end pieces. Apply the [weighted return-core cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/weighted_return_cut.md#finite-statement) with no exceptions. A cut of O(q(1+U/J)^2) vertices suffices. Replace a deleted midpoint by either of its original ends; every surviving return path would have subdivided avoiding the old cut. Every edge of a return core belongs to an actual path between distinct surviving base sites by the usual disjoint first-hit property, with trivial hits allowed. Thus

    at cost O(q(1+U/J)^2), the remaining return core is
    completely free of prices >J.                 (2)

For a single logical rim, open it as one base path. Taking the absolute exponent b with R=O(M L^b), at J=ceil(sqrt(M) L^(b+a+3)) for any fixed a>0 the cost in an enclosed ring root is O(1+M/L^(2a+2)); a proper opening uses the sharper power of L in Mabel's theorem. In particular the remaining high-price serial bridges in Pass 475 are removed, including the old trapped-label case, without charging high-degree labels as if all their incident slots were cheap. Pass 475's M^(2/3) cutoff and trapped exception are superseded by (2) at this stronger price input. The cut says nothing about the prices of approaches to the removed sites or about the absolute bound on M.

With the real ring order ledger of [Pass 473 (10)](Pass-473.md), the genuine bivalent branch has

    N <= 3+O(R L^3) 3^R
      <= 3+O(M L^(b+3)) 3^(O(M L^b)).               (3)

It is a size ceiling expressed solely in the logical circumference, with unevaluated constants, applying to the actual whole minimum rather than one isolated ordinary body. We still need an independent upper bound on M. We do not impose the ordinary-body comparison on the zero-defect cubic minimum at its full order N.

## 2. A full unrestricted count of long adjustable approaches to off-rim labels

We transfer the entire **count (3)** in [three-scale cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/three_scale_cut.md#a-count-of-long-adjustable-approaches-to-off-rim-labels), without V or W, on a longest actual logical cycle C of M steps. No claim yet that all its later station/fold arguments transfer.

Use a family of genuine approaches from distinct sites of C to a set Y of h labels **outside C**. Supports are disjoint except for their final labels and avoid C except at the indicated starts. Each offers a simple logical path of length at least Q_0 and a possibly different logical path using a nonbare slot, on the same private support. Then for Q_0>=2 and large M,

    # approaches <= O(h L + M Q_0^(-2/9) L^10).     (4)

Here and below all cardinalities are logical, not physical. Only the true bin minimum bill, not a signed interval on each slot, is used in the proof.

Discard singleton labels, costing h. At a repeated label any two long approaches concatenate to a genuine logical ear on C. Maximality of C bounds its length by the shorter cyclic span of its tips. Thus the greatest available logical length of each repeated-label approach is at most M. Partition these maxima into dyadic shells [D,2D), with D>=Q_0/2. Within a shell, further discard labels having fewer than 16 occurrences, costing at most 15h per shell. For small D one can use the trivial count M; assume D at least a fixed absolute cutoff when forming bins of D/128 sites.

Partition C into q=O(M/D) vertex-disjoint bins of at most D/128 sites. In this shell a label appears at most once on any bin, since two of its long paths through the label would have length at least 2D and their shorter cyclic span would be less than D/128. If two labels occur on the same bin pair, their order on the two bins reverses in cyclic C order: otherwise use their two independent long concatenated ears, reverse the middle, and replace the two short gaps with a strictly longer logical cycle. In particular two labels cannot both occur on three bins. The same four-ear test in three-scale cut shows that bin pairs occupied by at least four labels form a noncrossing simple graph, hence every subset of q' bins spans at most 2q' heavy pairs. This is purely logical geometry, not a test of through prices.

Fix one multiplicity class m<=k<2m, m a dyadic >=16, where k is a label's occurrence count in this shell. Choose each bin independently with probability 1/(2m). A label succeeds when **exactly** two of its occurrence bins are selected and their pair is not heavy. There are at least binom(k,2)-2k possible such pairs because the heavy graph is noncrossing. Thus its probability of success is at least

    (binom(k,2)-2k)/(2m)^2 * (1-1/(2m))^(k-2) >= 1/64.

Keep one successful label per occupied pair, losing at most a factor three. On its two selected approaches concatenate using the active option on one side and any permitted path on the other. The resulting ear has at most 4D logical steps, uses a nonbare slot, and is private of every other retained ear, including the tips. Their projections are simple across the selected bins, not merely a multigraph.

Let q_s be the number of sampled bins and B_s their summed **true minima**. Their expectations satisfy

    E q_s <= q/(2m),       E B_s <= K/(2m),

because the unrefined bins partition subpaths of the original actual cycle, whose total minimum is at most K=O(M L^4). We do not assume this bill is O(M) or that the mean price of a random selected bin is independently bounded. Apply [Pass 473's full adjustable projection](Pass-473-Addendum.md) to the retained ears with a *fixed*, preselected threshold H=C_0 D L^4. Its bound (1) there gives

    O(q_s L^2 + (q_s+B_s/H) H^(7/9) log^(14/3)(2H)).

Here the logarithm of the true path maximum is O(L), in the actual derivation or genuine enclosed root by (1). Taking expectations is legitimate directly because the expression is linear in q_s and B_s. Multiply by O(m), first to recover successful-label count and then the approaches (each label supplies <2m of them). For this multiplicity class we get

    O((M/D)L^2+(M/D+K/H)H^(7/9)log^(14/3)(2H))
       =O(M D^(-2/9) L^8).                           (5)

The explicit log exponent before rounding is 28/9+14/3=70/9<8. Summing over at most O(L) multiplicity classes and O(L) length shells gives (4), including an intentionally conservative extra logarithm in the dyadic-scale sum. The h L term pays the low-multiplicity labels. The argument does not use a graph of artificially duplicated occurrences to invoke the one-defect comparison; the only artificial projection is that already licensed by Pass 473 for the adjustable count.

This recovers the degree-free repeated-label **long adjustable approach** estimate needed at the first two cuts of three-scale cut, with a fixed extra power of L absorbed by their separated subpolynomial scales. The remaining station access conclusion still invokes other physical signed-growth inputs; (4) is not a proof of the whole three-scale theorem under no raw assumptions.

## 3. Light bin pairs of long ears have the required bound

Again use the actual M-cycle C, with pairwise vertex-disjoint proper logical ears of lengths in [D,2D). Divide C into bins of D/128 sites as in [long ear windows](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/long_ear_windows.md). Every ear connects different bins by logical maximality. Call a pair light if its multiplicity in the family is at most three. Choose one ear per light pair. For ears with a nonbare slot apply the same fixed-threshold Pass 473 projection, now with all q=O(M/D) bins and total minima <=K. The result is

    # active long ears on light pairs <= O(M D^(-2/9) L^8).      (6)

There is no raw interval assumption. The same estimate works for the second type in [all long ears](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/all_long_ears.md#two-kinds-of-adjustable-alternatives): actual bare alternatives with the same tips, a bounded finite difference menu of gcd one or two, and private supports across different ears. For this type just fix H=C D L^4, refine the C bins by their minimum-price coordinate into groups of diameter H before applying the existing finite-menu adjustable projection (as used in that note). Their number is O(q+K/H)=O(M/D). Every allowed bare variant has actual price at most 2D+O(1) for the fixed menu bound, and its private variation lifts on the original rim. The projection gives the same (6), with a constant depending on the fixed menu. This claim for bare alternatives needs **both** their bounded menu and the stated gcd; a completely rigid bare ear is not automatically adjustable.

The division into light and heavy pairs is independent of physical prices. If the long-ears proof needs all ears on light pairs, the nonbare and adjustable-bare counts can now be run entirely without V/W using near-linear K.

## 4. A direct full-ear bound on the largest logical scales

There is a second unconditional estimate not restricted to light pairs or variable ears. Let k proper ears of logical length at least D have pairwise disjoint supports including their C tips. Open the original C as a path. Order the ears by first tip, and compare the second-tip permutation. By the elementary monotone subsequence theorem there is an increasing or decreasing sublist of length at least sqrt(k). A decreasing sublist is a nested ladder and a single simple path can weave through all of it. An increasing sublist can be grouped at earliest remaining right endpoints as in [the one-base count](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/weighted_return_cut.md#a-weighted-count-on-disjoint-base-paths); within each group a monotone traversal uses at least half its ears, and the hulls of alternate groups are disjoint. Join the more numerous parity of group traversals along C. It gives a single actual simple path using at least a quarter of the monotone sublist. The path's full physical price is at least D per used ear.

Use the genuine path maximum U of (1) (or the sharper proper-opening bound), yielding

    k <= O((1+U/D)^2) = O(M^2 L^(2b+4)/D^2)          (7)

for an enclosed opening and D<=M. Indeed all the selected ears' actual choices and original rail slots occur simultaneously in the simple path. There is no use of an artificial cycle through the marker. Thus for

    D >= M^(9/16)

the right-hand side is at most O(M D^(-2/9) L^(2b+4)), since D^(16/9)>=M. This supplies the sought upper count of **all** long ears on sufficiently large power scales, including rigid bare ears and heavy pairs, without one-apex signed growth or V/W. It does not suffice at the subpolynomial logical scales in the separated-scale theorem; the exponent 9/16 is not an absolute cutoff.

## 5. The exact remainder of the heavy-bin proof at smaller scales

In [long ear windows](https://github.com/EvanDashRust/Conjecture-Killers/blob/6b2fbe5990dac555d41218934a1f5b0bb4249dfd/Research/Erdos64/work/astra63/long_ear_windows.md), all steps from the initial reversal and noncrossing heavy graph through the cut S, distinct off-rim components, actual label contact and ordered hull construction are purely logical and support-based. They can be retained without raw intervals. The successful folds in the final physical construction still omit almost all rim sites and compare below N, so the real fixed-power projection at any one price has the old O(|S|) budget (O(|S| L) over the powers by polynomial pricing). No requirement about V occurs in these order checks.

Two uses of a linear price bill can also be paid without V:

* If a selected component on a window has a same-rail proper passage of physical maximum >B= floor(sqrt(D)/32), substitute such passages across disjoint hulls into the original C. The result is one actual physical cycle of price at most R=O(M L^b). Thus at most O(M L^b/B) such components need be omitted, with no assumption on their raw menus. The extra fixed power of L is harmless at the original large subpolynomial scales.
* In packets of surviving ordered rungs, use fixed actual minimum choices on the two rail portions. The total available rail bill on one collection of disjoint rim windows is <=K=O(M L^4). Thus the number of packets having a rail bill >U (the rung price scale in the original proof) is O(M L^4/U). This replaces the former O(M/U) bound; the scale reserves in that proof dominate this fixed power of L.

Finally [Pass 474's donor-offset packets](Pass-474.md) replace both endpoint signed intervals by actual full ordinary chains with bounded charge, with independent finite order license as checked there. Hence no V/W remains in the *end-arm arithmetic*, and the additional color count is only O(L). The physical orientation bounds, given exactly the same upper bound B for proper same-rail passages and the same ordered hulls, use actual paths and do not invoke an interval predicate.

What is still missing for smaller-scale heavy pairs is an **unrestricted signed-size and gcd estimate on each full two-foot through menu of the successful folded component after deleting its apex**, as supplied by the one-apex count and difference rule in the V version. Neither near-linear prices nor (4)-(7) supplies that estimate. Likewise the small-positive-matching and bare return-patch steps of the full absolute M proof still need their own unrestricted transfer. The update here narrows the logical-circumference attempt to those precise local comparisons. It is not a proof of the entire conditional large-rim theorem without its hypotheses.

## Controls and status

The [controls](Pass-476-controls.js) independently check the bin-sampling probability lower bound, linear expectation formula, explicit logarithmic exponents, weighted path/subdivision cutoff arithmetic and the crossover at D=M^(9/16). [Receipt](Pass-476-controls.txt). They do not execute downloaded programs or formally check the signed activation, plain-subtree depth, price proof or the earlier geometric cut dependencies. The new K,R bounds are the major structural advance from Mabel; the deductions here transfer them to actual ring roots, long adjustable approaches, light bin pairs and the largest all-ear scales. No absolute M or numerical global vertex ceiling, unrestricted solution or new Lean closure is claimed.
