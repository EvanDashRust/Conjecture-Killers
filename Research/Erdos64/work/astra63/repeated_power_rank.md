# Repeated final endpoints and powers at separated scales

30 December 2026 UTC. This gives a partial extension of [the matching theorem](power_matching.md) when a tip may be repeated unboundedly often. The loss is smaller than paying once per power. The full matching theorem still gives the stronger conclusion when the contacts are separate.

Let P be a longest path for its specified ends in a finite simple dyadic-free graph. Use n ears with private open interiors off P, no shared edges, actual power prices including one and two, unit ears being chords. Use ordinary savings K in the subsystem as in the matching theorem, \(q=|K|-1\). Let
\[
            L=\log_2(4n),\qquad F=L/\log_2 L\qquad(n\ge1).
\]
If all left tips are distinct and the right tips are arbitrary, then
\[
                              n\le10^{19} F q .                  \tag{1}
\]
For an arbitrary collection having t distinct ends in total, the same conclusion holds with t replacing n and twice the constant. Indeed choose one witness per distinct left tip, and reflect to count distinct right tips. Use t as the common upper bound in the definition of L for both applications. If an off-path component can present several different choices, apply the theorem only to a selection on separate supports.

## A divisor bound

Color P sites independently red or blue with equal probability. Retain ears starting at red and ending at blue. Some choice keeps at least \(n/4\). No left tip of a retained ear is also a right tip, even of another ear. In the next calculation work on any subfamily of that choice, using q for its own savings count minus one, M for the greatest saving there and g for their gcd. A nonempty subfamily has a positive saving. Use the same F from the original instance.

The [laminar count](power_matching.md#2-laminar-and-modular-reductions) works unchanged. Two intervals sharing a right tip are nested, and a route inside the shorter one may end at the same right tip without revisiting it. Thus the combination closing an enclosing power would still be simple. For the circle coloring, split repeated right tips in decreasing order of left tips, preserving every strict crossing and introducing none. This is only an order representation for the crossing graph.

Again \(g_0=g/\gcd(g,2)\). Those ears whose price is not divisible by \(g_0\) form a triangle-free family, at most \(5q\) by the matching proof. On the others take components by strict crossings **or shared tips**. Their number is at most q by laminarity of one representative per component. The congruence and gap proof of the matching theorem still applies, because within a component two ears sharing a tip automatically agree in residue, and different components have no common tip. Keep the original components for this comparison. Drop the ears with a left tip at an extreme of its component, at most \(2q\) more ears. The surviving **left** tips have global separation at least \(g_0\). No separation of the right tips is being asserted.

Write B for the list of these left tips. For a real interval I put \(r(I)=|I\cap B|\), with \(r_i=r([x_i,y_i])\) on an ear of tips \(x_i<y_i\). Use the prefix measure \(\mu\) of [the matching theorem](power_matching.md#3-endpoints-covered-by-shorter-spans), normalized by the original subfamily gcd g. Disjoint closed spans cannot share a right tip, so the bound \(\mu(P)\le M/g\) still holds. Write \(p_i\) for the power and \(s_i=y_i-x_i-p_i\) for the saving. Set
\[
                      \epsilon=1/(64F),\qquad R=8F .
\]
At most \(2M/(g\epsilon)\) left tips fail \(\mu(I)\le\epsilon r(I)\) on every containing interval, by the same depth-two cover. At the remaining ears one has
\[
                 s_i\le\epsilon g r_i,\qquad
           r_i\ge1/\epsilon,\qquad p_i\ge g r_i/3.
\]
The last inequality uses \((r_i-1)g_0\) for a lower bound on the physical span.

Group the remaining ears by \(R^j\le r_i<R^{j+1}\). No three in a group pairwise cross. Otherwise the middle one h in order of left tips satisfies \(2p_h<s_i+s_k\) for the other two i,k by the two reversal inequalities. But \(s_i+s_k\le2\epsilon g R r_h=g r_h/4\). Hence each group contains at most \(5q\) ears. The number of groups is at most \(1+2F\), since \(\log_2 R\ge(\log_2 L)/2\) for \(L\ge2\), for example by \(\log_2 L\le 8\sqrt L\). In total this subfamily has at most \(200 F M/g\) ears, using \(q\le M/g\).

At any cut the [power two-rail estimate](power_rail_count.md) applies directly to the straddlers, allowing repeated Y tips. Normalization and the cut estimate in every subfamily give (1) by the [mark induction](volume_spectrum.md#an-induction-on-marked-positions), marking each retained left tip, and restoring the factor four for the initial selection.

## A restriction specific to ties

For \(i',i\) ending at one y with \(x_{i'}<x_i\), any further ear j with \(x_i<x_j<y<y_j\) satisfies
\[
                         s_j\ge 2p_i+s_i-s_{i'} .               \tag{2}
\]
Indeed use \(i'\) then i backwards through y, resume P at \(x_i\) up to \(x_j\) and take j. The later skip avoids y. The excess to pay before that skip is \(p_{i'}+p_i-(x_i-x_{i'})\), giving (2).

In one of the good rank groups of the divisor proof keep a first ear at each y as a reference. Every other ear i to that y forces its outgoing crossings j to pay \(s_j\ge 2p_i-g r_i/8>g r_i/2\). In particular a good j has \(r_j>r_i/(2\epsilon)\). For an ordered family of earlier pairs \(i',i\) with disjoint intervals \([x_{i'},x_i]\), distinct shared targets and one later j straddling all those targets as above, their right sides in (2) add. Use the paired arms in order and skip their common-target sites by j exactly once. This supplies a multiscale restriction but has not removed F in (1). It does not justify the nested-return switch with a shared right tip.

[Finite checks](check_repeated_power_rank.py) and [receipt](check_repeated_power_rank.txt) test repeated targets on six-site diagrams, with the weighted-path enumerator from [the matching controls](check_power_matching.py). The checks concern the tie inequality, the modular and laminar reductions and separation of remaining starts.
