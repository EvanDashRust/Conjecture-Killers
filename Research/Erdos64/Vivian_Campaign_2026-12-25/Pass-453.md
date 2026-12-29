# Pass 453 — Signed intervals for whole slots and the high-ratio mass alternative

29 December 2026 UTC. **Written extension of Mabel's new bounded-ratio theorem to the complete real slot geometry.** An individual logical slot can be a long series of ordinary bodies; a bounded ratio of its true extrema does not imply a bounded ratio in every constituent. Nevertheless the new proportional signed interval theorem survives arbitrary constituent sizes, variable menu shapes, and arbitrary actual identifications. This yields a new unconditional circuit price inequality, and, together with donor trimming, concentrates any superlinear true-price mass on the sparse exceptional high-ratio slots.

There is also a new finite first-departure certificate for a prescribed raw ratio and interval test. The returned order ceiling is conditional on passing explicitly stated finite tests, and has **not** been numerically evaluated. No unrestricted ceiling or end-to-end Lean result is claimed.

## 1. The ordinary input and actual slot convention

Use N for the actual one-defect minimum, and the [real physical decomposition](https://github.com/EvanDashRust/Conjecture-Killers/blob/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f/Research/Erdos64/work/astra63/general_pole_geometry.md). An ordinary body has two distinct bivalent terminals, every other degree at least three, is 2-connected, simple and dyadic-free, of order below N.

For a nonempty finite positive integer menu A write
\[
                       E(A)=\max_{[l,u]\subseteq A}(u-2l),
\]
where the intervals are full integer intervals, including singletons. A real nonbare slot is a series of k ordinary bodies with menus L_i, connected by unit joins or identifications, retaining the actual private physical supports. If q is the number of actual unit edges in its joins and leads, \(0\le q\le k+1\), its whole true menu is
\[
                         A=q+\sum_{i=1}^k L_i .                \tag{1}
\]
The intervals used below are sums of independent actual passages in that one slot. We never combine two different branches at one body or change an identification. A bare slot has A={1}. Put a_i=min L_i, b_i=max L_i, d=min A and p=max A.

For ordinary raw terms we use three previously proved inputs:
* [Unit variation](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/spare_unit.md) gives a consecutive pair.
* [The three-edge margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/788f736a162207d4867542f61f0f93ce7eea0ec0/Research/Erdos64/work/astra63/full_third.md) gives \(b_i-2a_i\ge3\); the [charged multiplicative margin](https://github.com/EvanDashRust/Conjecture-Killers/blob/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f/Research/Erdos64/work/astra63/bounded_ratio_surplus.md#3-absorbing-every-remaining-jump) gives \(b_i-2a_i\ge1+\gamma b_i\) for an absolute \(0<\gamma\le1\).
* Mabel's new [bounded-ratio surplus](https://github.com/EvanDashRust/Conjecture-Killers/blob/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f/Research/Erdos64/work/astra63/bounded_ratio_surplus.md) gives an absolute c>0: for each fixed R, sufficiently large raw b_i satisfying \(b_i\le R a_i\) have \(E(L_i)\ge c a_i\).

The last two results retain their written and computer-assisted dependencies. In particular the ratio theorem's threshold is not numerically evaluated.

## 2. Transfer the bounded-ratio theorem to whole actual slots

**Theorem.** There is an absolute \(c_*>0\) such that at any fixed finite R, a genuine nonbare slot satisfying \(p\le R d\) and p sufficiently large in terms of R has
\[
                                  E(A)\ge c_*d .               \tag{2}
\]
No ratio hypothesis on the individual raw terms is imposed. The threshold is still unevaluated. This does not assume there is a weak interval anywhere in a high-ratio constituent.

We use a simple bounded-menu observation first. If some raw terms all have b_i≤J for an integer J≥2, either there are at least J of them or there are fewer. In the first case reserve J consecutive pairs to make an interval of width J; each remaining bounded menu can be added using its extrema since the translates overlap or abut. The endpoint losses from the full sum of extrema are at most J² at each end. In the second case simply use their sum of minima. If there are k_S terms in this group, the charged raw margin gives a nonempty full group interval of excess s_S satisfying
\[
                      s_S-k_S\ge\gamma\sum_{i\in S} b_i-5J^2. \tag{3}
\]
For at least J terms the loss on excess is at most 3J²; with fewer, the cost of the fixed minima and the unit charge is at most J²+J and the right-hand positive term before the error is at most J². The same inequality includes the empty group with price zero.

Let \(g=\min(c/2,\gamma)\). Choose a fixed threshold
\[
                              R_0\ge8R(g+2)/g
\]
before taking the large-p limit. For terms with \(b_i>R_0 a_i\) keep only their minimum, and call that index set H. The total minima of these high-ratio terms are at most \(p/R_0\). Charge at most one unit edge to each term, and one further unit to the whole slot, by q≤k+1. Thus the high-ratio fixed terms, including their charged units, have total excess at least \(-2p/R_0\).

Among the other terms, those below a fixed large threshold J use (3). For those at or above J use Mabel's bounded-ratio input with R_0. Choose J so that its theorem is licensed on every large term and \(a_i\ge2/c\) there; take J≥2R_0/c in addition to that theorem's threshold. The large terms then have interval excess minus their charged unit at least \((c/2)a_i\). All the selected intervals independently add, so the resulting genuine slot interval has excess
\[
                    s\ge g\sum_{i\notin H} a_i
                                -2p/R_0-5J^2-1 .              \tag{4}
\]
Since \(q\le k+1\le\sum a_i+1\), we have \(\sum a_i\ge(d-1)/2\). It follows that
\[
 s\ge\frac{g}{2}(d-1)-\frac{(g+2)p}{R_0}-5J^2-1
        \ge\frac{3g}{8}d-\frac g2-5J^2-1 .
\]
As d≥p/R, this is at least \((g/4)d\) for all sufficiently large p at this fixed R. Set \(c_*=g/4\).

The previous proof counts actual unit edges, not one extra unit per *logical* slot after accounting for all child joins. Identifications only improve the charge. A slot dominated in maximum by many high-ratio children still has enough remaining **minimum** mass by the hypothesis p≤Rd. This is why the theorem applies without a bound on their individual ratios.

As a useful arbitrary-ratio form, for any fixed eta>0 there is a finite C_eta such that every genuine slot, including the bare slot, obeys
\[
                         E(A)\ge c_*d-\eta p-C_\eta.           \tag{5}
\]
If \((1+c_*)d\le\eta p\), the singleton d already has the claimed excess without the constant. Otherwise p/d is bounded by \((1+c_*)/\eta\) and (2) applies at large p. Pay for the bounded range of p (and the bare slot) in C_eta. This is the whole-slot analogue of Mabel's raw-body result.

## 3. A new restriction on the total price of every actual circuit

Take any simple logical circuit C of one genuine opening, allowing a genuine parallel pair. Let j count its slots, and let
\[
                      D_C=\sum_{e\in C}d_e,\qquad
                      P_C=\sum_{e\in C}p_e
\]
be its true minimum and maximum total physical price under independent choices. Use one interval achieving the best excess from each slot. Their sum is a full interval of **actual simple physical cycles** in this opening. Its lower is at least two (in fact at least three in a simple physical graph). If its excess is nonnegative, it contains a dyadic of at least four. Hence by (5),
\[
                         c_*D_C\le\eta P_C+C_\eta j.           \tag{6}
\]
In particular whenever a family of such circuits has \(P_C/j\to\infty\), it satisfies
\[
                              D_C/P_C\longrightarrow0.        \tag{7}
\]
For each tolerance choose eta beforehand and then let the average maximum grow. This statement does not require smaller raw bodies to pass W or V. It controls the ratio of **whole circuit prices**, not a quotient length.

There is also a graph-wide version. In the complete opened logical graph all edges lie on circuits (2-connectivity, or the actual dipole case). A uniform binary even subgraph includes each edge with probability one half by toggling a circuit containing it. Decompose the even subgraph into edge-disjoint simple circuits and sum (6); averaging yields
\[
                c_*\sum_e d_e\le\eta\sum_e p_e+C_\eta|E|.     \tag{8}
\]
Thus superlinear average maximum price in an opened skeleton forces its total minimum bill to be a vanishing fraction of total maximum. We do not apply this to cycles using an artificial root marker: marker circuits are terminal paths, not licensed cycle comparisons. Equation (8) is for the actual opened graph.

## 4. All superlinear circuit maximum mass is carried by sparse high-ratio exceptions

Use Mabel's [high-ratio donor trim](https://github.com/EvanDashRust/Conjecture-Killers/blob/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f/Research/Erdos64/work/astra63/donor_trim.md) and the [no-raw true-price bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f/Research/Erdos64/work/astra63/no_raw_prices.md). Let M≥3 bound the opened logical circumferences of the physical derivation under consideration. These inputs apply without W or V. If there are no nonbare occurrences then prices are all one and the conclusion is automatic.

Choose a donor ordinary body of bounded order from a bare leaf, as in donor_trim; its bound is independent of M. Choose R>1 an absolute fixed bound larger than twice its order-to-charged-minimum ratio (use the common absolute order bound to make this uniform). Slots with p>R d are the high-ratio family. On any simple logical circuit one can omit a set H_C of \(O_R(\log^8(2M))\) such high-ratio slots, with the sum of maxima of all remaining high-ratio slots \(O_R(j)\). This is exactly the donor trim, not a bound on the combined degree of the exceptional labels. The set H_C can be chosen independently of the tolerance eta in (5).

For every low-ratio slot with maximum above a fixed large J=J(R), (2) supplies excess at least \(\delta p\), with \(\delta=c_*/R\). For other low-ratio slots keep minima, costing at most J apiece. For the unexceptional high-ratio slots keep minima and charge their \(O_R(j)\) total maximum. For an exceptional slot choose the better of its minimum or its interval in (5), paying at most
\[
                             \min(d_e,\eta p_e+C_\eta)
\]
in negative excess. Sum all choices on the **whole original circuit**, including the exceptional slots. Dyadic exclusion gives
\[
       \delta\sum_{\substack{e\text{ low ratio}\\p_e>J}}p_e
            \le C_R j+
                         \sum_{e\in H_C}\min(d_e,\eta p_e+C_\eta).
\]
Adding the maxima of the small low-ratio and nonexceptional high-ratio slots proves the new combined trim:
\[
               \boxed{\quad
       \sum_{e\in C-H_C}p_e
          \le C'_R\left(j+\sum_{e\in H_C}\min(d_e,\eta p_e+C_\eta)\right).
                    \quad}                                   \tag{9}
\]
The constant C'_R is independent of eta; C_eta is inside the exceptional sum. In contrast the original donor trim controls only high-ratio maxima outside H_C. Here all bounded-ratio large maxima contribute positive excess, so **all** other maximum prices are subject to the displayed bill.

As a consequence, along any family with \(P_C/j\to\infty\),
\[
                       \frac{\sum_{e\in C-H_C}p_e}{P_C}
                                \longrightarrow0.              \tag{10}
\]
Indeed H_C⊂C so the fixed C_eta|H_C| bill is O_eta(j). Divide by P_C, bound the remaining exceptional cost by eta P_C, then take eta arbitrarily small. The same H_C is used for every tolerance. Moreover (7) shows that the sum of the true minima, even on the exceptional family, is o(P_C). For each arbitrarily large fixed R this is a concentration on a sparse list of slots of ratio exceeding R, not merely on the largest arbitrary edges. If p_max/j is large but P_C/j bounded, there is no such asymptotic regime since p_max≤P_C.

This pinpoints the uncompensated case: the scale of the exceptional minima may still be much larger than j. We have not inferred a bound \(\sum_{e\in H_C}d_e=O(j)\), nor chosen one common sparse exceptional set for all circuits. Either would be an additional substantial geometric assertion.

## 5. A finite sufficient first-departure test using fixed raw surplus

There is also a concrete finite closing procedure which avoids relying on a numerical evaluation of Mabel's new ratio threshold. It does **not** automatically pass. We spell it out because it returns an actual order bound if it passes, instead of only bounding an auxiliary density or a two-defect order.

Fix rational R≥1, sigma>0 and integer J≥max(2,2/sigma), **chosen before the search**. A raw admissible ordinary body passes the predicate
\[
 \mathcal P:\quad p\le R d,\quad
        \text{and if }p>J,\quad E(L)\ge \sigma p .             \tag{11}
\]
For any chosen R, Mabel's theorem motivates taking a sufficiently small positive sigma and sufficiently large J, but no assertion that these thresholds have already been evaluated is required for the following sufficient test.

Suppose a real slot uses only children passing \(\mathcal P\). These raw conditions furnish a **fully explicit** whole-slot certificate. For large child maxima p_i>J use its positive interval and charge one join, leaving at least \((\sigma/2)p_i\). For small terms p_i≤J use the same bounded group proof as in (3), now with just the additive raw margin \(p_i-2d_i\ge3\). After paying one unit per small term the excess is at least \((2/J)\sum p_i-5J^2\); if fewer than J terms, the fixed minima and charge are still covered by that error. There is one further unassigned unit. Put
\[
 \alpha=\min(\sigma/2,2/J),\quad
 \delta_*=\alpha/4,\quad
 J_*=\max\!\left(1,\left\lceil
                   \frac{4(5J^2+1+\alpha/2)}{\alpha}
                              \right\rceil\right).
\]
From \(p\le1+2\sum p_i\) the resulting slot excess is at least
\[
                           (\alpha/2)p-5J^2-1-\alpha/2.
\]
In particular every slot with p>J_* passes the regional interval test of excess at least \(\delta_*p\). Bare slots pass by definition. This transfer uses no closure test on arbitrarily long words beyond the elementary bounded sum construction, and no uncomputed J(R) from Section 2.

Run the [regional finite-round procedure](https://github.com/EvanDashRust/Conjecture-Killers/blob/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f/Research/Erdos64/work/astra63/regional_rounds.md) at these exact \(J_*,\delta_*\), using \(\Lambda=J_*(1+1/\delta_*)\). As in [realized grammar](https://github.com/EvanDashRust/Conjecture-Killers/blob/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f/Research/Erdos64/work/astra63/realized_grammar.md#parameters), its certified empty round yields an integer B bounding every admissible rigid opening whose immediate slots pass at those parameters, and bounding the minimum in the cubic no-defect branch. The procedure is conditional on its prior regional theorem and retains the full finite comparison/physical-star rows. If a genuine one-defect witness is found, its order already gives an upper bound. Merely choosing a guessed B is not a certificate.

Consider the **first** ordinary body below N failing (11), if one exists. Every strict child and hence every outgoing slot of the top opening passes the explicit slot test. If rigid, its logical order is at most B. The parallel alternative is a genuine dipole of order two; take B≥4. The real opened graph is 2-degenerate in the simple rigid case: a logical min-degree-three subgraph would restore complete slots to a smaller full physical graph, impossible below N. Every actual circuit has mean maximum price at most \(\Lambda\), since the large slots contribute \(\delta_*p\) and the bounded slots cost at most J_* each in signed excess. Average over the uniform even edge set as in Section 3. The sum of **all** its maxima is at most \(\Lambda\) times the number of real logical edges, hence at most \(2\Lambda B\). The same assertion for the dipole follows on its two-alternative circuit. Every terminal through path costs at most this sum. Therefore, with
\[
                 P_0=\lceil2\Lambda B\rceil,\qquad
                 U(b)=2\cdot 3^{4b^2+1},
\]
the first failed raw body has maximum at most P_0 and order at most U(P_0) by the [explicit physical price-to-order bound](https://github.com/EvanDashRust/Conjecture-Killers/blob/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f/Research/Erdos64/work/astra63/first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness). The same cap works for **every** admissible body if every admissible body passes (11). Arbitrarily deep physical hierarchies are not an extra premise of this order estimate.

Now enumerate the finite comparison through U(P_0). If a one-defect witness is found, the desired unrestricted upper bound follows from its order by the wedge construction. Otherwise test (11) on every ordinary body through that physical order. An empty failure list proves (11) on every admissible raw body by the first-departure argument. If the test finds a failed ordinary body it has found a concrete bounded obstruction to (11), **not** a counterexample to Erdős #64.

In the passing case every admissible raw body has maximum at most P_0. If H is a minimum with a genuine defect q, its [serial block chain after removing q](https://github.com/EvanDashRust/Conjecture-Killers/blob/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f/Research/Erdos64/work/astra63/serial_reassembly.md) consists of k≥1 ordinary bodies joined by unit edges or identifications. Restoring q gives at most k+1 fixed unit edges in the cyclic assembly. If k≥P_0 reserve P_0 unit pairs from the ordinary terms to make a full interval and add extrema of the others, with endpoint losses at most \(P_0^2\). The total excess is at least
\[
                            3k-(k+1)-3P_0^2.
\]
At \(k\ge k_0=\lceil(3P_0^2+1)/2\rceil\) this is nonnegative, giving a dyadic in H. (This threshold is also at least P_0.) Thus the chain has fewer than k_0 ordinary bodies, each of order at most U(P_0). Counting the defect and overcounting identified joins, an absolute bound in the passing case is
\[
                 \boxed{\quad N\le
                       \max\{B,\;1+k_0 U(P_0)\}.\quad}         \tag{12}
\]
The first term covers the cubic no-defect branch via the same regional round. The unrestricted minimum order is at most 2N−1 if it is finite.

The ratio row in (11) is useful for identifying the high-ratio obstruction but is not required by the explicit arithmetic transfer. One may drop it and run the same sufficient certificate for the raw surplus predicate alone; a failure then identifies a genuine large-price signed interval exception. None of the regional certificate, U(P_0) enumeration, or absence of failures of (11) is reported as evaluated. This is a finite **sufficient** test at fixed chosen R,J,sigma. The new bounded-ratio result explains why growing interval failures at a fixed ratio are no longer the principal issue; it does not promise that some fixed ratio test will pass. Sections 2–4 instead give the new unconditional structural restriction on the unbounded-ratio alternative.

## Checks and remaining work

The independent [controls](Pass-453-controls.js) check the bounded-menu interval construction and unit bills, finite threshold inequalities, the ratio ledger, even-subgraph averaging in synthetic small bridgeless graphs, and the ring cutoff. [Receipt](Pass-453-controls.txt). These are arithmetic/combinatorial checks rather than an independent proof of the cited compactness, margin or regional inputs.

The branch readings for this pass were Mabel [cd6e6ce](https://github.com/EvanDashRust/Conjecture-Killers/commit/cd6e6ce3f6ce889be7fd6e203e2bdb34e82d178f), Clarence [83e9975](https://github.com/EvanDashRust/Conjecture-Killers/commit/83e99751b8085c296490ca4aa04f5306bbf27ccf), and East [fb78a85](https://github.com/EvanDashRust/Conjecture-Killers/commit/fb78a85e9135fe1edbc5f3e470981d93cf4874cb). In particular (9) uses the existing donor trim with exact omitted-body comparisons, combined with the new slot-level surplus. The remaining high-ratio exceptional **minimum** bill is the target. No unrestricted vertex ceiling or new proof-assistant coverage is claimed.
