# Any fixed price exponent below one, and every fixed cycle-rank power

2 January 2027 UTC. This is the multi-scale version of [one restart](ear_power.md). We retain **all** separated choices, including long ears at every generation. At a long ear its central test location is reset to a band selected after comparing the earlier displacement scales. The count can then use the first generator threshold r throughout the whole tree. The proof no longer needs to pay by the short-span rank at a smaller geodesic cut. All depths are fixed before the order limit.

## 1. A bounded price comparison

Take X simple, 2-connected and dyadic-free of order \(n\le 2N\) where the one-defect comparison is valid strictly below N. Write z for its actual sites of degree below three, \(\tau_r\) for the codimension of the binary span of the simple cycles of length at most r. Use the geometry and counting in [spacing](restart_spacing.md) and [the local budgets](restart_budget.md), including the [short powered rail count](shared_cheap_full.md#1-a-bounded-expenditure-on-short-records), [difference forest](price_difference_forest.md), and their fixed graph inputs. No decay bound on \(\tau_r\) is required in the following statement.

Fix \(1/2<\theta<1,\ q>0\). There are finite constants \(C,C'\) and fixed buffer choices as in [the root test](restart_budget.md#1-geodesic-bands) such that for any family of tested geodesics whose central r-step parts have disjoint closed \(30(h+1)r\) neighborhoods, the number \(b_0\) with at most \(\lfloor r^\theta\rfloor\) differences of allowed prices satisfies
\[
                   \boxed{\displaystyle b_0 r
                       \le C(1+z+\tau_r+n r^{-q}).}             \tag{1}
\]
All prices used are lengths of simple paths between the root ends through cost \(C'r\), with exterior fixed. Consecutive sections on one geodesic qualify. For these sections all selected alterations can be installed simultaneously. The count alone for unrelated roots does not protect a remote flank of one root from a change at another.

## 2. Physical branching with a scale chosen for the generation

Choose \(\gamma,\beta\) as in the budget proof. Fix \(\omega_*\) strictly between \(\gamma+\theta-1\) and \(\min(\beta,\gamma-\beta)\). Such a choice exists since \(\beta<1-\theta\). Choose \(b<1\) sufficiently close to one for
\[
                   \nu=\beta-\omega_*/b>0 .
\]
Take h sufficiently large for \(\beta+(h-1)\nu/2>q\). Then fix the slack \(\epsilon>0\) in the budget proof so that its \(\omega=\gamma+\theta-1+(h+3)\epsilon\) is below \(\omega_*\). Thus the choices of the slack and the number of steps do not depend cyclically on each other. Use \(t=\lfloor r^\beta\rfloor,\ S=\lfloor r^\gamma\rfloor,\ K=\lfloor r^\omega\rfloor\) and \(k=\lfloor r^\theta\rfloor\). It suffices to take r large.

At the root use the regular sites and the first-step geodesic argument at \(L=40(h+1)t\) as in [the one-reset proof](ear_power.md#2-the-short-rounds). The \(o(r)\) irregular sites and \(O_h(kt)=o(r)\) sites near selected short positive changes are the only additional omissions. As there, a shortest qualifying B ear in case 1 is chosen before any spacing constraint. **All** case 1 starts, whether giving short or long ears, compete in the same maximal first-neighbor selection at the node. Case 4 is selected separately. Let \(u_1\) be the number of selected case 1 ears at all poor roots before restricting to a common type. Then
\[
                        b_0 r\ll 1+z+\tau_r+u_1 .               \tag{2}
\]
The first test is unchanged by the larger buffers. The graph used in the parity count includes only the center with the adjacent steps and the selected low components.

Pool the \(u_1\) choices. Retain the largest group among the short type \(l<S\) and the bins
\([2^j S,2^{j+1}S)\) for the long type. There are \(O(\ln(2r))\) groups. For a long group choose its displacement by [the schedule](restart_spacing.md#1-a-tree-of-choices) after selection. Every selected band can be installed by [the price budget proof](restart_budget.md#3-installing-a-new-band). If short, use the first \(t-1\) open sites. This gives \(b_1\) first-level nodes.

Repeat in parallel over all retained nodes at each depth. Use a separate copy of B for each branch. At depth \(1\le j<h\), write \(b_j\) for the number retained and \(u_{j+1}\) for the number of selected case 1 ears before the next grouping. The same four cases yield
\[
             b_j t\ \ll_{b,h}\ K^{1/b}(u_{j+1}+z+\tau_r+1)
                           +b_j(K\ln^2(2r))^{1/b}.             \tag{3}
\]
For clarity, at a positive-depth node the active set has \(t-1\) open sites of the newest ear. It includes a regular site if the step was long. If short, its entire price accounting goes back to an earlier regular position, using the rule in [the local tests](restart_budget.md#4-the-ordinary-tests-at-a-current-interval). One maximal separated case 1 sublist (before grouping) and one separated sublist for **incomplete** case 4 suffice. Both charge \(O_b(K^{1/b})\) starts per retained first neighbor. Direct chords and all full components together cost the last term in (3). No ordinary contact has been counted by degree. The current low sites and missing-incidence parities use one rank test across the whole level, as detailed next.

At each node use just the current interval with an additional step at either end, and the selected incomplete low components with their actual incident edges. Keep the [case 3 and 4 parity rows](cheap_branches.md#2-charging-one-round) on that graph. The [largest displacement proof](restart_spacing.md#3-the-largest-intervening-displacement) shows that no other node of this root can introduce an extra incidence at any of the tested sites. At different roots all tested sites and incident edges lie in the stated separate neighborhoods. The total distance traveled from the central starts through h ears is at most \(4hr\) before the local tests. Even if a remote original flank of another P intersects this neighborhood, its untested edges are not included in the parity graph. The projection bound therefore gives \(2(\tau_r+b_j)\) charged missing sites and the original lows cost at most z. The \(b_j\) term has been included in the last term of (3). All four-case prices for this parity calculation use \(D=r\), including after a short step.

If a generation has no candidate children take all further counts as zero. Otherwise \(u_j\ll b_j\ln(2r)\) by the common grouping, at each positive index j. The last term in (3) is absorbed since \(\beta>\omega_*/b\). It follows that
\[
              b_j\ll r^{-\nu}\big( b_{j+1}\ln(2r)+z+\tau_r+1\big).
\]
Finally \(b_h\le n/(t-1)\) by the disjointness of the final active intervals. Equations (2) and (3) now give (1). Indeed the multiplier on \(z+1+\tau_r\) is bounded, and the residue from the last generation costs
\[
               O_h\big(n(\ln(2r))^h r^{-\beta-(h-1)\nu}\big)
                                      \ll n r^{-q}.
\]
At every noninitial depth the loss in choosing a common scale is paid by the polynomial gain in (3). This is why no dependence of h on n or r is needed.

## 3. A hierarchy of rank bounds with a direct start

Use the [aggregate test](aggregate_intervals.md#1-statement-with-a-reusable-input) and its logarithms \(L_s\), with the following explicit inputs.

* Use strict numerical comparison and the finite physical tests used above, the [fixed local alternative](expander_local_alternative.md#1-the-local-alternative), the [bare spread inequality](middle_spread.md) and [uneven addition](../../astra63/uneven_sumsets.md#an-uneven-sumset-test).
* For amplification use the [factor-two crossing estimate](../../astra63/weighted_crossing.md#application-to-proper-crossings) and the [two-ended multiplicative crossing estimate](../../astra63/weighted_damage.md#physical-conclusion) at fixed slope \(2<\lambda\le5/2\), with their respective order guards. Set \(\mu=(\lambda-2)/10^5\). The strict step uses this separate positive margin.
* For **local** logarithms use also the [explicit finite partition](expander_partition.md#1-partition-statement) and \(z\le\sqrt n\). The global version has neither extra requirement.

We prove for **every fixed real \(Q>1\)**, at some fixed log exponents A,B,
\[
 \boxed{\begin{aligned}
       \tau_s&\ll_Q zL_s/s+n s^{-Q}L_s^A \qquad(3\le s\le n),\\
       \sum_{\rm failures}d_i&\ll_Q1+z+n d^{1-Q}L_d^B .
 \end{aligned}}                                                  \tag{4}
\]
Here the second line uses pairwise disjoint guarded induced domains in X with intrinsic distances \(d_i\ge d\ge2\). A test fails if at least one integer from \((1+\epsilon')d_i\) through \((2+\mu)d_i\) cannot be attained by a path satisfying the two-open-ball restriction, at any fixed sufficiently small \(\epsilon'>0\). Constants may also depend on this tolerance and all the fixed inputs. This is one assertion per Q. We make no uniform growth claim on the constants as Q increases.

**Start at \(q=1\).** Take a minimum connected representative of the quotient by the s-short span as in [the kernel proof](expander_quotient_support.md#2-a-replacement-in-the-kernel). It has rank \(\tau_s\), is injective on its cycle space and therefore has girth above s. Its number of cyclic edges m is at most \(8n\) by [the five classes](radial_label_rank.md#1-prescribed-physical-connections-inside-each-component) for large n. The [global girth inequality](expander_sparse_prices.md#2-girth-in-terms-of-rank) gives \(\tau_s\ll m\ln(2n)/s\) at nonzero rank. Locally, use [the partition calculation](quotient_iteration.md#3-back-to-short-span-codimension), with the modifications below. Thus the first line of (4) holds at q equal to one. This start uses **no** signed distance escape or power saving on disjoint paths. The independent inputs above are still necessary.

**Step from q to \(1+q/(2-\alpha)\).** Choose any fixed \(0<\alpha<1\), then \(1/2<\theta<1\) with \(\theta>\alpha\) and a fixed number of consecutive successful sections in a packet so that the [difference-to-prices bound](price_difference_seed.md#2-from-differences-to-simultaneous-prices) gives at least \(r^\alpha+1\) prices per packet. By (1) and the first line of (4) at q, the summed cost of failing the bounded difference test on all separated sections is \(O(1+z+n r^{-q}L_r^A)\) when \(r\ge L_r\).

Use [the aggregate proof §§2–5](aggregate_intervals.md#2-summed-cost-of-the-initial-intervals) with the new count, \(r=\lfloor c d^{1/(2-\alpha)}\rfloor\), and the present fixed buffer length \(200(h+1)+1\) in units of r. To make precise the replacement of the former parameter ranges:

1. The central quarter in each domain has clearance \(d_i/3\) for the short tests, enough for \(30(h+1)r\) as \(r=o(d)\). Each of a fixed positive fraction of the \(\Omega_h(d_i/r)\) complete windows can supply a difference count, a unit change and a proportional rise unless the failures already pay \(\Omega_h(d_i/r)\). The rank cost throughout the unit growth is still absorbed since \((j+1)^{2q}\) has fixed degree. In the middle test the local logarithm is paid by disjoint orders, and, for global logs, one increases the log exponent so the result is trivial when r is too small a multiple of \(\ln(2n)\).
2. Total width on retained packets is at least \(c_h' d_i\) with some fixed \(c_h'>0\). The loss in uneven addition is \(O_h(r^{2-\alpha})\), including constants depending on the packet size. Choose c sufficiently small for both endpoint losses. Thus the seed gain used in [three-child amplification](expander_sphere_middle.md#5-overlapping-intervals-and-the-exact-price-bill) is a smaller fixed positive number as needed. Use a first crossing fraction below one hundredth of this gain. The number of amplifications stays fixed. For the last [strict gain](expander_sphere_strict.md#1-statement) use the proof there verbatim, since it starts with the already amplified interval arbitrarily close to twice the distance.
3. The failure charges for all the current crossing tests remain \(O(1+z+n d^{-q}L_d^A)\) after fixed changes of constants and scales. We need only \(q\ge q/(2-\alpha)\). Thus at every step the second line of (4) holds with exponent \(1+q/(2-\alpha)\).

Apply [the four-color quotient argument](quotient_iteration.md#2-a-constant-coloring-and-independent-changes) at that exponent. It bounds the number of cyclic edges of the minimum connected representative of **any** positive rank j by
\[
              O\big(z+n^{1/Q}j^{1-1/Q}\mathcal L^C\big)          \tag{5}
\]
at the new \(Q=1+q/(2-\alpha)\). Here \(\mathcal L=\ln(2+n/j)\) locally and \(\ln(2n)\) globally. The possible additive constant is absorbed since \(1\le j\), and the whole X suffices for \(j>n\).

For local girth at an arbitrary fixed target \(Q_*\ge Q\), use the partition cutoff \(s^{3\lceil Q_*\rceil+6}\) in place of \(s^{12}\), starting at \(q=1\) with this same cutoff. For cutoff below n the repeated-name charge of the finite partition is
\[
             O_{Q_*}(n s^{-Q_*}\ln(2s)).
\]
Indeed for cutoff V the damage term \(z(n/V)^{1/6}\le n^{2/3}V^{-1/6}\le nV^{-1/3}\). At cutoff at least n use the global entropy calculation directly since then \(\ln(2n)\ll_{Q_*}\ln(2s)\). Thus the localized rank is at most \(O_{Q_*}(m\ln(2s)/s+n s^{-Q_*}\ln(2s))\). This is the same exponent conversion as in [the girth step](quotient_iteration.md#3-back-to-short-span-codimension), now retaining \(zL_s/s\) when its term pays. With global logs no partition is used. This proves the first line of (4) at the new Q.

Given the desired finite exponent, fix \(\alpha<1\) sufficiently close to one so that \((2-\alpha)/(1-\alpha)\) exceeds it. Iteration \(q\mapsto1+q/(2-\alpha)\) starting at one crosses that target in a finite number of steps. Choose \(Q_*\) above the last exponent. Weakening that last exponent yields (4)–(5) for the given target. All losses of fixed constants and logarithms occur only at this finite list of steps.

## 4. Physical implications and remaining gap

* For **any fixed \(a>0\)**, a single guarded test in X has all the protected prices through the strict slope when \(d\ge C_a(z+n^a)\). Take \(Q>1/a\) and increase the coefficient to absorb the one-domain failure bound. This holds with global logs at arbitrary z and needs no local partition.
* At bounded z, the local version gives \(O_w(n)\) for the sum of the w-th powers of the lengths of any minimum total length cycle basis, for **every fixed \(w>0\)**. For sufficiently large s, \(O(z\ln(2s)/s)\) is less than \(1/2\) and is absorbed when the codimension is positive. Select \(Q>w\) in (4) and sum on dyadic scales by [the basis exchange proof](expander_basis_moment.md#1-statements). In the global version, even without this summation, the largest required generator length is \(O_a(n^a)\) at bounded z, for every such a.
* At a two-terminal or many-label test the actual exterior path still has to be controlled. The prices in a subgraph off a deleted set cannot be used with z counted before deletion unless the guard has been checked. This theorem supplies no unconditional lower bound for the vertex expansion of a growing induced block at the requisite exponent.

## 5. Checks and scope

Run [the restart checks](restart_check.py) with NetworkX. [The receipt](restart_check.txt) includes the schedule with nonmonotone displacements, earlier-band budgets, arithmetic for targets through 128 and weighted chains exhaustively checked for short alternative ears. The harness counts only requests with new open sites in the latter fixtures. The first draft inadvertently included an existing base link and produced no intact-ancestor cases. It now excludes those links and asserts nonzero coverage for both outcomes. For the separate price and aggregate steps also run [the tree checks](price_difference_check.py), [the earlier price tests](cheap_check.py), [the intrinsic guards](expander_sphere_checks.py), and [the local path controls](interval_check.py). These are tests of the finite steps. No assertion of formal verification or effective numerical evaluation of the imported constants is made.
