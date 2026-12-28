# The six-rung test and a ladder without a gap ratio

Here is a variant of [the logical ladder proof](logical_ladders.md). It works on a longest **logical cycle**, with a fixed number of possibly repeated actual labels, and allows unbounded ratios of consecutive physical prices. The inputs paying for this are a comparison with the circumference of the entire derivation and private arms at the relevant exits. This is a counting argument on a hypothetical growing sequence.

## Data

In a least-order failure of the [two-lead singleton test](bounded_gap_singleton.md) let M be the maximum opened logical circumference in the derivation, tending to infinity. Choose an atom attaining M, write G for its opened graph, C for one longest simple logical cycle and H for a set of at most h label sites of G, h fixed. Use the true private-slot menus and a chosen weak interval at every nonbare slot.

Take supports with two different tips on \(C-H\), internally off \(C\cup H\), mutually disjoint including the tips except at the H labels. As in [logical ladders](logical_ladders.md#data-and-assertion), let \(b\to\infty\) uniformly be the logical length of an available ear per support. Require also an adjusting route of at most b logical steps containing an active edge, or all-bare adjusting choices of at most b steps giving a translate of one of a fixed finite list of menus of minimum zero and gcd one or two.

From a chosen tip require a simple access to H, meeting \(C-H\) only there, with no other H site. This part is private as well, but can overlap alternatives in its own support. The access offers an interval of positive prices \([q,2q-c]\), \(c\le b+1\). The actual last label may depend on price. Require every realization to be a simple logical passage with actual price choices, whose open supports avoid all other supports and C except at the indicated tip. The final label itself can be on C. We claim that the number of supports is \(o(M)\).

## What is paid on the original cycle

By [the maximal circumference calculation](descendant_jump.md#a-maximal-circumference-choice), cutting C at at most six exceptional edges leaves total chosen lower price \(O(M)\). Indeed if the sum of chosen widths is below \(12M\) this already follows from the intervals, and otherwise use the six-exception estimate. Split at the label sites as well. There are \(O_h(1)\) stretches. No claim of an average bound on an arbitrary shorter circuit will be used.

Take dyadic D and write \(L=\log_2 D\), considering \(D\le b<2D\). Suppose more than \(M/L^2\) records occur for arbitrarily large D. Fix an opening of C first to order the tips. Count it among the breaks. Use cumulative chosen lows even across later breaks for the parity bits, but take physical differences only within uncut stretches. Orient it so at least half have the access at their left tip x. Keep a common actual label used at price q, a common normalized adjusting menu and the three parity bits of [the ladder proof](logical_ladders.md#the-long-and-short-price-bounds-on-a-ladder), using the actual chosen lows on the long options. This costs a fixed factor. Take rail bins at \(D/128\) in chosen lower costs, inside the stretches. There are \(O_h(M/D)\) bins including the last ones, since each individual b is at most M by closing with a cycle arc. All real rail costs at a later closure are evaluated on subpaths missing H.

The light-pair projection and heavy noncrossing comparisons of that proof apply, using **logical** order for every replacement. On a cycle one can replace either arc for the single-ear test. The two- and four-ear comparisons keep the unaffected cyclic part, or can be made after opening at the first edge between bins. Their new ears have distinct tips and miss the entire old cycle internally. Only the ears are used, not their accesses. Therefore there are \(\Omega(M/L^2)\) rungs in dense ladders with at least \(D/L^3\) rungs each. Write
\[
                   x_1<\cdots <x_k<y_k<\cdots<y_1
\]
for one ladder. Using the two extreme x-accesses at q and all but at most one intermediate rung in consecutive pairs at their long logical lengths gives a **simple cycle in G**, since both accesses use the same H label and the two rail bins miss H. Consequently
\[
                               M\ge D^2/L^4 .                    \tag{1}
\]
No fixed physical length is assumed on either access for this test.

## Trimming large accesses with changing label names

There are \(o(M/L^2)\) rungs with \(q>8D^{3/2}\). Apply [the four-position window argument](signed_arm_access.md#four-positions-in-a-window) with \(t=2D+1,\ Z_0=\lceil D^{3/2}\rceil\) on the stretches. In this use do not require the label at another price to equal the label at q. Each witness window gives either an actual dyadic circuit at a repeated label, impossible, or a true power passage between two different labels. Such passages in disjoint windows have disjoint interiors outside H. Every price on one of these simple logical paths is at most \(2^{139}M^{78}\) by [absolute pricing](absolute_prices.md) and the logical path bound. Thus the fixed-power count from [finite folds](finite_apex_folds.md) pays \(O_h(\log(2M))\) windows. The total number of discarded starts is at most
\[
 O_h\big(M/\sqrt D +D+D^{3/2}\log(2M)\big)=o(M/L^2)
\]
by (1), since \(\log(2M)/M\) decreases on this range. Discard also the ladders falling below half the density threshold. A positive constant times \(M/L^2\) rungs remain.

We will need closed weaves at other choices of the **rungs**, but only at the fixed low access q in this trimmed family. The next test uses the variable choices of the accesses separately and requires one additional disjoint-ladder count.

## Six very costly rungs

Take a matched collection of ladders on pairwise distinct bins, of size at least \(M/(D L^6)\) as in [the ladder proof](logical_ladders.md#the-long-and-short-price-bounds-on-a-ladder). The following argument replaces the use of a fixed omission count on a weave of varying length.

In one ladder use its first and last x-accesses as endpoints. They contribute intervals of signed cost at most \(2D+1\) each. On six intermediate rungs in order, suppose one can choose a designated long or adjusting route with chosen low exceeding \(200D\) apiece. Each route has at most \(2D\) logical steps and an interval at that low of signed cost at most \(2D\). Make three pairs in their order. In each pair the two chosen rungs and the y-turn can replace the corresponding x-gap. Use the first pair in all tests and the other two independently or not. The paths between the two endpoint arms are simple, with turns in disjoint parts of the two bins.

Use actual intervals on all used rungs, lower prices on all rail segments and the endpoint arm intervals. In each of the four tests the signed cost is at most
\[
                   2(2D+1)+6(2D)+2D/128\le20D.
\]
The four lower costs have form \(s,s+a,s+b',s+a+b'\), with \(s>400D\) and both increments greater than \(300D\), since each replaces at most \(D/128\) old cost. If all four intervals avoid powers, their preceding powers are each less than their low by a positive amount below \(10D\). Thus opposite sums of powers agree exactly. Indeed their difference has absolute value less than \(20D\) and is divisible by a power above \(390D\). But the last power is strictly larger than each middle power. The two middle powers together are at most that last power, contradicting the positive first summand. This proves that a test has a dyadic.

If the resulting labels agree, this is already a forbidden cycle. Otherwise choose this one power opening for this ladder. Such openings are private across the matching by disjointness of the bins and supports. They cost \(O_h(\log(2M))\) ladders in all by the same projection, negligible compared to \(M/(D L^6)\) by (1). On every other ladder discard at most five such intermediate rungs, and the two extreme rungs if needed. The chosen long costs are now in \([D,200D]\), and adjusting costs are at most \(201D\) for large D. For the all-bare family they were already at most \(2D\). These bounds apply to the chosen options, without any pricing of the unused portions of a slot.

## Completing the ladder test

Keep each remaining rung's original parity bits and chosen label at q. Apply [signed savings and closure](logical_ladders.md#the-signed-savings-and-final-closure) with the fixed long-price bound 201 and with M as total length. The premises there now hold. In the local dispersion test each closed weave uses the two small-price accesses to the same label, and all rail turns stay within the two bins. In a complete group of unary nodes discard the group if its representative x-span meets a deleted site or edge of C. These disjoint spans cost \(O_h(1)\) groups, and all other x-spans and their y-turns miss H. The available gain on each long pair is at least D because its two actual prices dominate the logical lengths. Each leaf hull also misses H after discarding \(O_h(1)\) leaves. Rebase inside a single remaining stretch. All the final paths and their two closing arms thus give simple cycles regardless of whether the retained label originally belonged to C. A rung used between endpoint arms uses no label. The terminal bits give the required even parity. No lower or upper numerical comparison across an omitted rail edge is used.

The contradiction proves the dyadic-scale estimate, and summing its tail gives the assertion. The proof does not take a positive fraction in a color class when the number of labels is unbounded.
