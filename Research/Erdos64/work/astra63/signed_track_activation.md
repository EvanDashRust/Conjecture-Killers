# Activating a list of two-track advances at arbitrary scales

29 December 2026 UTC. Written application of [the two-track signed count](signed_two_tracks.md) to the ordinary integer sums used in [movement pricing](scale_movement.md). The logarithm in the endpoint loss is taken at the **largest individual movement**. There is no need to limit the list to a single dyadic class.

## 1. The interval

Take any list of the nonplain movement menus \(U_i\) in a genuine [maximizing descent](general_pole_geometry.md#a-maximizing-descent) below N. Write \(a_i,b_i\) for their minimum and maximum and suppose \(b_i\le T\), \(T\ge2\). Put
\[
                       E(T)=C T\log^5(2T)
\]
for a sufficiently large absolute C. Their ordinary sum contains **every integer congruent to \(\sum b_i\) modulo two** in
\[
               [\,\sum a_i+E(T),\quad \sum b_i-E(T)\,].        \tag{1}
\]
In fact if at least one menu has difference gcd one, the whole interval is available at this error, increasing C if needed. The same rule permits extra fixed costs added to both endpoints. Choices concatenate in the actual chain whenever the selected steps differ. Every changed movement preserves its indicated child; there is no repeated use of a summand at any one step.

Indeed \(g_i=\gcd(U_i-U_i)\) is one or two by the [physical step test](general_pole_geometry.md#nonplain-steps-and-the-possible-third-edge). Divide into the two gcd classes. Within a class g normalize
\[
          A_i=(U_i-a_i)/g,\qquad w_i=(b_i-a_i)/g .
\]
Each \(A_i\) has minimum zero, maximum \(1\le w_i\le T\), difference gcd one and
\[
                     |3A_i-A_i|-1\ \ge\ \frac{c w_i}{\log^5(2T)}
\]
for an absolute \(c>0\), by [the nonplain calculation](signed_two_tracks.md#at-a-nonplain-step). Normalization preserves cardinality of the signed set. The additive constant there is absorbed since each menu is nonconstant.

Group successive terms of this class into packets by stopping at the first summed normalized width at least \(H=\lceil T\rceil\), leaving at most one short packet. Each complete packet, regarded as a single ordinary sum B, has width in \([H,2H]\) and gcd one. As \(3B-B\) is the ordinary sum of its constituents' signed sets, its cardinality is at least \(c H/\log^5(2H)\) by elementary addition. Apply [the integer amplification argument](logarithmic_amplification.md#the-integer-argument) with its parameter of order \(\log^5(2H)\). For large H this is below \(H/4\) and dominates \(\log\log(4H)\). Thus \(O(\log^5(2H))\) complete packets give a true integer interval of width at least \(2H\) in their **ordinary sum**. Every remaining menu adds all its width using its two endpoints. Both endpoint losses in normalized units are bounded by the total width of the used packets, \(O(H\log^5(2H))\). With too few packets that error covers the full width and one may use the sum of maxima. For bounded H replace H at the start of the argument by one sufficiently large fixed integer. This only changes the absolute constant.

After restoring g the gcd-two class gives an interval of step two in the desired phase. In the gcd-one class keep just the desired parity, losing at most one more at either endpoint. If this leaves nothing, use the sum of maxima and increase the error by two. Add the two progressions, using the singleton zero for an empty class. This proves (1). For the last assertion remove one menu of gcd one and apply (1) to the rest. That menu has two elements of opposite parity, both within T of either of its ends. Their two translates cover the entire interval after increasing the endpoint loss by \(T+2\), regardless of where the two elements lie. If the interval with this larger error is empty the assertion is vacuous.

## 2. The consequent advance test

Use a chain with summed advances at most m and any subset of nonplain steps with maxima at most T and available connector prices at most P on their maximizing references. Put \(W=\sum_{\rm selected}(b_i-a_i)\). If \(W>0\), then
\[
         \log_2\frac{m}{1+P+T\log^5(2T)}
            \ \le\ O\bigl(r(r+\log_2\log_2(4m))\bigr),
                 \qquad r=\log_2(8m/W).                         \tag{2}
\]
Indeed use [the repeated positions of the movement calculation](movement_width.md#repeated-positions-and-the-metric-estimate), with \(u_i=b_i\) for every step and midpoints for the selected reference lengths. The cap parity class retains at least half of W. With at least \(W/4\) positions, for every rank difference \(v\ge C'(1+P+E(T))\) the intervening selected widths total at least \(v-2T\). Apply (1) on precisely those intervening terms, regardless of their individual scales. The actual even prices then fill radius \(v/8\) around the difference of the two position coordinates. This uses at most \(2P+6T+2\) error in the center, as in [the advance bound](scale_movement.md#4-an-advance-bound). The pre-absorption form of the metric inequality there gives (2), including the case of fewer than two positions directly since then \(W\le4\).

In particular, if
\[
                         P+T\log^5(2T)\le m^{1-\eta}
\]
for fixed \(\eta>0\), then \(W=O_\eta(m\,2^{-c_\eta\sqrt{\log(2m)}})\). For a saving by every fixed power of \(\log(2m)\) it is enough that the left side of (2) divided by \((\log\log(4m))^2\) tend to infinity. The [bounded two-track ratio](polynomial_logical_prices.md#the-two-track-local-theorem) gives \(b_i-a_i\gtrsim b_i\) on all selected nonplain steps by the [movement decomposition](scale_movement.md), so both conclusions hold for the sum of their maxima as well.

[Finite controls](check_signed_track_activation.py) and [receipt](check_signed_track_activation.txt) check parity normalization and the use of two opposite residues at one term. The signed count, interval amplification and metric estimates are written dependencies.
