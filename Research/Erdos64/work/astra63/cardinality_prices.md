# From actual cardinality to a linear bound on circuit minima

30 December 2026 UTC. Written proof for **arbitrary ordinary derivations** below the one-defect order N. No V or W condition is used. We isolate the exact density dependence so that an application can use only established counting inputs. The point is that very large menus can be used together even if their prices occupy arbitrarily many different scales.

## 1. Statement

Use the [physical convention](general_pole_geometry.md#physical-bodies-and-decomposition). Write K for the largest true-minimum sum and R for the largest true-maximum sum on a single simple logical circuit in any opening, raised to at least three. D is the greatest number of **bare edges** on such a circuit, also raised to three. In particular \(D\le M\le K\) where M counts all slots.

As terms use all proper raw occurrences and all turns in nonsingleton three-contact shores of proper occurrences needed by [binary expansion](binary_minimum_frontier.md#2-a-partially-expanded-physical-circuit). Include both choices of crossing edge for every such cut. A turn uses its two actual indicated sites and the fully expanded shore. Each term has an actual terminal menu \(A_i\), of maximum \(p_i\), minimum \(d_i\) and at least one consecutive pair. Put
\[
       F=\max\left(\{1\}\cup
                   \{p_i/(|A_i|-1):i\text{ is a term}\}\right).
\]
Thus F uses no density on the root and no signed sumsets.

**Theorem.** With an absolute, unevaluated coefficient,
\[
                       \boxed{\quad K=O(D F^2).\quad}           \tag{1}
\]
By [linear ordinary terminal counting](linear_terminal_unbounded.md), every term has \(p_i\le C(|A_i|-1+4)\), since there are at most three low vertices. As \(|A_i|\ge2\), F is bounded absolutely. Therefore
\[
                          \boxed{K=O(D)=O(M)} .
\]
Every raw and slot menu, including at the root, has all its consecutive gaps bounded by \(O(D)\), by §2. A raw terminal minimum is at most \(K/2\) by using the cheaper of two internally disjoint routes on a circuit of its opening. This conclusion concerns actual minima and gaps. It leaves the true-maximum estimate \(R=O(D\log^C(2D))\) from [bare pricing](bare_count_prices.md#5-the-bare-edges-can-be-required-on-one-unmarked-circuit) unchanged.

Independently, by [ordinary logarithmic counting](ordinary_log.md) this gives \(K=O(D\log^2(2D))\). The latter conclusion uses only the earlier count.

For the logarithmic corollary, a term has at most three low sites. Its price is at most R, by an enclosing circuit in the immediate parent, lifting a compatible terminal passage of the proper occurrence. In a turn use the crossing edge on that turn's prescribed route first. Thus \(F=O(\log(2R))\) using the consecutive pair at bounded price. The [near-linear bound](nearly_linear_prices.md) gives \(R\le C K\log^C(2K)\). In particular \(F=O(\log(2K))\). Substituting this in (1) and absorbing the logarithm gives the stated form.

## 2. Uniform data, including at a turn

There are absolute \(\gamma\in(0,1]\) and \(C_1\ge1\) with
\[
       p_i-2d_i\ge
       \begin{cases}
                   2+\gamma p_i &\text{raw},\\
                   \gamma p_i-C_1 &\text{turn}.
       \end{cases}                                             \tag{2}
\]
Use [the two-unit margin](bare_count_prices.md#1-statement-and-charging-convention) and [the damaged margin](damaged_margin.md). The single spare site of a nonsingleton expanded shore is allowed in the second case, and the two passage contacts have degree at least two there. The [consecutive pair test](spare_unit.md) holds in both cases. These have earlier written and computational dependencies.

All these menus have consecutive gaps at most K. For raw and slot menus this is [true-minimum switching](v_minimum_prices.md#1-a-deepest-violation-at-the-true-minima). For a turn in a cut shore, connect simple routes between the two prescribed contacts within the **logical shore**, exchanging one portion bounded by a simple circuit at a time. Use the actual minima on each such route. Every exchanged circuit lies in the same opening without a marker, so the change has magnitude at most K. Every other price on one route connects to its minimum by the slot bound. Thus all prices are linked by steps of magnitude at most K. No change of the through pairing of two paths in one layout is required.

## 3. A bounded number of heavy terms alone

For the rest work in a contrary sequence with \(K/(D F^2)\to\infty\). Choose a fixed \(\tau>0\) sufficiently small in terms of (2), say \(\gamma/1000\), and put
\[
                T=\lfloor\tau K/F\rfloor,\qquad
                l=\lceil 128 F K/T\rceil,\qquad r=2l .
\]
We have \(T\ge 8F\) eventually, \(T\ge\tau K/(2F)\), and \(r=O(F^2)\). Call a term heavy if \(p_i>T\).

Take **any** list of terms with independent physical choices on a single simple cycle, together with u fixed units. This means every sum \(u+\sum A_i\) is realized on such a cycle. Write a for the number of raw terms and b for the number of turns. Suppose
\[
                       u-2a\le K,\qquad b\le 2K .
\]
Then the number of heavy terms of both kinds combined is at most \(J=\lceil C_2 F^2\rceil\), with \(C_2\) absolute. In particular there is no cost per occupied doubling range.

Indeed if the count is at least r, reserve the r heavy terms of smallest maxima and write H for the largest reserved maximum. Pair the terms arbitrarily within the reserve. From the first of each pair take a window of T consecutive possible **integers** containing at least \(T/(2F)\) attained prices, without any requirement that the prices inside be consecutive. To see this partition \([1,p_i]\) into \(\lceil p_i/T\rceil\le 2p_i/T\) windows with the last possibly shorter. From the second term take a consecutive pair **wherever** it occurs. The sum of the two subsets, translated to minimum zero, has width at most T, difference gcd one, and cardinality minus one at least \(T/(2F)\) by ordinary integer addition.

For these l independent menus the sum of the excess cardinalities is at least \(64K\), and their total diameter is at least as large. The [uneven sumset inequality](uneven_sumsets.md#an-uneven-sumset-test) at cap T gives an interval of width at least K, even after rounding ends, as \(24T/(64K)\le3/8\). Translating back, its lower end is at most \(rH\). Each unreserved term adds its **whole hull** by overlapping translates, since its gaps are at most K.

Write j for the number of unreserved heavy terms. Their maxima are at least H each. The interval of true cycle prices thus obtained has upper end minus twice its lower end at least
\[
                      \gamma j H-C_1 b-(u-2a)-2r-rH .
\]
Indeed each unreserved raw term pays two units as well as its margin, and at most r raw terms were reserved. This excess is negative by physical dyadic avoidance. Consequently \(j=O(r+K/T)=O(F^2)\), proving the claim. Note that the window from a term with a very large maximum may itself be far from its minimum. The interval's **location** has been paid by all the unreserved heavy terms, not by a supposed raw interval near the bottom.

## 4. Expanding a minimum circuit

Start with the circuit attaining K. Use the [binary minimum procedure](binary_minimum_frontier.md#2-a-partially-expanded-physical-circuit), with the [bare version of short choices](bare_count_prices.md#5-the-bare-edges-can-be-required-on-one-unmarked-circuit). Keep exposed terms unexpanded until selected. At a raw node of maximum above T there are three possibilities.

* If two heavy immediate children are compatible on a terminal route, take a route traversing both. This is a fork.
* With at most one heavy child, choose a route avoiding it, producing no heavy child. This is a stop.
* Otherwise the two heavy children are incompatible. They are in opposite alternatives of a dipole or in the two slots of a three-edge cut with the marker. Each terminal route uses exactly one of them. Select either one, retaining the two actual shore turns where present. This is a binary step.

For a fork or stop one needs at most \(30D\) bare edges by the short-choice argument. This counts only bare slots. In all expansions a nonbare slot with c raw terms costs at most \(2c\) actual units including leads. A binary expansion retains only the used crossing slot and at most two turns. Thus, after n forks and stops in total and t binary steps,
\[
                 u-2a\le D+(30D+2)n+2t,\qquad b\le2t .       \tag{3}
\]
Every list remains a genuine single-cycle price family, and the minimum never decreases. In particular §3 bounds its heavy count by J whenever \(n\le2J\) and \(t\le\epsilon K\), for a sufficiently small fixed \(\epsilon>0\). Here \(DJ=o(K)\) is the precise contrary assumption being used.

In that range **there is always a heavy raw term**. If none remains, replace every heavy turn, of which there are at most J, by a route on one logical shore cycle through the two contacts. This costs at most D additional bare units per replacement. The crossing children were the only heavy raw children of that parent, so no newly exposed term is heavy. With the updated counts,
\[
                u-2a\le 2\epsilon K+o(K),\qquad b\le2\epsilon K .
\]
Let W be the summed maxima now. Since \(K\le u+\sum d_i\le u+W\) and \(a\le W\), we have \(W\ge K/4\) for small enough \(\epsilon\). On all terms the total excess cardinality is at least \(W/F\). By the uneven sumset estimate, upon adding the fixed units, an interval extends from the full minimum to the full maximum with loss at most \(12FT+1\) at each endpoint. Its excess is at least
\[
             \gamma W-C_1 b-(u-2a)-36FT-3>0
\]
eventually, by the choice of \(\tau\) and then \(\epsilon\). This contradicts the circuit test.

## 5. Height

Give each current heavy raw term a shortest downward sequence of binary steps leading to a fork or stop. If every such shortest sequence everywhere has fewer than \(h=\lfloor\epsilon K/(4J+4)\rfloor\) steps, [process all forks first](binary_minimum_frontier.md#5-finding-a-full-binary-tree). Follow the chosen sequence and expand the indicated fork, leaving other terms in place. Each completed fork increases the heavy raw count by at least one. J forks would contradict §3 within the range in (3), since initially a heavy raw term exists. After fewer than J forks only sequences to stops remain. There are at most J of them. Process all these sequences and stops. Again \(n\le2J,\ t\le\epsilon K\), but no heavy raw term remains, contrary to §4. A shortest sequence exists for every heavy term by strict decrease of order.

We therefore have a complete binary tree of the genuine incompatible kind to depth h. It starts at a proper raw occurrence and every maximum in it is at most R. By the preliminary estimates of §1,
\[
                 h\gtrsim K/F^2\gtrsim K/\log^2(2K),\qquad
                 R=O(K\log^{C_3}(2K)).
\]
The [deterministic split bound](deterministic_parallel.md#1-data) rules this out, taking p there equal to R and its logarithmic exponent greater than \(C_3+3\). A bounded donor exists in the contrary sequence by the [bare leaf comparison](donor_trim.md#setup). This proves (1).

This is an asymptotic bound with a finite reserve calculation, not a numerical bound on D or a finite exclusion of all minima. The same price argument applies if an independent proof supplies the required density for the actual terms only. [Arithmetic controls](check_cardinality_prices.py) and [receipt](check_cardinality_prices.txt) test the inequalities and separate-scale window extraction, not the graph dependencies.
