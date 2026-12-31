# A stretched-exponential penalty for changing physical cut class

31 December 2026 UTC. Use the unrestricted-degree actual-cut setting of [Vivian 667](https://github.com/EvanDashRust/Conjecture-Killers/blob/c80c9fa9/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-667.md) in a true minimum one-defect example, avoiding the designated root. Its §§1–4 align an actual cut through a single slot in each rigid opening. This gives step one or two on every nonsingleton through menu, and an aligned ladder for every singleton. The input includes the [two-mark step](two_mark_step.md), so the cubic [independent proof with step four](two_color_shell.md) is by itself insufficient for the ungrouped form here.

For h changes of cut class on any nested sequence of actual two-edge shores let W count physical vertices of their difference between the first and last. For absolute \(c>0\)
\[
                    h\ll W 2^{-c\sqrt{\log_2(2+W)}}.              \tag{1}
\]
The price version below can be much stronger if the actual volume is large. In particular many off-track vertices that contribute neither to a linkage nor to a chosen cross cannot pay this estimate.

## 1. Use real travel cost

Keep one shore per class run so we have h transitions with bypasses. Call a transition active when its through menu E is nonconstant and let r count those. On each active transition choose a pair \(u_i,u_i+d_i\) in E with \(d_i=1\) or 2. Use the lower linkage as reference, and choose any cross of price \(p_i\) by consecutive hits on opposite tracks along a bypass. On each inactive transition keep its unique total \(u_i\), and at each of its ordinary columns choose a unit or true power price \(a_j\). Define
\[
       L=\sum_i u_i,\qquad B=\sum_{\rm active} p_i,\qquad
       V=\sum_{\rm ordinary\ columns}a_j,\qquad C=L+B+V .
\]

Then \(h\le L\le W,\ B+V\le W\), since the chosen crosses in different active shells and all the ordinary columns have disjoint physical supports. We prove (1) also with C in place of W. All these tests are independent of the possible orders away from those paths.

For comparison with the bare clock in [the earlier pricing argument](no_raw_prices.md#the-clock-for-selected-positions), an active transition need not be one move of a maximizing traversal. We do not need an advance bound on the designated ones. With \(r>0\), at least half have cross price at most \(b=2B/r\). Use the exact positions
\[
                   P_i=\sum_{k<i}u_k+s_i
\]
where \(s_i\) sums the lengths to the cross hits along the two reference tracks. Thus \(0\le s_i\le u_i\). Keep distinct positions and a common parity of \(P_i+p_i\), leaving \(m\ge r/8\), since positions are nondecreasing with multiplicity at most two. Renumber just those kept from zero.

For \(i<j\) of rank difference v, start with the true even cycle length
\[
                         P_j-P_i+p_j+p_i .
\]
This uses the two facing caps and the intervening through tracks. There are at least \(v-1\) independent intermediate changes by one or two. Pair the ones. This realizes every even increment from zero through \(v-1\) (up to its even part). For \(v\ge4\) we have every even price within \(v/8\) of
\[
                 P_j-P_i+p_j+p_i+(v-1)/2.
\]
The two terminal pairings can exchange the tracks but keep this cycle simple. Nothing is required of the prices of any other cross.

## 2. Removing two out of every three cells

Here is an elementary scalar version of [the metric estimate](GeodesicContacts.md#a-metric-estimate) with adaptive scales. Write all logs to base two. Take
\[
         y_i=P_i+i/2,\qquad D=\text{least power strictly above }2L .
\]
The y positions in \([0,D)\) have gaps at least one. The tested center differs from \(y_j-y_i\) by at most \(2b+1\). Put
\[
  \lambda=\log(2D/m),\qquad q=\text{least power}\ge\max(16,\lambda),
  \quad \beta=\lceil q/3\rceil/q,\quad
  J=\left\lceil \lambda/\log(1/\beta)\right\rceil .
\]
At level \(j=0,\ldots,J-1\) let \(R_j\) be the least power at least \(1024qJD\beta^j/m\). This is greater than \(q\) since \(D\beta^j>m/2\).

Initially retain all m positions in the one interval of length D. In every occupied parent of length U at level j use q equal coarse bins of length \(P=U/q\), and also the finer \(R_j\) equal children of length \(t=U/R_j\). All intervals are half-open, with children nested inside the bins. Stop if \(t<b+1\). Otherwise all these lengths are dyadic integers and \(P\ge4\). Discard the last \(32t\) surviving positions per coarse bin (or all if fewer).

Two different bins one or two bins apart cannot both have a remaining position at the same child index within their respective bins. Their y distance would differ by less than t from P or \(2P\). Their **original** rank gap v is at least \(32t\), from the discards after the left position. Thus the corresponding power differs from the tested center by at most \(t+2b+1<4t\le v/8\), impossible. At each child index at most \(\lceil q/3\rceil\) bins survive, giving a factor at most \(\beta\) in occupied length.

Occupied parent length totals at most \(D\beta^j\). Hence at most \(32qD\beta^j/R_j\le m/(32J)\) positions are discarded at this level. Completing all J levels would leave at least \(31m/32\) positions in total length \(D\beta^J\le m/2\), impossible by unit spacing inside each integer-length child. Therefore
\[
                     D < (b+1)\prod_{j<J}R_j .                 \tag{2}
\]
This easily evaluated test is independent of any hidden limit constant. In particular
\[
 \begin{aligned}
 \log D
 &\le \log(b+1)+J\log(2048qJD/m)
                        -\tfrac12 J(J-1)\log(1/\beta)\\
 &\le \log(b+1)+\frac{\lambda^2}{2\log 3}
                        +O(\lambda\log(2+\lambda)).
 \end{aligned}
\]
Indeed \(J=\lambda/\log(1/\beta)+O(1)\) and
\(\log(1/\beta)=\log 3+O(1/q)\).

Set \(c_*=\sqrt{2\log_2 3}\). Since \(D\le4L,\ m\ge r/8,\ b=2B/r\), and \(r\le L\), adding \(\log(C/D)\) to the estimate shows, for \(C\to\infty\),
\[
                        r\le C 2^{-(c_*-o(1))\sqrt{\log C}}.    \tag{3}
\]
Indeed the resulting right side for \(\log C\) is at most \(\log^2(2C/r)/(2\log 3)+O(\log(2C/r)\log(2+\log(2C/r)))\). The conclusion for \(r=0\) is immediate.

## 3. Spending on the inactive stretches

There are at most \(r+1\) stretches. On each pick the actual ordinary power prices or direct edges as in [the aligned count](mixed_aligned.md#counting-lemma). A power threshold \(S\ge8\) then gives
\[
                 h-r\le14 V/S+(8S+6)(r+1).
\]
Optimizing as in [the first order estimate](nested_class_cost.md#2-inactive-stretches-cannot-hide-at-bounded-mean-cost) yields \(h\ll r+1+\sqrt{V(r+1)}\). By (3) we have (1) with C, then also with W since \(C\le2W\), for any fixed \(c<c_*/2\). In particular
\[
                     W\ge h\,2^{(\sqrt{\log_2 3/2}-o(1))
                                            \sqrt{\log_2 h}}.
\]
With a positive fraction of active transitions the coefficient inside the exponent can be doubled by (3). In the cubic case [Vivian 663, last §7](https://github.com/EvanDashRust/Conjecture-Killers/blob/1e5200e7/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-663.md) transfers the W lower bound to a count of whole original minimal shores up to an unevaluated constant and an additive loss of four. The cutoff-free claim about **cost** C does not require this last input.

No restriction is obtained on the number of inclusions without a class change. Even when h counts all transitions, large side branches could supply the necessary cost. This is a written estimate, not a bound on unrestricted order. The [finite checks](check_nested_cost.txt) concern the position argument only.
