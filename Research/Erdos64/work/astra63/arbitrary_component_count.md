# One prescribed foot in each of many full components, on any path

31 December 2026 UTC. This is an extension of the full-component part of [linear terminal counting](linear_terminal_unbounded.md). It removes the assumption that the reference path is longest for this part. It does not charge an arbitrary number of feet per component. The length count here is the full one.

## 1. Statement and changed conventions

In a finite simple dyadic-free graph of order at most the one-defect minimum N, use any simple path P and k distinct simple end-to-end lengths in the ambient graph. Call a component W off the sites of P full if all its internal sites have degree at least three including their incidences to P. A foot is a P site adjacent to W. Choose distinct full components and one assigned foot x in each, with all assignments different. Then their number is \(O(k)\).

A proper passage between feet meets P only at the two stated feet. A single foot is impossible, and there is always a proper passage of price a power of two including two. These assertions follow from [the usual fold](linear_terminal_unbounded.md#2-keep-the-assigned-foot-and-every-powered-tip), unrelated to longestness. Write \(I_W=[l,r]\) for the hull of the assignment and **every** powered tip, meaning each end of every proper power passage, \(S=r-l\). Keep all feet in this interval as the local ones.

For each component take the local graph consisting of \(P[l,r]\), W and all its incidences to the local feet. Define s as the **diameter** of its price set between l and r. In particular every proper passage between local feet differs from the corresponding span by at most s, since it can replace that span on P. One has \(s\ge1\) by power closure. Call a record wide if \(s\ge \epsilon S\) and narrow otherwise, for fixed sufficiently small \(\epsilon>0\).

## 2. Wide records

For any subfamily use P with exactly the W and their local incidences as in [the original cut argument](linear_terminal_unbounded.md#3-a-cut-and-a-divisor-for-the-wide-records). At a cut every straddling interval has a powered tip across from x. Use that power if it involves x, and otherwise form the stated tripod by linking x inside W to the powered passage. The cited cut estimates work here without maximality of the path. In this subsystem put Q for the set of end-to-end savings of either sign, \(q=|Q|-1,\ M=\max Q-\min Q,\ g=\gcd Q,\ g_0=g/\gcd(g,2)\). Each pair of strictly crossing proper passages of different records gives the same congruence: their inner tips are congruent modulo \(g_0\), by subtracting the actual reversed-middle saving from the sum of the single ones.

We verify the bound \(O_\epsilon(M/g)\) for the number of wide records. The two-foot part of the original proof uses only congruences and noncrossing power ears besides the final width estimate. A local hull of length below \(g/2\) in any record cannot have any strict crossing with a span of another record: two positive distinct inner coordinates would have distance less than \(g/2\). For records with such short hulls choose one power passage in each. They are pairwise noncrossing, possibly sharing tips. They number at most q. Indeed disjoint interiors of intervals suffice for addition when intervals touch at single endpoints. In the forest of distinct nested spans each group of identical spans contributes all its different power prices beyond the sum of the maximal proper child menus. Equal powers at identical spans or a child traversal producing one of the enclosing powers are both excluded by a physical doubled power. All open supports are distinct.

Now the hull S of each remaining record has length at least \(g/2\). Consider a record with at least three local feet and two at distance less than \(g/2\). Some **adjacent** gap between its ordered feet has this property. Choose one such gap \([a,b]\). The proper route across it in a three-leaf tree with one further local foot has price at least \(g/2\): the middle arm of any three ordered leaves has twice its price divisible by g, by the same three-route identity as in the original proof. One of a,b is the middle. Thus we have a nonzero saving of absolute value at least g.

No other remaining record has a foot strictly inside \([a,b]\). Otherwise that record has a second foot strictly outside it, since its hull has length at least \(g/2\), and these two would supply a forbidden strict crossing. Consequently distinct chosen gaps are disjoint except at common endpoints or identical. There can be many identical gaps if assignments are elsewhere. The next paragraph specifies which short gaps can actually be charged this way.

First remove the records with a short adjacent gap at their assigned site x, using such a gap at x. At most two of these charged gaps can be identical since the assignments are different. All distinct gaps supply simultaneously usable nonzero changes between their own endpoints, since supports come from different records. Taking either original or changed prices gives diameter at least g times their number. This costs at most \(2M/g\) records.

In the other records with at least three retained feet, both available gaps at x are at least \(g/2\), where only one gap is required at an extreme site. Use the local coordinate count on records whose hulls lie inside a common interval of length L. Interior assignments are separated by at least \(g/2\): if closer, the right route out of the earlier and left route out of the later would interlace with the two assignments as inner tips.

For leftmost assignments use the two further feet \(y<z\) nearest x on the right. Bin x,y at width \(g/8\). There are no loops. The original argument still bounds the **distinct** bin pairs by \(O(1+L/g)\): if \(g_0\nmid y-x\), three pairwise crossing chords are impossible, so use the same Capoyleas–Pach bound. For \(g_0\mid y-x\) the same connected drawings and projected hulls even bound all their chords, since every chord has a distinct assigned end.

For multiplicity in a bin pair, order the assigned x sites increasingly. Among those with second gap \(z-y\) at least \(g/2\), there are at most two records as in the original proof. Indeed from three starts \(x_i<x_j<x_k\) one has
\[
                 x_i<x_j<y_i<z_j,\qquad
                 x_i<x_k<y_i<z_k,
\]
by the two gap bounds and bin widths. The crossing congruences forbid two such close x sites.

Here is the aggregate multiplicity charge when **different** short second gaps occur in the same pair of bins. Fix the bin partition globally on P. In the list of short-second-gap records with one fixed y bin, ordered by x, mark the first occurrence of each distinct second gap. Over all y bins the number marked is \(O(M/g)\), since distinct short second gaps have disjoint interiors and each such record supplies the nonzero change on its own gap. Drop these marked records before the local coordinate count.

Any subsequent occurrence of a given short gap, with start \(x_j\), satisfies \(x_j\equiv y_j\bmod g_0\). Indeed the first occurrence with start \(x_i\) gives the strict crossing \(x_i<x_j<y_i=y_j<z_j\), using the passage from \(x_i\) to \(y_i\) and from \(x_j\) to \(z_j\). Thus all the subsequent occurrences are already covered by the **congruent** count, at every local interval. This argument also explains why it would not suffice just to multiply a per-gap count by the number of different bins at which a gap appears. Reflect for rightmost assignments.

For two-foot records the original congruent count applies, with one distinct assigned tip. The remaining ones have their power span in a triangle-free family. Orient by the assigned tip, use the same random two-color thinning to disjoint endpoint classes, and use the original five-color and laminar argument. This costs \(O(q)\) globally. Thus after the global exceptions we have a local bound \(O(1+L/g)\) on remaining records inside an interval of length L. Greedily select disjoint closed hulls by decreasing length. Each selected hull of length S pays for \(O(S/g)\) records in its threefold enlargement since \(S\ge g/2\). The **entire local diameters** on selected hulls add by independent substitution, giving \(\sum\epsilon S\le M\). This proves the claimed normalization for all wide records.

The [median and residue argument](power_ear_count.md#the-two-halves) now applies as in the original proof. Diameters replace maximum savings, translating to minimum zero for the integer test only. Each subsystem contains the old zero saving, so the gcd is preserved by this translation. This pays for \(O_\epsilon(k)\) wide records.

## 3. Narrow records

Use [the safe joint fold](linear_terminal_unbounded.md#5-narrow-records-and-a-safe-joint-fold), changing its first-contact argument as follows. Take a longest proper passage R through W from l to r of length b. Then
\[
               S-s\le b\le S+s .
\]
By the definition of s, **every** path between l and r inside the local graph has length between \(b-s\) and \(S+s\), and every proper path through W has length at most b and at least \(b-s\). Thus all the bypass savings on R and the interlacing inequality in §5 of the original proof hold with the same sign as there. Maximality is used only within the proper-passage problem.

Consider deleting internal R incidences to interior P feet and entire components off R in W touching interior P feet. The P interval and R are two internally disjoint l,r paths of lengths S,b in the local graph. Every such affected site on R is an interior tip of a rung to the other path. Taking \(S+s\) as the terminal bound, the [two-rail contact estimate](rail_spread.md#counting-contacts-without-an-order-assumption) bounds their number by
\[
                  3\big(2(S+s)-S-b\big)\le9s .
\]
This replacement for the original \(s+1\) bound uses precisely the permission to consider **all** local traversals in the diameter defining s. In particular a rung's P tip is not assumed to be a leaf of the ambient graph.

The remaining extreme-contact clipping, bypass and fold construction proceeds as in the cited §5. Its choices only use R and proper passages in W, for which b is an actual maximum. For the whole-rail version a possible change of b above S by s adds at most s to the terminal strip losses, or one can simply clip a fixed small fraction of b instead of S. For the prefix version all positions and lengths of its selected bypass are measured on R, with its actual upper bound on extensions there. The loss from the removed interior incidences just becomes \(9s\). Choose the fixed clipping fraction first, then \(\epsilon\) sufficiently small. The resulting service still gives \(\Omega(S)\) private arms with their powers, unit steps and positive relative price diameters.

The random selection over disjoint hulls of [§6](linear_terminal_unbounded.md#6-charging-all-the-new-arms-on-one-genuine-path) is unchanged. It never requires the replaced path to be longest, nor that any savings have one sign. This proves the count at the narrow records as well.
