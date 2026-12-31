# Interpolation using only summed signed cardinalities

31 December 2026 UTC. No assumption of dense positive menus at the ends. In exchange for a small extra allowance at very concentrated individual signed sizes, this allows tapering the signed data to different scales. The argument combines the symmetric translations of [the two-bookend lemma](bookend_interpolation.md) with the reserve and final-box calculation of [uneven interpolation](uneven_sumsets.md). All signs are used for counting only.

## 1. Statement

Fix \(h\ge1\) integral. For a finite list of integer sets let
\[
 \begin{split}
 &0\in A_i\subset[0,H],\quad \gcd A_i=1,\quad
                             w_i=\max A_i>0,\\
 &0<r_i\le |h(A_i-A_i)|,\quad
     R=\max_i r_i,\quad S=\sum_i r_i,\quad W=\sum_i w_i .
 \end{split}
\]
Here \(h(A_i-A_i)\) uses h summands with repetitions allowed on each side, and the assigned scores \(r_i\) may be real. H is a positive integer.

There is a constant \(C_h\) depending only on h for which the ordinary positive sum using each menu exactly once contains every integer in
\[
                  [U,W-U],\qquad
       U=C_h\left(\frac{H+R\log(2H)}{S}W+H\right).               \tag{1}
\]
In particular if \(S/(H+R\log(2H))\to\infty\), then \(U=o(W)\), since \(S\le(2h+1)W\). The scores can be truncated. For instance at \(H\to\infty\) it suffices to have
\[
               \frac1H\sum_i\min\{|h(A_i-A_i)|,\ H/\log(2H)\}
                                       \ \longrightarrow\ \infty .
\]

A common fixed difference gcd g works on translating by the minima and dividing by g. Then the conclusion holds on the grid of step g with residue fixed by the sum of the minima. To absorb a grid one must still supply the corresponding residues at other independent choices.

## 2. One addition on a finite cyclic group

Let q be any integer from 2 through H. Work in \(\mathbb Z/q\). Let A contain zero and generate this group, let \(D=h(A-A)\) have size d, and let X have size \(1\le k\le q/2\). Write \(b=|X+A|-k\). We claim
\[
                          b\ge\frac{\min(k,d)}{20h}.               \tag{2}
\]
For every \(a\in A\), the translate \(X+a\) gains at most b points over X. The same holds for \(-a\), and translation and the triangle inequality for symmetric difference show that every shift by an element of tD gains at most \(2htb\).

Take \(t=\lceil 4k/d\rceil\). Then \(|tD|\ge2k\). Indeed if the sum is not full, let H' be its stabilizer. The generating set D has images in at least two classes modulo H'. By the cyclic [Kneser inequality](uneven_sumsets.md#an-uneven-sumset-test), in that quotient
\[
                 |tD|/|H'|\ \ge\ t(|D+H'|/|H'|-1)+1
                            \ \ge\ td/(2|H'|).
\]
Summing overlap with X over all shifts gives \(k^2\). On at least one shift in tD the overlap is at most \(k/2\), so \(2htb\ge k/2\). Since \(t\le 1+4k/d\), this proves (2).

For the sets in §1, projection modulo q gives a lower bound
\[
                        d_i\ge \frac{q r_i}{(2h+1)H}.
\]
Each congruence class occupies at most \(1+2hH/q\) positions in the entire signed hull. Generation follows from primitivity.


## 3. Simultaneous residue reserves

Take \(B=100h(2h+1)(H+R\log(2H))\). Every sublist of score at least B has ordinary sum occupying **more than half** the residues modulo every positive integer \(q\le H\). For \(q=1\) this is immediate. For the other q, start with the singleton zero and add the list in any order. Suppose the occupancy never exceeds half. At steps where \(k<d_i\), (2) multiplies the occupancy by at least \(1+1/(20h)\). There are at most \(40h\log(2H)\) such steps and their scores sum to at most \(40hR\log(2H)\). At every other step the occupancy increases by at least
\[
                          \frac{q r_i}{20h(2h+1)H}.
\]
This bounds those scores together by \(10h(2h+1)H\), a contradiction.

Two disjoint such sublists together give every residue by the pigeonhole principle. Only **positive** sums were used. In particular for any target modulus \(2^j\le H\) and prescribed residue, these two sublists already realize the residue. This alone does not prescribe the representative's size or a dyadic value.

## 4. Exact positive interpolation

We can suppose \(S\ge 16 B\), as otherwise (1) is vacuous for \(C_h\) sufficiently large. Order the menus by decreasing score per unit width. Form four successive sublists by stopping each as soon as it reaches score B. Their combined score is at most \(4(B+R)\) and their total width is at most \(4(B+R)W/S\) by the prefix average. Give two of these sublists to each of two sides, then assign the remaining menus one by one to the side presently shorter in width. Each initial side has width at most \(W/2\), so the final side widths differ by at most H.


After the initial reserves, each subsequent menu increases its side's cardinality by at least its width w. The preceding sum already hits every class modulo w, so translating a largest representative of each class upward by w gives w distinct new entries. This applies to each width at its own modulus, even w one. The final sums have at most \(4(B+R)W/S\) total holes in their respective integer hulls. If this bound exceeds the shorter side width take \(C_h\) large enough that (1) is empty. Otherwise each target at least this far from either end of the combined hull has more representations by a pair of hull entries than the number of holes, proving (1). For example \(C_h=10^4 h(2h+1)\) suffices.

The \(+H\) can be omitted **inside the formula for U**, increasing the coefficient if needed, since \(S\le(2h+1)W\). The endpoint scale \(H W/S\) itself is indispensable in general. Central interval placement is required for a target smaller than the cost of a specific choice of representatives. No formal negative menu is substituted for a physical passage.


## 5. Why a small fixed score fraction needs additional structure

For each increasing prime H put \(r=\lfloor(\sqrt2-1)H\rfloor\), choose \(1\le b<H\) with \(rb\equiv1\bmod H\) and take \(n=\lfloor c H\rfloor\) copies of
\[
                                 \{0,b,H\},
\]
say \(0<c<1/4\). These sets are primitive. Even with any fixed signed order, the summed signed cardinalities are of order H. The full positive sum has all its residues, after multiplication by r, inside \([0,n]\) modulo H. In fact the number of consecutive terms on every **fixed** nonzero grid is bounded independently of H. Otherwise pass to a limit of normalized starting residues, obtaining a forward orbit with step \(d(\sqrt2-1)\) modulo one inside the closed interval \([0,c]\), for a nonzero fixed integer d. This is impossible for an irrational rotation. Thus even a bounded-step progression of width \(\Omega(H)\) is not automatic.

For mechanisms where the guard supplies many short changes, see [local signed interpolation](small_signed_intervals.md). The [finite script](check_signed_reserve_growth.py) with [receipt](check_signed_reserve_growth.txt) checks cyclic growth on small groups, 250 central boxes, and the displayed residue obstruction at three finite primes. These are numerical controls, not a proof of asymptotic expansion.
