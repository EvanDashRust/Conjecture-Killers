# A long arithmetic progression from short fully occupied components

2 January 2027 UTC. Use [the width and gcd bound at one contact hull](expander_foot_width.md) and [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test). This gives a step of **one or two** on a single simple physical path. It counts all true rail positions in the selected hulls, including those with no incident edge to the component. It does not count a lone chord as a full component.

## 1. Input and progression

Let X be finite simple connected dyadic-free, of order strictly below N, with two distinct terminals. Use any simple terminal path Q of cost d, where \(d\to\infty\), and M the maximum terminal price. Count the union U of the closed Q-coordinate hulls of all components off Q that

* have full degrees at least three at every ordinary site off Q,
* have at least two different contacts with Q, and
* have hull span at most t.

Suppose at fixed \(c>0\)
\[
             |U|\ge c d,\qquad K=tM/d=o(\sqrt d).
\]
There is \(c'>0\) depending only on c and absolute inputs such that the prices on Q with these components include a progression of step \(g\in\{1,2\}\), in the residue of d modulo g, inside \([1,2d]\), of diameter at least \(c'd\). More precisely the attainable changes from d include **all** multiples of g between
\[
                         -V+O_c(K^2),\qquad W-V-O_c(K^2) ,       \tag{1}
\]
where \(0\le V\le W,\ c'd\le W\le d\), decreasing \(c'\) as needed. The same conclusion, with some positive diameter, holds when \(K\le\epsilon_c\sqrt d\) for sufficiently small fixed \(\epsilon_c\).

Take disjoint hulls by decreasing span. The summed selected spans are at least \(cd/4\), as in [the positional bound](expander_foot_width.md#4-a-positional-cost-for-many-components). The sum of their maxima is at most M, by simultaneous substitutions. Discard any with maximum above \(16K/c\), losing at most \(tM c/(16K)=cd/16\) in span. By (1) there the remaining total width is \(\Omega_c(d)\). Keep one of the two possible gcd classes with at least half this width. Stop at a fixed sufficiently small positive multiple of d in total width, so the resulting sum W lies between two positive multiples of d and is at most d. Each increment of this running sum costs \(O_c(K)=o(d)\) in width.

Translate each whole menu by its minimum and divide by the chosen g. The resulting gcd-one sets have positive widths at most \(O_c(K)\) and total width \(W/g\). The sum of their excess cardinalities is at least the number of sets, hence at least \((W/g)/O_c(K)\). Thus uneven addition pays at most \(O_c(K^2)\) at either endpoint. Take V to be the sum of original span minus minimum across retained hulls. It is divisible by g and lies in \([0,W]\). Restoring g, the removed minima and the fixed portions gives (1), with all choices made simultaneously in disjoint actual subgraphs. Even when the estimate for the bottom falls below one, every actual price is positive.

## 2. A consequence at the selected common power

Take Q as in [the reflected station test](expander_arm_plateau.md#1-setup), \(d=P-u\asymp m\), \(M\le m\), with all the displayed arm prices retaining their fixed true last label and original prefix u. If the hypothesis of §1 holds, then
\[
                     V=O_c(t^2),\qquad
             [C_c t^2,c''d]\cap g\mathbb Z
                                \ \subseteq\ A-P                 \tag{2}
\]
for a sufficiently large fixed \(C_c\) and sufficiently small positive \(c''\). Constants here can also depend on the station selection. Indeed, if \(V/t^2\to\infty\), then all multiples of g between \(O_c(t^2)\) and \(V-O_c(t^2)\) are available decrements from P, since \(W\ge V\). This contradicts [the reflected-ratio bound](shared_reflected.md#1-a-simultaneous-packing-in-one-dimension) at \(g=1,2\). Thus the positive end in (1) gives (2).

The same estimate on V applies to **any** sublist of these chosen hulls. In particular the argument can be used with a further actual shortcut installed elsewhere. Suppose two independent replacements as in [the plateau proof](expander_arm_plateau.md#1-setup) have spans at most \(\lambda d\), where \(\lambda>0\) is small enough in terms of c. The two replacements need not be ears, and may be required to be shortenings. Omit every candidate hull meeting either closed span. The summed lost spans are at most \(2\lambda d+4t+2\), since the chosen hulls were disjoint. No remaining selected component can be touched by either replacement off Q. Every used such component must be entered at one of its own contacts on the replaced span.

Start this deletion **before** passing to a gcd class, on the disjoint list with maxima at most \(16K/c\). The remaining summed spans are still \(\Omega_c(d)\), so the whole construction of (2) applies anew, possibly with a different g. Take \(\lambda\) so small also that \(2\lambda<c''\) for this reduced list. If both shortenings save more than \(C'_c t^2\), some nonempty sublist of them has total saving divisible by g. For \(g=2\) use an even saving alone or two odd ones. Adding the independent increases (2) then yields all decrements \(g,2g,\ldots,F_gg\) when \(C'_c\) is large enough, forbidden by [the fixed reflected test](expander_arm_plateau.md#1-setup). Thus at most **one** member of any independent family at this linear span may save more than \(C'_c t^2\).

## 3. Near the top on the logarithmic price axis

Apply §1 on the lower scales of [the common interval-hole test](shared_price_holes.md#3-a-common-stretch-with-only-narrow-intervals). It uses actual station lists \(A_i=u_i+\mathcal L(E_i)\) with a chosen small price of parity \(b_i\). Take scales T for which every interval and every step-two run of parity \(b_i\) up to \(4T\) in \(A_i\) have diameter \(o(T)\), and \(u_i=o(T)\), uniformly on that station list. Take **any** path of price \(d\in[T/4,T]\) inside the true \(E_i\), with \(d+u_i\equiv b_i\bmod 2\).

Uniformly on these choices, the union of full contact hulls of span at most t has order \(o(T)\) whenever
\[
                               t m=o(T^{3/2}).                  \tag{3}
\]
Otherwise on a subsequence the hypothesis of §1 holds with \(M\le m\), and restoring the prefix gives a long interval or a long run in the tested parity below \(4T\). In particular at \(T=m^{1-o(1)}\), for every fixed \(\zeta>0\) one can use \(t=\lfloor m^{1/2-\zeta}\rfloor\). No bound on the physical orders of the individual \(E_i\) has been used. This claim concerns paths **when present** in that price range and parity. Their existence on every such lower scale does not follow merely from the high-price station theorem.

## 4. Checks and an endpoint caution

Run `python -B expander_foot_checks.py` with NetworkX. The [script](expander_foot_checks.py) verifies the [hull calculation](expander_foot_width.md) on 360 weighted fixtures, including 370 middle edge tests, and checks 800 actual set additions with 1,934 licensed central prices. [Receipt](expander_foot_checks.txt). The actual graph fixtures check the distance deficits and the parity identity at connectivity three. They are not required to pass the one-defect comparisons.

The middle qualification in (1) is essential for this additive argument. Even repeated gcd-one sets \(\{0,1,4\}\) always miss the integer immediately below the total maximum. No interval through either extreme was used.
