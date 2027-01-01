# Vertex expansion smaller than the three-sevenths rate

1 January 2027 UTC. This uses [a missing range of signed shifts](signed_shift_gap.md) on the *original* trial graph, [the one-end construction](expander_shield.md), and [independent batches with an internal choice](expander_activation.md). It gives an asymptotic **upper** estimate on expansion under the stated physical order guard. A uniform rate independent of the first finite witness requires the qualification in [the frontier](Frontier.md#finite-order-scope-update) following the audit in Vivian 804. It is not a lower estimate on the order of the first failure of the conjecture.

## 1. Result and parameters

Take the one-defect minimum N, allowing infinity. With \(\beta>1/2\) of [signed power](signed_power.md#1-result), put
\[
         Q_*=\frac1{1-\beta},\qquad \lambda=1-\beta,\qquad
         \rho=\frac1{1+Q_*}=\frac{1-\beta}{2-\beta}<\frac13.
\]
For **every fixed** \(\rho<\gamma<\lambda\) put \(a=1/(2+\gamma)\). Then the following hold for simple dyadic-free graphs of order \(2\le u\le2N\), with d sites of degree below three.

1. Their vertex expansion is \(O_\gamma(d/u+u^{-a})\).
2. On a growing sequence having a 2-connected block of order \(\Omega(u)\), \(d=o(u)\), and expansion \(\ge\alpha\ge c u^{-a}\) for fixed \(c>0\), one has \(d/(\alpha u)\to\infty\).
3. At either actual order minimum of order n, expansion is \(o(n^{-a})\). Balanced separators have order \(o(n^{1-a})\). The full-star partition in §5 is available with the same power.

Taking \(\gamma=1/3\) gives the numerical exponent \(3/7\), with a strictly stronger exponent by taking \(\rho<\gamma<1/3\). No value for the coefficient or order threshold is asserted. When the one-defect minimum is finite only bounded orders pass the order guard. These asymptotic deductions do not rule out such a minimum.

For the main contradiction take a 2-connected X of order u with
\[
     u^{1/4}\le t\le C_0 u^a,\quad
              \operatorname{exp}(X)\ge 1/t,\qquad d\le C_1 u/t ,
\]
along growing orders, with fixed constants and integral t. Set \(k=u/t,\ L=\lceil\log_2(2u)\rceil\). Thus \(k\gtrsim t^{1+\gamma}\) and \(L=O(\ln t)\). Fix \(\rho<\theta<\gamma\). Round the following budgets up to integers, following [the two-fifths proof](expander_two_fifths.md#1-statements-and-scales):
\[
 \begin{aligned}
     D&=t^{1-\beta} L^4,& R&=tL^{22},\\
     M_0&=t^{1+\theta}L^{29},& M_1&=t^{1+\theta}L^{31},\\
     K&=t^{1+\theta}L^{35},& f&=t^{1+\theta}L^{40}.
 \end{aligned}                                                     \tag{1}
\]
Here R is the overall geometric bound, K a rank for the permanent buffer, and f the explicit deletion allowance of one trial. We use \(M_0=o(M_1),\ M_1=o(K),\ K=o(f),\ fL^3=o(k)\), and \(tL^{100}=o(K)\). The new arithmetic charge is \(O(t^\theta L^6)\) actual steps. In particular its entire support cost is \(o(M_0)\).

## 2. What is available at a fresh step

Use the same cumulative pruning history, now stabilizing [the bounded price set](stable_palette.md#2-costs-for-actual-physical-cycles) as well as the link integer H. Use cutoff R for this stabilization. An allowed trial includes its entire current list of explicit deletions, of size at most f. Each of \(O(L^2)\) restarts preserves the ordering of the surviving anchors and weakly increases H by divisibility. With the [original cumulative argument](expander_finite.md#3-a-budget-depending-on-the-modulus), if q is the total number of explicit omissions up to the tested trial, then
\[
      q=O(fL^2),\qquad qL=o(k),\qquad
      |\text{implicit losses}|\le 4tq/3=o(u),\qquad
      |\text{their surviving boundary}|\le q/3 .
\]
These are original vertex counts. The [single potential](shared_palette_review.md#1-stabilize-all-the-tests-in-logarithmically-many-restarts) would also suffice. In either version the surviving graph E has the same integer H as each subsequent working trial P. The signed representation of every E test costs \(O(L)\) current offers.

Keep the [protected permanent and moving contacts](expander_shield.md#3-a-hierarchy-with-one-permanent-buffer) of the earlier argument, using (1) for K and the same moving ranks \(k_i=\lceil t L^{100-4i}\rceil\), \(0\le i\le3\). Use exactly [the initial suppression and two-exit conditions](expander_two_fifths.md#2-choosing-the-integer-and-the-first-contacts) on the reserved closing path. Its two endpoints are distinct stable anchors. The single-advance construction needs only the inequalities following (1), including \(t L K=o(u)\). The [exit and reset bounds](expander_two_fifths.md#3-actual-exits-and-updating-a-path) are \(O(tL^{16})\) for joins, exits and resets. An activated cycle has price at most \(10R\), including the geometric offers below. The step total is \(O(tL^{22})<tL^{23}\) eventually. No implicit loss from the auxiliary tree selections was counted as a simultaneous physical reservation. The actual earlier list is \(o(K)\) by the global cost check in §4. Each trial is formed afresh from E.

The following offers are available, with only **one** selected on a physical step.

* All internal arc changes used for the full lattice, at cycle price at most \(2^{20}t L<R\). Their gcd together with other ordinary offers is H. The [short lattice](expander_finite.md#2-geometry-and-the-integer) and the signed sum of the three arc differences give one divisibility. The reverse follows by provisionally completing the path with all exterior options disabled. The two choices on the current internal switch are paths in E between the same anchors with common residue, so H divides their difference. This test requires no label visits.
* All internal changes used for [the geometric range](expander_multiscale_switches.md#2-an-actual-range-of-medium-test-cycles). The rank estimate at D is \(o(k)\) exactly as in [the earlier arithmetic list](expander_two_fifths.md#4-the-arithmetic-list-and-a-prescribed-return). Indeed after projection the cost is \(O(u(L/D)^{Q_*}+u t^{-\beta} L/D)\). Also \(k\gg R\) with diverging ratio. For each dyadic multiple \(B'=2^jD\le R\) the trial thus supplies a positive change between \(B'/3\) and \(10B'\).
* All individually available [external or internal station tests](theta_prices.md#3-licensing-every-offer). An installed test through a fresh exterior label v has an alternative entirely in E. Reserve v immediately and do not reuse it, even if the final choice is internal. Old omitted sites of E needed only in a price identity need no actual access. For a new exterior test take exits from the cycle sites **within P**, using the same rank-three flow as there. All requisite theta branch-union costs are \(O(tL)<R\). Only these new external tests can have an arbitrary signed change relative to the internal option.

Up to any stage of the asserted length, at most \(O(t^\theta L^6)\) exterior labels are reserved, including any [initial optional visits](optional_batches.md) described in §4. Thus
\[
       \frac{u^{1-\beta}(1+|Y|)^\beta}{k}
            =t((1+|Y|)/u)^\beta
            \ll t^{1-\beta(2+\gamma-\theta)}L^{6\beta}=o(1).      \tag{2}
\]
This verifies the key deletion guard **before** any signed-shift claim. It is independent of how many edges at a used label are still present from other parts of X.

## 3. Buying the missing scales

Starting with \(y_1=\theta\), use the finite list
\[
       x_i=y_i-\rho,\qquad y_{i+1}=x_i+\theta
                       \quad\text{while }x_i+\theta<\lambda .
\]
Stop at index b with \(x_b+\theta\ge\lambda\). This happens since the increment is \(\theta-\rho>0\). For every retained pair \(y_i<\lambda\), \(x_i>0\), and
\[
             2x_i<(Q_*+1)(y_i-\rho)=(Q_*+1)y_i-1 .
\]
Thus by [the signed gap result](signed_shift_gap.md#1-hypotheses-and-conclusions) every fresh trial has a positive signed sum at most a fixed \(D_0\), and one in each \([t^{x_i},t^{y_i}]\). Each such expression costs \(O(L)\) signed current offers. Nothing in that result required an odd factor of H. By [adaptive selection](expander_signed_scale.md#1-an-adaptive-batch) each request for a difference in one of those intervals, or between 1 and \(D_0\), takes at most \(O(L^2)\) actual switches. Indeed unless two of the accumulated subset sums differ by a desired value, translating by any such value moves the whole set off itself. One current offer therefore enlarges it by a factor at least \(1+1/O(L)\). The total range is at most \(10R\) times the number of selections, yielding the stated bound.

We use [the grid with real offsets](expander_activation.md#2-a-protected-small-grid). A batch giving a useful difference j may have both variants shifted, say by \(a_i,a_i+j\) from its own all-internal choice. The shifts may have either sign. The all-internal choice, offset zero, is separately available. By pigeonholing the small differences \(1\le j\le D_0\) one can give a first progression of step \(s\le D_0\) with at least \(100s\,t^{y_1}\) steps, costing \(O(t^{y_1})\) batches. In doing so group the lower offsets of the kept equal-step batches into zero sums modulo s, using at most s at once and leaving fewer than s unused. Thus its initial offset is divisible by s. Set discarded batches to their internal choices.

Extend in order through the finite list, then to D, then up to scale \(10R\) by using the geometric offers. At an interval \([l_i,b_i]\) of allowed differences and with \(100s b_i\) current steps, use \(\lceil 200s^2 b_{i+1}/l_i\rceil\) new batches, where \(b_{i+1}\ge b_i\) is the next required upper bound. Apply the prefix zero-sum argument in \((\mathbb Z/s)^2\) to the pairs of lower offsets and differences. Each group of at most \(s^2\) batches can supply either all lower or all upper choices, shifting by a positive multiple of s of size at most \(s^2 b_i\). Its lower offset is also a multiple of s. The translates overlap and the width extends by at least \(100s^2 b_{i+1}\), leaving fewer than \(s^2\) unused batches at their own zero choice. For the first geometric step use upper bound \(10D\) instead of D. The successive ratios \(b_{i+1}/l_i\) are bounded by \(O(t^\theta)\) inside the list, \(O(t^\theta L^4)\) at the transition to the first geometric offer, and an absolute constant thereafter. When the last geometric scale is below R, raise the last required width by at most a further factor two. Extra constant factors or integer roundings can be handled by increasing the numerical 200.

This costs \(O(t^\theta L^4)\) batches, hence \(O(t^\theta L^6)\) actual activations. The initial offset of the resulting progression is divisible by s. Use at most s further **ordinary** offers of gcd H to represent every multiple of H modulo s as in [the final correction](expander_activation.md#3-coarser-scales-with-arbitrary-offsets). The representatives cost at most \(10sR\). Since the final progression has width at least \(100s^2 R\), we obtain a baseline at a multiple of H relative to the all-internal setting and all further H-multiples through \(4R\). This estimate uses \(H\le16t+2<R\) eventually. A negative relative offset is harmless. Actual path lengths always use the installed variants. The all-internal setting excludes any *new* exterior use in this arithmetic phase. Earlier optional visits, if present, have been separately fixed.

## 4. Cost, first return and final return

The total real cost of all reservations in this phase including a provisional closure and the initial pair is
\[
                          O(t^\theta L^6\cdot tL^{22})=o(M_0).
\]
This includes **both** variants of the switches. All support bounds used to reach a fresh step therefore hold inductively up to the first possible breach. Every new external installation uses a vertex outside E not already reserved. The provisional route switches to all-internal choices for testing ordinary divisibility. No price class used in a virtual identity consumes an exterior label unless the actual installed step needs it.

Use the baseline and the [ordinary extension](expander_two_fifths.md#4-the-arithmetic-list-and-a-prescribed-return) from the moving end, retaining the permanent contact. Each no-switch step makes positive progress, and both its length and that of the final join are less than R. For any target in \([M_0,M_1]\) of the appropriate residue, extend to the first crossing of the target minus \(4R\), then join. The remaining correction is nonnegative and at most \(4R\), a multiple of H by the preceding baseline test and the E anchor potential. The total actual cost through this extension is at most \(M_1+o(M_0)=o(K)\). No new arithmetic witness or signed-gap test is needed during the extension.

With no initial optional visits we obtain all corresponding prices between the initial anchor pair, in the required residue and missing the closing path internally. Adding a genuine closing link of cost \(O(t)\) gives all multiples of H in \([2M_0,M_1]\). Therefore H must have a nontrivial odd factor. This first use of the theorem has relied only on (2), and not on any earlier assumption of oddness.

Start a **fresh** trial from E with a target dyadic in \([M_1/4,M_1/2]\). Now first run [the logarithmic visit phase](optional_batches.md#2-the-stopping-certificate) if the large-modulus case requires it. Its two-exit steps each use \(O(tL^{22})\) sites. A structural stop is exactly the charged-path conclusion of [the earlier proof](expander_two_fifths.md#5-why-at-most-d-optional-visits-suffice). Otherwise at most \(O(L)\) actual visits permit the prescribed residue modulo H. Fix them and use §§2–3 above for the H-grid corrections. These earlier external names remain reserved. The zero-option correction is relative to the arithmetical switches only. The residue with all those new switches set to internal is computed by cutting the cycle at the earlier enabled visits. All remaining segments are in E, so the initial correction is preserved. This gives a forbidden dyadic unless the structural stop occurs. The limit of H labels in the two-image count is required only in the **first**, optional phase.

## 5. Consequences

At a structural stop the large-H matching conclusion of [the two-fifths proof §6](expander_two_fifths.md#6-bounded-h-and-paying-the-marked-deficit) gives \(d\ge\lambda_0 H k/128\) for fixed \(\lambda_0>0\). If H is already bounded the same conclusion about boundedness needs no stop. Thus \(H=O_{C_1}(1)\). Use the [bounded-modulus exclusion](expander_escape.md#2-paying-for-the-anchors-and-for-long-groups) as in that proof. Its first-pair tests need returns with an arbitrary single external label, supplied **before** any extra arithmetic names are chosen. The bounded period fits since \(M_1/M_0\to\infty\). All projected omissions still cost \(O(qL)=o(k)\), and the full-star tests on marked batches stay at orders \(u/3+o(u)<N\). The assumptions \(t=o(k)\) and \(d=O(k)\) hold. A repeated rich label already inside E contradicts the anchor potential before using the prescribed return. Thus this proof gives the same contradiction for bounded H, finishing the 2-connected case of §1.

When \(t<u^{1/4}\) the earlier [one-third escape proof](../third_escape.md#1-a-structural-conclusion-with-marks) applies with the [order check through twice N](expander_escape.md#1-result). The [large-block transfer](expander_two_fifths.md#7-returning-to-all-physical-orders-and-partitions) needs exactly these two ranges for assertion 2. At expansion above \(u^{-a}\), if the low count is smaller than \(u/(1000t)\) for \(t=\lceil1/\min(1,\operatorname{exp}(X))\rceil\), it gives a 2-connected block of order at least \(0.999u\) inheriting expansion \(1/(2t)\) and no more than d low sites. The fixed-rate case uses [the finite bound](expander_finite.md#1-the-finite-result). This proves assertion 1 with an unevaluated constant, and at either minimum the nonexistence at **every fixed multiple** of \(u^{-a}\) gives the stated little-o.

Finally the [partition proof](expander_steeper_partition.md) with [vanishing coefficient](expander_endpoint.md#4-vanishing-coefficient) applies since \(a<1/2\). For arbitrary prescribed d marks including all low sites, fixed \(0<\epsilon'<a\) and \(\mu>0\), the full physical boundary bill at all sufficiently large scales \(s<u\) is
\[
                   |Y|+\sum_i |A_i|
                          \le \mu u s^{-a}+C_{\epsilon'}d(u/s)^{\epsilon'} .
\]
All repetitions of a boundary site at different groups are counted. In particular one can select a weak side of rate at most \(1/b\) at order \(O_\gamma(b^{2+\gamma})\) or use the whole graph if that order bound exceeds it. This is an upper size for extraction. A side large enough at its own expansion scale to force the contrary comparison is still missing.

[Price controls](check_price_batches.py) and [receipt](check_price_batches.txt) cover the finite group estimates, list changes, offset grouping and rational exponent margins. [Graph checks](check_gap_support.py) and [receipt](check_gap_support.txt) verify the two-station theta, giant exit tests, contact costs and the projection from a chosen subdivision, including cases with just one old anchor in a test cycle. They test real combinatorial operations, not convergence of any asymptotic input.
