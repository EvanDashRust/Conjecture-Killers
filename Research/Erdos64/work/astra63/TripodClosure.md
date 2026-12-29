# Closing type 2 of the short-crossing reduction

29 December 2026 UTC. Written synthesis. Use [the four alternatives](short_crossing_reduction.md#alternatives) with the [two-step prefix refinement](paid_two_prefix.md). In this note \(A\) denotes the lower bound on the large cyclic span in type 2, and \(F\) the price and density parameter there. Work in the actual least weak-singleton opening with all comparison hypotheses of those statements, writing \(M\) for the longest logical circumference and \(L=\lceil\log_2(2M)\rceil\).

Assume
\[
                       (\log_2 F)^{900000}=o(\log_2 A),
                   \qquad F\ge 2^{(\log_2 L)^8}.
\]
Type 2 is impossible along such a sequence. More explicitly take the scales from [two-bin extraction](CloseTripodProjection.md#from-an-isolated-long-span-to-two-narrow-rails),
\[
          h=2^{\lceil(\log_2 F)^{110}\rceil},\qquad
          \mu=\log_2 h,\quad H=2^{\lceil\mu^{100}\rceil},\quad
          b=2^{\lceil\mu^{220}\rceil},\quad U=2^{\lceil\mu^{8000}\rceil}.
\]
The exponent \(110\cdot8000=880000\) is strictly smaller than the assumed one. Thus \(4U<A\) and \(UL^2=o(M)\). The ordered theorem's label condition at a two-step arm holds since \(110\cdot4=440<500\). In terms of \(w=\log_2 f\) from the prefix refinement it is enough that \(w^{10^{14}}=o(\log_2 A)\), by \(\log_2 F\le w^{10^8}\). All of these are fixed exponents.

Suppose there are \(M/F\) such tripods. Fix an arm length one or two, its tip role, and the order of the other tips, at constant loss. The three pair prices are at most \(F^{10}\), and their signed relation is two or four. [Spare rail](SpareRail.md) discards the case of all three pair spans at least \(2h\). On the remaining records [the close-pair projection](CloseTripodProjection.md) gives at least
\[
        \Omega(M/(U h^{10}))
\]
mutually disjoint \(U\)-pairs of rail intervals. Each contains at least \(\Omega(U/(b h^{40000}))\) disjoint \(b\)-pairs with at least \(b/h^{80000}\) records per pair. Cluster intervals in the double-tip rail are disjoint and in their actual rail order. Every omitted rung remains unused. All counts allow increasing the fixed initial loss exponent to absorb the constant thinning.

Apply [clustered tripods](clustered_tripods.md) with \(C=80000\) to every \(b\)-pair. Use a fixed aligned \(H\)-division of both rails, including partial end pieces. If even half the given lower bound of \(b\)-pairs in some \(U\)-pair give independent flexible sites, the common coloring and scaling selection in that theorem leaves \(N\gtrsim U/(b h^{40000})\) such sites. The total primary gap bill is at most \(2U\), including gaps passing abandoned windows. The [flexible pair theorem](total_flexible_pair.md) applies with \(W=b h^{O(1)}\), since the local alternatives cost at most \(21b\). A forbidden scaled power lifts by the common multiplier one or two. The bound \(\log_2 N=O(\log_2^{34}W)\) is impossible since \(34\cdot220=7480<8000\).

Each retained \(U\)-pair therefore supplies at least \(\Omega(U/(b h^{40000}))\) instances of the ordered alternative instead. For \(D=1000(80000+1)\), each such instance supplies at least \(b/(Hh^D)\) disjoint pairs of \(H\)-intervals, each with at least \(H/h^D\) ordered records. The number of ordered interval pairs in this construction can be kept \(O(M/H)\). Indeed they arise in subdivisions of the selected \(b\)-pairs and there are \(O(M/b)\) selected \(b\)-pairs, by the original bin count. The same argument works on each shortened interval by adding at most a constant per \(b\)-pair. Every tripod support, including its tips, is private across these windows. In total there are
\[
                       \Omega(M/h^{40010+2D})
\]
ordered records. This contradicts [ordered tripod windows](OrderedTripodWindows.md), using the actual private approaches of the two-step prefix refinement only in the arm-two case.

This excludes the specified alternatives subject to the cited comparison and asymptotic lemmas. It makes no inference about a tripod with an unassisted three-step arm.
