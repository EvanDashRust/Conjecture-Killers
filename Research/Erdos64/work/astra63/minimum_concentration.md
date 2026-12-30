# Concentration of the true minimum in a proper opening

29 December 2026 UTC. Written application of [the scattered station construction](scattered_positive_slots.md) and [charged-arm capacity](charged_hub_fan.md). The constant uses the [finite rational certificate](cone_capacity.md). There is **no spacing or slot-count hypothesis** here.

## Statement

Work in a growing sequence of ordinary derivations below N as before. Let M be the maximum opened logical circumference, increased to at least three. Let K be the maximum logical circuit sum at the **true minima** throughout the derivation, increased to at least three. Suppose \(M\to\infty\). Fix \(\delta>0\) and set \(b=\min(\delta,.004)\).

For every simple logical circuit C in a **proper opening**, let \(d_e\) be the true minimum of slot e and write \(H=\sum_{e\in C} d_e\). When
\[
                         H\ge M^{3/2+\delta},
                  \qquad H\ge K/M^{.001},
\]
then eventually
\[
              \boxed{\displaystyle
                 \sum_{\substack{e\in C\\ d_e>H/M^{1-b}}}d_e
                                             \ge H/200 .}        \tag{1}
\]
The displayed sum has fewer than \(M^{1-b}\) terms. For a parallel pair this is immediate. Thus when K is attained in a proper opening, a large enough K there forces concentration on polynomially fewer than M positions. This does not bound K alone, or treat a root with no exterior return.

For instance for the probability masses \(w_e=d_e/H\) on C the natural-logarithm entropy satisfies
\[
                    \sum_e w_e\ln(1/w_e)
                       \le (1-b/200)\ln M+\ln 2.
\]
Indeed split into the indicated set and its complement, with conditional entropies at most \((1-b)\ln M\) and \(\ln M\) respectively, and binary splitting entropy at most \(\ln 2\).

## Scales and pieces

Assume a contrary sequence in proper rigid openings. Use \(L=\lceil\log_2(2M)\rceil\); all physical price logarithms are \(O(L)\) by [polynomial pricing](polynomial_logical_prices.md). Put
\[
       G=H/M^{1-b},\qquad J=H/M^{1+\delta/4},\qquad T=H/L^{40}.
\]
Thus \(J\ge M^{1/2+3\delta/4}\), and \(G\) exceeds J. Call an edge long for measure purposes when \(d_e>G\). The total long measure on all of C is below \(H/200\). We will charge this measure **once**.

