# Vertex expansion at every fixed exponent below four ninths

1 January 2027 UTC. This is a finite-test route after [the Pass 804 scope audit](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-804.md). The new input is [a count on separate long links](long_links.md). For the smaller scales we use [the chain argument](expander_chain_scale.md), which uses only the armed-bin part of the older distance calculation. Neither part requires the disputed uniform all-scale path exponent, the physical circumference power estimate, or the ordinary multiplicative margin. All order and degree tests below concern the physical graph itself.

## 1. Uniform statement

Let N be any numerical cutoff, with no nonempty simple dyadic-free graph of minimum degree at least two and at most one bivalent of order **strictly below N**. Infinity is allowed. Let X be simple and dyadic-free, of order \(2\le u\le 2N\), with d sites below degree three. For every fixed \(a<4/9\), \(a>0\),
\[
          \boxed{\alpha(X)\le C_a\big(d/u+u^{-a}\big).}           \tag{1}
\]
Here \(\alpha\) is outside vertex expansion at nonempty sets up to half the order, and \(C_a\) is independent of N under the [written finite inputs](expander_finite_test_rate.md#5-inputs-and-scope). At either actual minimum of order n, this gives \(\alpha(G)=o(n^{-a})\) and a balanced separator of size \(o(n^{1-a})\). Take a slightly larger fixed exponent for the little-o conclusions. This is an asymptotic upper estimate with no evaluation of \(C_a\). It does not eliminate a single finite possible first witness.

We may take \(a=1/(2+\gamma)\) with \(1/4<\gamma<1/2\). Work at \(u^{1/4}\le t\le C_0 u^a\), for integral t and fixed \(C_0\), with expansion at least \(1/t\) and \(d\le C_1 u/t\), for any fixed \(C_1\). Write \(k=u/t\gtrsim t^{1+\gamma}\) and \(L=\lceil\log_2(2u)\rceil=O(\ln t)\). The goal in the marked version is the same structural stop as in [the finite test transfer](expander_finite_test_rate.md). In the unmarked expansion application we use \(C_1<1/128\), so that stop is impossible. No divergence of the ratio \(d/(\alpha u)\) is needed.

## 2. A gap with upper exponent greater than one half

Use any trial P of [the rank-protected access argument](expander_shield.md) with the actual link properties of [the physical reduction](expander_finite.md#2-geometry-and-the-integer) and its 3-connected skeleton T. The explicit count and the surviving implicit boundary are \(o(k)\). Every lifted simple T cycle of price at most \(R=tL^{22}\) has at least three real anchors, and its price is a signed sum of at most three current switches by the three-exit test. The doubled price of **every option on an individual link** is a signed sum of at most nine switches by [the short theta](signed_shift_gap.md#2-literal-doubled-prices). That construction uses the ordinary graph with the link suppressed. Two internally disjoint alternative paths cost \(O(tL)\) in total, and the chosen option itself costs at most \(8t+1\). All three cycles are actual. We used only internal tests in these two statements.

For fixed
\[
                     1/2<y<1,\qquad 0<x<y,
                \qquad A=t^x,\ B=t^y ,
\]
some positive signed sum of at most **eighteen ordinary offers** lies in \([A,B]\). Suppose otherwise. By the doubled price test each T edge has minimum below \(A/2\) or above \(B/2\). Call the latter edges heavy. Since the doubled difference between two prices on one link is also excluded, [the aggregate test](long_links.md#1-the-packing-result) proves that there are just \(o(k)\) heavy edges in total. That argument permits arbitrarily many different poles and an arbitrary number of links at one pole.

It remains to check that a collection of this size cannot block all medium cycle prices in T. Give each edge its true minimum weight. Partition the edges by overlap on cycles of cost at most B, taking singleton classes also. Every generating cycle costs less than A. As in [the short-class argument](gap_support.md#2-how-many-shared-sites), the diameter of each nonsingleton class is below A. Starting from a short cycle and moving one designated edge at a time while fixing a second gives this by increments at most A. The weighted circumference is below A as well by [the shortening test](expander_series.md#2-a-middle-length), since \(10A<B\). None of this uses a bound on the codimension of the short span.

The treewidth of T is \(\Omega(k)\). Extend any tree decomposition to P by attaching bags for entire links and anchor groups at a cost \(O(t)=o(k)\) in bag size. A centroid bag in P is a balanced separator of size \(\Omega(k)\) by expansion. Hence there is more than one class, since a graph with all cycles shorter than A in unit steps has a depth-first decomposition of bag size at most \(A+2=o(k)\).

Form the bipartite incidence graph I of classes and sites shared between classes. Every node has degree at least two. The number of incidences is \(O(1+r)\) where r is its cycle rank. Indeed there are at most \(6r\) incidences at nodes of degree above two. A nonsingleton class of degree two has a private site. Its complement cannot have a site beyond the two contacts by 3-connectivity of T, so the remaining graph is just their possible single edge. There is at most one such exception. A degree-two site node must see a nonsingleton class by the minimum degree of T. This proves the count including all singleton centers.

Remove just the heavy centers to form \(I_0\). They are all singleton edge classes and have two incidences each. The remaining graph has girth greater than \(2B/A\). Indeed from an incidence cycle on m class nodes choose within each a shortest passage between the indicated two sites, of cost at most A. The sum is an even edge set, nonzero in the contact parity at a chosen used class. At \(mA\le B\) its simple-cycle decomposition would use only generating cycles, all having zero such parity, impossible. This test makes no physical cycle by concatenating through repeated sites.

By the elementary [girth calculation](gap_support.md#3-cutting-only-the-light-graph) the rank of \(I_0\) is
\[
                   O((1+r) A\ln(2u)/B)=o(1+r).
\]
Every removed center costs at most two in rank, so \(r\le o(1+r)+o(k)\) and hence \(r=o(k)\). Delete all the shared sites of I from T. Every remaining component belongs to a single original class. Add the deleted \(o(k)\) sites to every bag in the depth-first decompositions of the remaining pieces, and connect the decompositions arbitrarily. The resulting bag size \(o(k)+A+2=o(k)\) contradicts the treewidth bound. This proves the signed request using no long coefficients and no appeal to a true minimum in place of the numerical comparison cutoff.

## 3. Reaching the upper scales

Fix \(1/4<\theta<\gamma\). In addition to §2 we have

* a signed request between 1 and a fixed \(D_0\), by [the bounded phase](expander_finite_test_rate.md#2-two-signed-requests-in-every-trial),
* a signed request in every \([t^x,t^y]\) with \(0<2x<y\le1/2\) by [the chain calculation](expander_chain_scale.md#2-selecting-the-heavy-parts).

Here the latter proof needs \(1+\gamma-3x>0,\ \theta<\gamma,\ 3x<2y\) and \(4x<1+\gamma+y-\theta\). These all hold since \(x<y/2\le1/4\). In particular the number \(j\gtrsim k/t^{3x}\) of heavy links tends to infinity. The order \(w=O(j t+D+h)\) in that proof uses only retained physical parts, their light runs, and the h previously used labels. Its bin exponent can be chosen strictly between \(\max(1-y,x)\) and \(1+\gamma+y-3x-\theta\). These are the exact places the earlier hypothesis \(\gamma>1/2\) had been needed for y near one. The bounded request uses the [armed count](expander_armed_only.md#1-a-qualitative-part-of-the-deletion-argument) at \(D\gtrsim k,\ h\le t^\theta L^{10}\), with only \(\gamma>\theta\). Each request uses at most \(O(L)\) signed terms, allowing one current exterior offer at a time at a fresh label for the station argument. The larger-y test of §2 uses no exterior offer at all.

Choose a fixed \(c<1/2\) sufficiently close to \(1/2\) so that \(\theta/(1-c)>1/2\). Starting at \(y_1=\theta\), set \(x_i=c y_i,\ y_{i+1}=\theta+x_i\) until reaching the first \(y_j>1/2\). Finitely many steps suffice by the geometric sum. Now choose \(x_i=y_i-\theta/2\) on the upper scales, with the same update, until \(x_i+\theta\ge1\). The sequence is strictly increasing and all its requested bands have \(0<x_i<y_i<1\). This supplies a finite ladder with
\[
                    y_1=\theta,\qquad
                    y_{i+1}-x_i=\theta,\qquad
                    1-x_{\rm last}\le\theta .
\]
The length of the ladder depends on \(\theta\), never on u. With an integer initial difference at most \(D_0\), [one adaptive batch](expander_signed_scale.md#1-an-adaptive-batch) gives each new effective difference at cost \(O(L^2)\) actual activations. These differences can have translated offsets because a selected exterior option might be shorter than its internal one. Use [the two-coordinate grouping](expander_activation.md#3-coarser-scales-with-arbitrary-offsets) to retain a baseline divisible by the bounded step and finish with ordinary offers alone for the last bounded residue purchase. With final geometric upper price R, every scale ratio costs at most \(O(t^\theta L^{22})\). Thus the total number of activations is \(O(t^\theta L^{24})\). Equivalently, choose the last upper-scale x strictly closer to y if \(x+\theta=1\), leaving a strict power saving for the logarithms at R. Then the number of activations is \(O(t^\theta L^2)\). We use this latter choice. It remains a legal larger-y request by §2.

## 4. Physical return, budget and comparison

Use the parameters of [the first finite transfer](expander_finite_test_rate.md#1-estimate-and-scales)
\[
 R=tL^{22},\quad M_0=t^{1+\theta}L^{29},\qquad
 M_1=t^{1+\theta}L^{31},\quad K=t^{1+\theta}L^{35},\quad
 f=t^{1+\theta}L^{40}.
\]
Here \(M_0=o(M_1),\ M_1=o(K),\ tL^{100}=o(K),\ K=o(f)\) and \(fL^3=o(k)\). Thus the [price stabilization](stable_palette.md) and link integer stabilizations together cost \(O(f L^2)\) explicit losses and \(o(u)\) implicit ones, with surviving implicit boundary \(O(fL^2)\). Every arithmetic prefix through the proposed budget, including provisional closures and all unused reserved alternatives, costs \(O(t^{1+\theta} L^{24})=o(M_0)\) actual sites off the held trees. The label count in the small-price arguments is \(O(t^\theta L^2)\), within the bound used in §3. The reset, last join and renewals cost \(O(t L^{16})=o(R)\) apiece. These inequalities validate the full [one-end construction](expander_shield.md), including the trial order guard and all reserved names.

Before any initial exterior residue corrections, with the closing link retained, this gives the progression of cycle lengths of the stable modulus H through \([2M_0,M_1]\) as in [the activation calculation](expander_activation.md#4-before-learning-that-h-has-an-odd-factor). Indeed the baseline is congruent to the all-internal choice modulo H and the long extension stops within the available \(4R\) correction. Thus H has an odd factor. The [optional phase](optional_batches.md) in a fresh trial comes **first** when a dyadic target is specified. Its used labels stay excluded in all subsequent choices. At its structural stop, or in the bounded-modulus case by the separate single-label probes, [the original marked-deficit test](expander_finite_test_rate.md) forces \(d\ge u/(128t)\). Otherwise the initial residue choice and the arithmetic corrections give one forbidden physical simple cycle. The [same mark-dependent partition](expander_finite_test_rate.md#4-full-star-consequence-without-block-escape) requires only the structural stop at \(d=O(k)\), which holds throughout this argument. At \(t<u^{1/4}\) use the [explicit one-third bound](expander_finite.md).

Taking t at the reciprocal expansion rounded up proves (1). The finitely bounded orders in (1) are charged at the numerical thresholds in this argument, which depend on \(a\) and on the specified finite local inputs, never on the unknown order through which a counterexample might first occur. In particular there was no replacement of a finite numerical test by \(N=\infty\). At every fixed \(0<\epsilon'<a\) the full-star decomposition with arbitrary prescribed d marks including the low sites satisfies
\[
           |Y|+\sum_i |A_i|\ll_{a,\epsilon'}
                       u s^{-a}+d(u/s)^{\epsilon'},\qquad 2\le s<u .
\]
As in the earlier partition, repeated real labels are counted at every group. This gives order \(O_\epsilon(b^{9/4+\epsilon})\) for a side of exterior rate at most \(1/b\) at an ordinary minimum, for any fixed \(\epsilon>0\), or allows the whole graph at smaller order. This is an upper bound on the extraction scale. It supplies no absolute vertex ceiling by itself.

## 5. Finite controls

Run `python -B check_uniform_band.py` with NetworkX. [The script](check_uniform_band.py) and [receipt](check_uniform_band.txt) check the ladder and bin inequalities in rational arithmetic, enumerate the lifted paths of an explicit family with a common pole and a common deleted label, exhaust short doubled-difference tests, and reconstruct actual cycles for the [phase argument](phase_route.md). The geometric controls are not required to avoid powers. The [associated chain checks](expander_chain_checks.txt) test simultaneous substitutions from the theta argument. These tests verify particular operations, independently of the general deductions from the written inputs.
