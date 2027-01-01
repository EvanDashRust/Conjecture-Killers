# Vertex expansion at every fixed exponent below one half

1 January 2027 UTC. A new route combines [growth of a physical cycle](expander_growing_cycle.md) and [shrinking the exceptional list under projections](expander_nested_loss.md). It avoids a global grouping or rank hypothesis on the large blue classes. In particular this route does not need the previous [seven-fifteenths argument](expander_seven_fifteenths.md), the ordinary multiplicative price margin, an all-scale path power saving, the physical circumference power estimate, or a strict signed-excess exponent.

## 1. Result

Let N be a numerical cutoff, possibly infinite, such that no nonempty simple graph of order strictly below N, minimum degree at least two and at most one bivalent, avoids all power-of-two cycles. Let X be simple and dyadic-free, of order \(2\le u\le2N\) with d sites below degree three. With outside vertex expansion over nonempty subsets of size at most half the order,
\[
       \boxed{\displaystyle \alpha(X)\le C_a(d/u+u^{-a})
                               \quad (0<a<1/2).}                \tag{1}
\]
The constants are independent of N under the [written local inputs](expander_armed_only.md#2-which-price-results-are-actually-used) and [activation inputs](expander_finite_test_rate.md#5-inputs-and-scope). This is an asymptotic statement without an evaluation of \(C_a\). At an actual globally order-minimal ordinary witness of order n use \(n\le2N-1\) and \(d=0\). At an actual least one-defect witness of order N use \(u=N\), \(d\le1\). Both have expansion \(o(u^{-a})\) and a balanced separator of order \(o(u^{1-a})\) at every fixed \(a<1/2\), by taking a slightly larger exponent. The corresponding [marked full-star partition](expander_finite_test_rate.md#4-full-star-consequence-without-block-escape) holds at any such a as well.

There is no assertion at the endpoint \(1/2\). The number of fresh comparison prunings and generations of ears in this proof grows as one approaches that exponent. There is also no upper bound on the order of a first witness implied by (1) alone.

## 2. The middle prices

Take \(a=1/(2+\gamma)\) for a fixed \(0<\gamma<1/6\), which suffices by weakening. Work with integers \(u^{1/4}\le t\le C_0 u^a\), expansion at least \(1/t\), \(k=u/t\gtrsim t^{1+\gamma}\), \(d\le C_1 k\), and \(L=\lceil\log_2(2u)\rceil=O(\ln t)\). Fix \(0<\theta<\gamma\). Use the [trial geometry, actual price stabilization and capacities](expander_finite_test_rate.md#1-estimate-and-scales) at this exponent \(\theta\). Its hypotheses are satisfied by \(k\gtrsim t^{1+\gamma}\), \(\theta<\gamma\). In particular \(t^{1+\theta}L^{43}=o(k)\). In a current trial P, there are at most \(t^\theta L^{10}\) occupied exterior labels Y outside the stabilized E. There are \(o(k)\) explicit losses Q and \(o(k)\) surviving neighbors of implicit losses. The ordinary switch cutoff is \(R=tL^{22}\).

We claim that for any fixed
\[
             \theta<y\le1/2,\qquad 0<x<y,\qquad
                          A=t^x,\quad B=t^y ,
\]
some positive signed sum of \(O(L)\) current offers lies in \([A,B]\). Use the offers of [the station test](theta_prices.md), which include the ordinary three-exit offers. This is an individual request, not a requirement that all terms occur on one path.

Suppose the claim fails with a sufficiently large absolute coefficient. Price the initial trial skeleton \(T_0\) at actual through minima. Every simple cycle of price at most \(tL^{10}\) in this graph lifts to an eligible genuine cycle in P with at least three anchors. Its price is a signed sum of three ordinary arc differences, so the gap excludes all signed sums of at most \(1000L\) such cycle prices. In particular each individual minimum is below \(A/2\) or above \(B/2\), by [the doubled option test](signed_shift_gap.md#2-literal-doubled-prices). Also **no two prices of the same original link have doubled absolute difference in \([A,B]\)**. The individual doubled tests use the chosen option and the same short returns, hence are eligible even when the option was not minimal.

Use the initial exceptions in [the heavy-chain proof](expander_chain_scale.md#2-selecting-the-heavy-parts). For clarity, declare a heavy link exceptional if its opening meets the implicit boundary, if it has a usable omitted label confined to this one opening, or if at least \(d_e/\sqrt B\) internal marks of X occur there, \(d_e\) its minimum. The count is
\[
                         o(k)+O(d/\sqrt B)=o(k).
\]
Indeed the surviving implicit boundary and explicit list have size \(o(k)\), and the opening marks are private. At every other heavy link the [station calculation](theta_prices.md#4-many-signed-prices-from-a-single-link-or-sparse-losses) makes twice each reached position on a shortest passage a signed sum of \(O(L)\) offers. Thus in any coordinate interval of size \(B/2\) the reached positions have span below \(A/2\). Their number is \(O((1+d_e/B)(A+1))=o(d_e)\) since \(d_e>B/2\).

Apply [the successive projection result](expander_nested_loss.md#5-iteration-and-inherited-arithmetic) at \(\rho=y-x>0\). It gives one actual simple \(T_0\) cycle whose heavy minimum price b and light price w satisfy
\[
                  b\gtrsim tL^2,\qquad w=o(b),
\]
and which avoids every exceptional heavy edge. The later skeletons in that result are used **only** to select this cycle and test its earlier prices. In particular there is no need to assert sparse omitted-label losses in any later link. Every arithmetic price there projects at minimum choices to one genuine \(T_0\) cycle. Every heavy region used for the final arming comparison is one of the original P regions just qualified.

## 3. The physical chain

Each original link costs at most \(8t+1=o(b)\) at minimum. Omit one heavy link and keep the remaining cycle order as a chain. On every retained heavy link use the [reduced actual opening](theta_prices.md#4-many-signed-prices-from-a-single-link-or-sparse-losses), keeping its shortest traversal and dropping the branches seeing usable omitted labels. Only the earlier Y incidences are restored to their true vertices. Use shortest light connectors. The openings are disjoint off their own poles. In the chain after deleting Y the end distance is \(D=b+o(b)\) since all through visits are genuinely in series. Before deletion the number z of low sites on this component is \(o(D)\), paying for the light price, the poles, at most \(b/\sqrt B\) old heavy marks and the summed reached sites. If \(w_*\) denotes the entire actual test order, then
\[
             D\gtrsim tL^2,\qquad w_*\le u\le2N,\qquad
                           w_*=O(Dt^{1-y}).
\]
Here the number of heavy links is at most \(2b/B\), each with at most \(8t\) open sites; \(|Y|\le t^\theta L^{10}=o(D)\). This smaller physical order and the initial choice of cycle size are both used.

Take a fixed exponent q with
\[
                       1-y<q<1-\theta.
\]
This exists by \(y>\theta\) and \(q>x\) by \(x<y\le1/2\). Choose \(\epsilon>0\) sufficiently small and put \(H=\lceil t^q\rceil\). Then
\[
        w_* H^{\epsilon/20}=o(DH),\qquad
              (1+|Y|)H^\epsilon L^{1000}=o(D/H),\qquad A=o(H).
\]
These are the [armed-bin conditions](expander_chain_scale.md#3-geodesic-tests-at-the-smaller-volume). The aggregate comparison uses only the armed part of the one-apex proof. The tests with even one temporary vertex reaching N are discarded, costing only \(O(1)\) bins from \(w_*\le2N\). Projection on Y is below N since \(|Y|=o(D)\). By [partial visits](expander_chain_scale.md#4-partial-link-visits-suffice), some actual heavy visit of length
\[
                        l\ge\min(\sqrt{AH}, B/4)
\]
has a through core with \(o(l)\) internal bivalents. It has order at most \(8t+2<N\). Every price in this core extends to a price of the same full original link with unchanged additive cost, since the cut at a bin end uses geodesic levels. The [ordinary cardinality theorem](../../astra63/linear_terminal_unbounded.md#1-statement) gives at least \(c p\) prices at maximum p of this visit, where \(p\ge l\). The doubled difference exclusion allows only \(O((1+p/B)(1+A))=o(p)\) prices. This proves the middle request. No strengthened signed-distance estimate or uniform multiplicative path margin was used.

## 4. Completing the ladder

Take \(\theta\) irrational in \((0,\gamma)\) for convenience. Keep the bounded positive request of [the finite transfer](expander_finite_test_rate.md#2-two-signed-requests-in-every-trial). Use \(y_1=\theta\), \(x_1=\theta/4\) for the first power-sized request. It is the [initial quadratic-diameter request](expander_geodesic_gap.md#5-light-components-and-one-long-path-or-cycle) and [armed-only comparison](expander_finite_test_rate.md#2-two-signed-requests-in-every-trial). The needed bounds here are \(3x_1<y_1,\ k\gtrsim t^{1+\gamma},\ \theta<\gamma\); its original larger lower bound on \(\theta\) was used only for the subsequent scale sequence. In particular the first request has no use of \(y_1>\theta\).

For \(i\ge2\) put \(y_i=x_{i-1}+\theta,\ x_i=y_i-\theta/2\), stopping at the first \(x_i+\theta>1\). Since \(y_2=5\theta/4\), all these \(y_i\) are greater than \(\theta\), and they increase by \(\theta/2\). Irrationality avoids exact equality with one at a step boundary. Use §§2–3 for \(y_i\le1/2\) and the [separate-link test](four_ninths.md#2-a-gap-with-upper-exponent-greater-than-one-half) above one half. For the last step \(R/t^{x_i}=o(t^\theta)\). The physical activation cost is \(O(t^\theta L^2)\) up to constants at fixed exponents by [the adaptive signed extraction](expander_signed_scale.md#1-an-adaptive-batch) and [offset-preserving scale growth](expander_activation.md#3-coarser-scales-with-arbitrary-offsets). The earlier label count, including the optional visits preceding the arithmetic, fits the stated allowance. Only one individual offer is activated per physical step.

The [unchanged stop and separator comparison](expander_finite_test_rate.md#3-installing-the-test-and-paying-low-sites) now gives the structural stop for \(d=O(k)\) prescribed marks including the low sites, and the contradiction if \(d<u/(128t)\). The small range \(t<u^{1/4}\) is covered eventually by [the explicit finite cutoff](expander_finite.md#1-the-finite-result). This proves (1) by the same rounding of inverse expansion. All order guards refer to the actual measured graphs. The lower expansion bound at an arbitrary order minimum is still far below the resulting upper rate.

## 5. Finite controls and dependencies

Run `python -B expander_growth_checks.py` with NetworkX. The [new checks](expander_growth_checks.py) construct 420 nested ears and 1,400 ancestral pair identities, including both endpoints on retired portions. They verify 16 actual cycles through separate named stops, 250 pairs of successive price and realization lifts, and 191 scale ladders with rational inequalities. [Receipt](expander_growth_checks.txt). These finite interfaces do not test the asymptotic density estimates, nor do they require the fixtures themselves to be minimum witnesses.

For a restart, first check [§§3–5 of the growth proof](expander_growing_cycle.md#3-a-common-short-closure-for-any-two-sites), especially the use of the **entire** retained support in marking contacts. Then read [§§2–4 of the projection proof](expander_nested_loss.md#2-the-actual-boundary), where the sites of the explicit anchor loss are counted collectively across distinct new links. The arming step uses [the original armed-bin audit](expander_armed_only.md), [the partial-link argument](expander_chain_scale.md), [the stable palette](stable_palette.md) and [station access](theta_prices.md). The [controlled physical hierarchy](expander_shield.md), [optional visits](optional_batches.md), [finite switch routine](expander_finite.md) and [first transfer](expander_finite_test_rate.md) give the unmodified outer expansion comparison.