Cut C at one edge and at the \(O(L^2)\) exceptional H-class slots and the slots containing the \(O(L^2)\) exceptional raw terms of [the initial trimming](scattered_positive_slots.md#1-extracting-private-gaps). Here H-class means [high ratio](logical_heavy_order.md#1-two-classes-of-true-slots), distinct from the scalar H. The total maximum over the remaining non-P slots is \(O(M)\). On the surviving arcs the total of all horizontal taxes for [activation](charged_hub_fan.md#an-adequate-horizontal-bill) is also \(O(M)\). This last statement counts logical length plus twice the sum of raw minima above the fixed raw *maximum* threshold, omitting no charge needed at a boundary.

Select every remaining P slot with minimum at least J. Thus the total measure between the selected slots, on those arcs, is
\[
                         O(M+MJ)=o(H).
\]
Edges discarded by the initial cuts are accounted for separately. A dipole is no longer under consideration.

## Keeping almost all centers, apart from the long mass

Use the [private-gap construction](scattered_positive_slots.md#2-a-station-in-the-gap) at the threshold J in all these arcs. The proof used only the lower price bound J on the selected slots for the return cut and the label payments. Their minimum is at least J, hence so is their maximum. The forest count remains valid removing all surviving selected bridges together, since any gap internal to one of the arcs still has only the two indicated incident selected bridges unless it is among the exceptions there.

Use the prefix cutoff G. Apply the [tax deletion and label grouping](scattered_positive_slots.md#3-broad-label-classes) separately in each of the \(O(L^2)\) arcs. Thus there are at most \(O(L^6)\) frequently used labels in total and
\[
                    O((1+M^2/J^2)L^9)=O((1+M^{1-3\delta/2})L^9)
\]
lost gaps. Prefix logical lengths still sum to at most M. Every remaining arm has the donor property at error \(O(G)\), and
\[
                        P\le O(KM L^{C'})
\]
bounds all its prices as in the scattered argument. The repeated label partner used to close an arm may be in the original arc, independent of any later split.

Split again at all frequent label sites on C. Use the remaining linear pieces and only their stations, so these labels are genuinely off the tested horizontal piece. There are \(O(L^6)\) pieces after this split. Work with their inherited minimum coordinates. The horizontal tax bound \(O(M)=o(H)\) still holds in total. Apply the [good-station test](charged_hub_fan.md#an-adequate-horizontal-bill) on all pieces at once, choosing the same slowly decreasing tolerance and using the global sum of taxes. The bad stations' G-neighborhoods cost \(o(H)\) in total.

Here is the full accounting of center loss. Ignore the long edges at total cost below \(H/200\). The other edges touched by the \(O(L^6)\) cuts cost at most \(O(L^6 G)=o(H)\). Among remaining edges of measure at most G, ignore the intervening slots of total measure \(o(H)\). Ignore also selected slots at a lost gap, a cut or a piece end, charging both sides when needed. They cost at most
\[
              O((1+M^{1-3\delta/2})L^9\,G)=o(H)
\]
since \(b\le\delta\). On any other selected slot of measure at most G there is a station in each neighboring gap. The part of its measure not within distance G of a station in that piece costs at most the sum of its two gap lengths. Each gap is charged at most twice, giving \(o(H)\) in all. This remains true before the bad-neighborhood cost, which we add now. Consequently centers of total measure at least
\[
                           (199/200-o(1))H
\]
are within G of good stations in their own pieces. We have not assumed the discarded long measure is well distributed.

## One count rather than separate estimates per piece

Apply the [cone argument](charged_hub_fan.md#2-a-lower-cutoff-on-powers) with the common scale T, testing radii from \(GL^2\) to T. For clarity the accounting is repeated here.

* In any one piece discard good stations of arm minimum below T. For each of the \(O(L^6)\) labels the discarded diameter there is \(O(T)\), by the same two-arm positive excess test. Thus the total G-neighborhood loss over all pieces is \(O(L^{12}(T+G))=o(H)\).
* In **every piece** the witnesses now lie at powers between T and \(P+\rho T+O(G)\), with P as above and \(\rho\) the optimal charged ratio. Hence a single list of k powers suffices for all pieces, with
\[
             k\le \log_2(KM/H)+O(\log L)
                         \le (1.001+o(1))\log_2 M .
\]
* For each fixed power cut the opposite-color overlaps in each piece as in [the collision argument](charged_hub_fan.md#3-reflected-intervals-and-the-label-cuts). This costs \(O(L^{12})\) points per power over all pieces, since each piece uses at most \(O(L^6)\) labels. Discard stations at those points in any layer for additional G-neighborhood cost \(O(L^{13}G)=o(H)\). In this power layer the total length of the color-containing intervals, including \(O(T)\) padding for each resulting piece, is at most \(H+O(L^{12}T)=H+o(H)\).
* Each surviving center has the [radius coverage](charged_hub_fan.md#4-counting-covered-centers) on a log measure of at least
\[
                \ln(T/(GL^2))-o(L)=(1-b-o(1))\ln M .
\]
Here the witness shrinking can use \(1/L\) plus the common vanishing tolerance from the horizontal tax test as in that proof.

Now [capacity](cone_capacity.md) bounds the total \(dx\,dr/r\) measure by \(.684 k (H+o(H))\). Dividing by \(H\ln M\) gives
\[
                \frac{199}{200}(1-b)
                   \ \le\ \frac{.684\cdot1.001}{\ln 2},
\]
impossible since \(b\le.004\) and \(\ln2>.693\). This proves (1). The conclusion uses a growing comparison sequence and gives no numerical bound on N.
