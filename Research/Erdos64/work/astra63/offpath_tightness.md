# Bounded lists of off-path receivers capture almost all nonbare stations

31 December 2026 UTC. This gives a no-rate improvement on [the equal-power test](receiver_escalation.md) using [interpolation with two dense end sets](bookend_interpolation.md). The key extra choice reverses a piece of the path by using one other label. This exposes the station coordinate in an actual **difference** of lengths with the unknown price canceled. A random assignment of *whole* labels retains many such differences in every chosen bin.

## 1. Statement

Use an ordinary derivation strictly below the one-defect minimum N. Let M be its maximum opened logical circumference, tending to infinity, and w the longest interval width of the root menu. Assume \(w=o(M)\). Take a logical terminal path P in a rigid opening with \(n=\Theta(M)\) sites. At some distinct sites x, called stations, select one **nonbare** slot each to a label y in a set Y of \(h=o(M)\) logical vertices **off P**.

* If every label receives \(o(n)\) stations uniformly, the number of stations is \(o(n)\). No upper bound on their prices is needed.
* Consequently for every \(\epsilon>0\), some fixed number of labels covers all but \(\epsilon n\) stations for all sufficiently large members of the sequence.
* If each station has an actual power price at most \(o(n)\) uniformly, allowing one and two, then at most \(n/2+o(n)\) sites are stations. At the [lowest macroscopic opening](arm_access_consequences.md#1-uniformly-small-nonbare-bills), use the power in every slot after the allowed \(o(M)\) omissions.

All assignments in this note are made before concatenating any paths. The difference calculation never calls for two appearances of a shared label on a simple path.

## 2. A bound for every assignment

Cut the path at all its slots above w in maximum, fixing one lift of each remaining rail. There are at most \(C_0\) cuts by [the path bound](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root), taken with an absolute integer \(C_0\) bounding the number of slots above w on **any** simple logical terminal route. The sum of the physical rail site counts is \(n+O(w)\). Use integer coordinates within each.

For any disjoint intervals of length at most T on these rails, assign each label to at most one interval. Within each interval trim to logical endpoints, allowing all its assigned stations and the arms to the assigned labels. Between its endpoints use any simple traversal in this system, with straight portions of the rail held at their old prices. Interval menus of actual lengths add independently, with the unused portions of P held fixed. Indeed the different intervals have disjoint rail vertex sets and disjoint off-path labels, and each slot is private off its ends. All the traversals lift from logical paths.

Call an interval expensive if some traversal uses a slot above w. There are at most \(C_0\) expensive intervals by simultaneous choice. They account for at most \(C_0(T+1)\) stations. Each remaining menu has diameter at most \(T+C_1 w\) by the same path bound, since the only added steps are nonbare. It has a unit change if some label has two stations there. By [the shared-arm count](dense_star_arms.md#1-geometry), its excess cardinality is at least a constant times the number of stations less the number of used labels. Choose one anchor per label, taking all the other stations as starts, with unit counting weights. The transit via an anchor has linear cardinality in its maximum and a unit pair by [ordinary slot counting](rigid_width_exit.md#2-a-bounded-number-of-real-splits) and integer addition.

Thus [uneven addition](uneven_sumsets.md#an-uneven-sumset-test) bounds the sum of the excess cardinalities by \(O(T+w+1)\). Otherwise the independent sum would have interval width greater than w. Singletons can be held fixed. In total the number of stations assigned to intervals containing them is at most
\[
                        C(T+w+1)+h                              \tag{1}
\]
with an absolute C. The assignment can use any subcollection of a label's stations in its interval.

## 3. Finding four ordered groups inside many bins

Suppose every receiving load is \(o(n)\), yet there are at least \(\delta n\) stations for fixed \(\delta>0\). Use large fixed integers L, k, in this order, before taking n large. Put \(B=\lceil n/k\rceil\). Split each rail into successive bins of B sites with a possible short last bin. Use k large enough that there are at most \(2k\) bins. Split each bin into at most L subbins of at most \(\lceil B/L\rceil\) sites each.

For each label y write \(m_y\) for its largest station count in **one subbin anywhere**. Assign y to an attaining subbin. By (1),
\[
              \sum_y m_y\le C(\lceil B/L\rceil+w+1)+h.
\]
Within *each bin*, omit from consideration as starts the first occupied subbin and last two occupied subbins of *each label*, only omitting stations of that label. The total loss is at most \(6k\sum_y m_y\). Taking L sufficiently large in terms of \(\delta,C\), this is at most \(\delta n/3\) for late graphs. These omissions do not remove the contacts from the graph.

There are therefore at least \(\delta k/4\) bins with at least \(\delta B/8\) remaining starts for large n. Keep all these bins. In each one there are four specified subbins in order such that a set X of at least \(\delta B/(8L^4)\) starts in the second has the following property. The label of each start also occurs in the first, third and fourth. This follows by choosing the three witnesses for each retained start and using pigeonhole.

In each kept bin choose a guard label from such a start, different across the bins. Reserve its first and third subbin occurrences \(a<b\) and a fixed true transit of length g through it. Remove *all* chosen guard labels from every X. This is possible with at most \(2k\cdot o(n)=o(B)\) lost starts per bin since k is fixed. Retain \(|X|\ge\rho B\) for \(\rho=\delta/(16L^4)\). For each label still represented in X choose a fourth-subbin occurrence z of that label, fixed for all its starts in X.

## 4. A difference with no price term

Suppose some of the remaining labels are assigned to this bin. Include the guard as well. Let A be the interval menu for the whole bin as in §2, translated by its minimum. If \(x\in X\) is assigned here, take one fixed price p of its jump to z through its label. The two paths below are alternatives, with external bin endpoints held fixed.

* Go straight to x, jump to z, then continue straight.
* Go straight to a, jump to b by the guard, go **backwards** to x, jump to z at that very same price, then continue straight.

They are simple because \(a<x<b<z\) and the labels differ. Subtracting the second price from the first gives
\[
                       2x-a-b-g\in A-A .
\]
In particular \(2(x-x')\in 2(A-A)\) for every two assigned starts. Here 2 before a set denotes twofold addition.

## 5. A single allocation works

Choose \(C_0+2\) kept bins as candidates for the two dense end sets. Assign each non-guard label independently to one kept bin, giving half the probability mass uniformly to those candidates and half uniformly to the other kept bins. Each probability q is positive and fixed as n increases.

In each X the number of assigned starts has mean \(q|X|\) and variance at most \(|X|\max_y|\{x\in X:x\to y\}|=o(B^2)\). Thus with probability tending to one the candidate bins each have at least \(\rho B/(4(C_0+2))\) assigned starts. Their menus have at least \(c_2 B\) lengths by [the shared-arm count](dense_star_arms.md), using the z's as anchors. Here and below positive constants in signed or ordinary cardinalities are independent of k.

In any one kept bin there are at least \(\rho^2 B/2\) differences \(x-x'\) with at least \(\rho^2 B/4\) representations in X. Indeed there are at most \(2B\) values and at most B representations per value, with at least \(\rho^2 B^2\) representations in all. At a fixed such difference a given label occurs among at most twice its load in the ordered pairs. Greedily keep pairs whose label sets are disjoint from one another. The number kept tends uniformly to infinity, since each choice costs only \(o(B)\) pairs. Each survives independently with probability at least \(q^2\), including a possible single-label pair. Thus the expected fraction of these differences lost is \(o(1)\). With probability tending to one at least half survive.

The number of bins is fixed in this limit. Choose an assignment with both conclusions in every applicable bin. In each kept bin
\[
                       |2(A-A)|\ge \rho^2 B/4 .
\]
Each menu includes a unit change by variation on a jump. Omit all expensive bins, at most \(C_0\), holding their rail sections fixed. Every other A lies in \([0,2B]\) for late graphs by §2. Two candidate bins remain for the dense end sets. With these and sufficiently many remaining bins, [interpolation §§1–2](bookend_interpolation.md) gives an interval of width at least B in the independent sum. For example use \(D=B,\ K=2,\ h=2,\ L_{\rm test}=12\) and \(\gamma\le\min(c_2,\rho^2/4)\) there. The first dense set and boundedly many other sets fill a length \(12B\) window up to fewer than \(\gamma B\) omissions. The second dense set fills the interior. This requires only a fixed threshold on k after L, because \(\delta k/4-C_0\) bins were available. All unused bins can be held straight. Translating back gives \(w\ge B\), contradicting \(w=o(n)\). This proves the first assertion.

## 6. Tightness and the power test

If the bounded-list assertion failed, on a subsequence deleting the j largest labels would leave \(\epsilon n\) stations with \(j\to\infty\). Each remaining load is at most \(n/(j+1)\), contrary to the first assertion.

Given the additional power hypothesis with upper bound D, keep such a list of bounded size b for fixed \(\epsilon\). At each label use **the same** budget D, so their total is at most \(bD=o(n)\). Apply [the direct power test](receiver_power_scales.md#2-density-at-every-price-scale) on each of the boundedly many rails with parameter four. The arms are actual slot paths avoiding the entire rail off their starts. After \(O(bD)\) losses the remaining starts occupy at most half the physical sites plus \(O(D)\) errors. The total rail size was \(n+O(w)\). Thus at most \((1/2+\epsilon)n+o(n)\) starts were possible. Let \(\epsilon\) decrease.

The same half bound holds on any subinterval of linear length, by restriction. It also holds if already occupied labels can all be freed on one genuine replacement preserving the tested rail portions and the indicated private arms. It does not by itself license removing labels from a path that has to visit them.

[Finite controls](check_offpath_tightness.py) and [receipt](check_offpath_tightness.txt) address the reversed segment, the load deletion and popular difference computations. The existence and limiting arguments are written.
