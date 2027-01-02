# Bounded-stretch differences giving an ordinary price exponent below one half

2 January 2027 UTC. The [near-linear forest estimate](price_difference_forest.md) allows a denser branching test. At the end of the count we use independent **different** sections of the geodesic to extract ordinary prices. All other price sets in the calculation of holes are actual length sets.

## 1. Count differences on each window

Use [the common threshold](shared_cheap_full.md#3-no-lower-threshold-for-the-later-rounds) and [the full-component selection](shared_cheap_forest.md#5-the-low-components-occupying-all-ordinary-stars). The graph, one-defect and short-power hypotheses are the same. The quantity now charged at a root of scale r is \(|A-A|\) for the set A of its permitted prices through the cap \(C_h r\) with the prescribed exterior fixed. A root is poor when this quantity is at most k. It then also has \(|A|\le k\).

Fix \(0<\theta<1/2\) and \(2\le q\le3\). Choose \(0<b<1\) sufficiently close to one and a fixed integer h large enough that
\[
           \nu=1-\theta-\theta/b>0,\qquad
                       1-\theta+(h-1)\nu>q .
\]
Take
\[
            k=\lfloor r^\theta\rfloor,\quad
            t=\lfloor r/(10^{20}(h+1)k)\rfloor,\quad
                   C_h=10^6(h+1)^2 .
\]
As before use r sufficiently large in terms of these fixed choices. The first geodesic selection is unchanged. Each short-power cost uses only ordinary prices. Thus the same initial estimate holds, writing \(b_j\) for the number of nodes at depth j,
\[
                   b_0r\ll_h b_1+1+z+\tau_r .
\]

At all later stages, use (1) of [the difference lemma](price_difference_forest.md#1-statement) on the very same physical choices.

* A first-neighbor ball contributes \(O_b(k^{1/b})\) sites in the separation count. Use one tree with turn prices at most \(1000(h+1)t\), on the actual terminal path through the current ear.
* The collection of full components at a node has \(a=O_h(1+k\ln^2(2r))\) members by [the bounded-price rail count](shared_cheap_full.md#1-a-bounded-expenditure-on-short-records), including the bounded number of order exceptions. Its disjoint trees of radius \(2t+1\) with assigned leaves give \(O_{h,b}((k\ln^2(2r))^{1/b})\) starts **in total**.
* At both uses, if the budget parameter in the difference lemma reached k, through \(2k\) turns we would already have \(k+1\) differences. Every individual price in that calculation is from the root list, since the outside cost at \(2k\) turns is at most \(2000(h+1)kt\le r\), and the unchanged base costs at most \((40(h+1)+1+4h)r\). All turns are in the allowed neighborhoods exactly as in [the buffered argument](shared_cheap_forest.md#6-a-third-power-with-constant-size-neighborhoods). Subtracting prices **does not** assert simultaneous realizability of the two paths.

The remaining short direct edges are paid by the same ordinary short-power count and all incomplete components are paid as before. Thus
\[
       b_jt\ll_{b,h} k^{1/b}(b_{j+1}+z+1+\tau_r)
                        + b_j(k\ln^2(2r))^{1/b}.
\]
The last term is absorbed since \(\nu>0\). With \(a_0=k^{1/b}/t=O_h(r^{-\nu})\) and \(b_h\le n/(t-1)\), iteration gives
\[
       \boxed{\displaystyle
          b_0 r\ll_{\theta,h,b}1+z+\tau_r+n a_0^{h-1}/t
                              \ll 1+z+\tau_r+n r^{-q}.}          \tag{1}
\]
Use \(40(h+1)+1\) times r for each protected section, with the original r-step central test. The strengthened count concerns every price queried inside this whole section.

## 2. From differences to simultaneous prices

For any nonempty finite integer sets A and V,
\[
                        |A+V|^2\ge |A-A|\,|V| .
\]
Choose one representative \(x-x'\) of each difference. The ordered pair \((x+y,x'+y)\) recovers the difference, then the representative and y. Use any \(\ell\) independent lists \(A_i\), each with more than k differences. Starting at \(V=\{0\}\) and adding these lists one at a time gives
\[
                         |A_1+\cdots+A_\ell|
                              \ge k^{1-2^{-\ell}} .             \tag{2}
\]
This may be much larger than any single list. Each occurrence in the resulting sum uses only one ordinary option per independent path segment. No copy of a support or reversal of a cost has been made.

For any fixed \(0<\alpha<1/2\) take \(\alpha<\theta<1/2\) and a fixed \(\ell\) with \(\theta(1-2^{-\ell})>\alpha\). Form successive packets of \(\ell\) good sections from the [three simultaneous requirements](cheap_seed.md#2-three-kinds-of-alternatives-on-the-same-window), using (1) for the new count. Discard the fewer than \(\ell\) remaining good sections. The order of the chosen sections may skip gaps, keeping those at their original lengths.

Each packet supplies at least \(r^\alpha+1\) ordinary prices at large r by (2), a unit pair, zero increment and width between \(\ell r/10000\) and \(\ell C_h r\). Include the available unit and proportional changes separately as alternatives at each involved section. Different packets are independent. The [sumset calculation](cheap_seed.md#3-interpolating-and-amplifying) therefore costs \(O_{\ell,h}(r^{2-\alpha})\) at the ends while retaining a fixed positive gain on the length scale of the original geodesic.

## 3. Iteration consequence

Use [the summed interval proof](aggregate_intervals.md) with \(\alpha\) in the role of its seed exponent. In §2 there, use \(r=\lfloor c d^{1/(2-\alpha)}\rfloor\) with c sufficiently small at fixed parameters. The proof of its window bound (3) now uses (1) above, with a fixed number of buffers and the original \(\tau_r\). The number of whole sections needed is a positive fraction of the available sections in each sufficiently large domain. The loss of fewer than \(\ell\) sections is negligible since \(r=o(d)\). The unit test still uses the rank bound at scales decreasing as \((1+j)^{-2}\) in round j, absorbed by its growth factor at any fixed \(q\le3\). The same local logarithm verification applies. The first positive gain may depend on h. Choose the initial crossing fraction in [the three-child proof](expander_sphere_middle.md#2-the-initial-interval-and-the-middle-crossing) smaller than one hundredth of that gain. All criterion and aggregation steps remain valid and need only a fixed number of amplifications at fixed tolerances.

This proves the [aggregate estimate](aggregate_intervals.md#1-statement-with-a-reusable-input) for every
\[
                           Q'=1+q/(2-\alpha)
\]
at the stated rank input q. In particular [the quotient step](quotient_iteration.md#1-a-single-step) works for each of these parameters, since its geometric coloring and signed averaging impose no additional condition on \(\alpha\).

Starting at \(q=2\) as in [§4 there](quotient_iteration.md#4-rates-from-the-trivial-starting-power), take finitely many steps, fixing \(\alpha\) first. The limiting value \((2-\alpha)/(1-\alpha)\) increases to **three**. Thus for every fixed \(2<Q<3\),
\[
\begin{split}
           \tau_s &\ll z(1+L_s/s)+n s^{-Q} L_s^A ,\\
           \sum_{\rm failures} d_i
                     &\ll z+1+n d^{1-Q} L_d^B ,\\
            m_{\rm cyclic}(h)
                     &\ll 1+z+n^{1/Q}h^{1-1/Q}\mathcal L^C .
\end{split}
\]
These are the same rank, aggregate and connected representative conclusions with their stated local and global logs. The local version uses \(z\le\sqrt n\) and the explicit partition. The global version works at arbitrary z. No iteration at a limiting exponent is asserted.

At a single guarded J with intrinsic distance d, choose any fixed \(a>1/3\), and \(Q<3\) with \(aQ>1\). For sufficiently large
\[
                         \boxed{ d\ge C_a(z+n^a) }
\]
one has every price from \((1+\epsilon)d\) to \((2+\mu)d\) with both open balls protected, as in [the strict conclusion](expander_sphere_strict.md). Here \(\mu=(\lambda-2)/10^5\) with the corresponding input \(\lambda>2\), and the coefficient also depends on \(\epsilon\) and the fixed inputs. The global logarithmic form of the aggregate estimate suffices since \(aQ>1\). The threshold applies to physical distance. It does not assert a lower bound of that strength for the outside expansion of X.

## 4. Checks

The [difference checks](price_difference_check.py) verify bounded-turn ranks by enumerating physical paths, shifts of the straddling lists, actual packet sums, the decimal counterexample and rational exponents through finite iterations. [Receipt](price_difference_check.txt). These controls test the combinatorics and parameter choice. The constants in the underlying local graph theorems remain unevaluated.

For completeness, the final [localized girth comparison](quotient_iteration.md#3-back-to-short-span-codimension) gives \(O(z\ln(2s)/s+n s^{-Q}\ln^A(2s))\) in the local case. The 1 in the support bound at positive rank is absorbed in its power term. If \(z\le1\), the first term is less than \(1/2\) at sufficiently large fixed s even with its coefficient. It can then be absorbed whenever the rank is positive, and bounded s needs only hereditary sparsity. Thus the short-span tail at either 2-connected minimum, or one actual lobe, has no additive constant.
