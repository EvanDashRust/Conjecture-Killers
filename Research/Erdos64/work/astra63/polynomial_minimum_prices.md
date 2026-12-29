# Polynomial physical maxima from true circuit minima, including arbitrary parallel strings

29 December 2026 UTC. Written theorem without a W or V test. We use the [unrestricted reserve calculation](unrestricted_reserve.md), [half-density with polynomial loss](half_density_minima.md), [three reflections](no_raw_prices.md#4-local-quantitative-three-reflections) and [the aligned count](mixed_aligned.md). We give the size parameter explicitly because it still differs from the opened logical circumference.

Let
\[
                     K=\max\left(3,\max_C \sum_{e\in C}d_e\right)
\]
over every logical circuit in every opened atom of a genuine [ordinary derivation](general_pole_geometry.md#physical-bodies-and-decomposition) below the one-defect minimum N. Prices \(d_e\) are the true slot minima. The circuits include the two branches at every parallel node. Write R for the largest sum of the actual slot maxima on one of these circuits. Then with an absolute constant
\[
                           \boxed{R\le C K^{13}.}               \tag{1}
\]
Every true slot maximum and every proper raw maximum is bounded by R. Every terminal price at the root is \(O(K^{15})\) and every physical simple path has length \(O(K^{30})\). These exponents are sufficient for the polynomial reduction and are not asserted to be optimal. In particular no unevaluated density constant occurs in the exponent of (1).

The crucial case is a long succession of parallel choices through one child at a time, with arbitrary opposing prices. The proof first excludes too many very expensive opposing branches by their actual menus. Then a single inexpensive nonbare opposing branch supplies a unit step allowing the remaining shifts to be used even when all of them are even.

## 1. Finding the chain

Suppose \(R/K^{13}\to\infty\). We may increase K to \(\max(K,\lfloor R^{1/14}\rfloor)\) to ensure \(K\to\infty\) and still have this contrary ratio. All minimum and gap bounds used below hold with that enlargement. In particular all raw menus have gaps at most K by switching at their true minima.

Start the maximizing forest at a circuit attaining R and use [the partial expansion](unrestricted_reserve.md#3-the-partial-expansion). Its proof, specifically (1) there with L taken only up to the stop, shows there are \(\Omega(R)\) expanded **plain** nodes. The forest starts with at most K roots, since each selected raw term costs at least one at the minimum. Before stopping there are \(O(K)\) expanded branching nodes, leaves and variable unary nodes. The number of children of branching nodes **that could still be expanded in this partial forest** is also \(O(K)\). This follows from the frontier count before a possible last overshoot, whose children are not expanded.

Removing these branching, leaf and variable nodes leaves \(O(K)\) chains of consecutive unary steps. Take one of length \(n=\Omega(R/K)\). We have \(n\le R\) by strict decrease. Each step is plain or thin, as defined in the cited calculation.

* At a plain step the maximizing branch is just one raw child and two lead edges. The advance is two. The other branch is an actual rung with menu \(A_i\), either a singleton unit edge or a nonbare slot offering a power price at least four and also a consecutive pair, as in [the maximizing-step comparison](no_raw_prices.md#1-actual-menus-and-maximizing-steps). These two price tests use different witnesses if necessary.
* At a thin step, a rigid opening with just the one nonbare slot, there is a one- or two-unit change available on a movement including the child. The total advance at the maximum and a two-track connector are bounded by an absolute T. This uses [embedded loss](embedded_loss.md) on the bare skeleton after deleting the marker and continuing slot and the [two-mark comparison](exceptional_price_bound.md#low-advances-with-two-compatible-caps). The order bound is independent of K. Increase T to at least two.

Use the smaller price of each indicated move, including the lead payments. At plain steps take the two unit leads. The physical nested cycle test and the coordinate convention are those of [the maximizing clock](no_raw_prices.md#the-clock-for-selected-positions). The number h of thin steps is \(o(n)\). Indeed if \(h\ge4\), apply (5) there with total advance bound \(Tn\) and fixed bounds on the thin advances and thin connectors. Positive limiting \(h/n\) would bound \(\log(2Tn)\). The test uses no upper bound on any **plain** connector price.

For plain indices in this chain we now have strictly increasing integer positions \(x_i\) given by the total preceding advances. They lie in an interval of length \(O(n)\), hence also \(O(R)\). For \(i<j\), every sum
\[
                            A_i+A_j+x_j-x_i                    \tag{2}
\]
avoids dyadics. Indeed close from the opposite branch of i to the opposite branch of j through the two leads at i and the actual intermediate two-track choices. At this point no adjustment of those choices is needed. The supports at the two ends are disjoint and no part of the interior child at j is traversed.

## 2. The high-price count

Set \(H=K^{11}\). We claim that only \(o(n)\) of the plain positions have \(\max A_i\ge H\). Write t for the dyadic floor of that maximum. Thus \(H/2\le t\le R\), since each opposite alternative is bounded by the raw maximum of its parent, itself on a circuit above. By [half-density](half_density_minima.md) every menu in this class satisfies
\[
                 |A_i|\ge(\max A_i)/2-\epsilon t,
                       \qquad \epsilon=t^{-2/3}.
\]
Indeed \(K^3\log^{C}(2K)=o(t^{1/3})\). At one such scale each interval of t positions contains
\[
                                O(t^{8/9})                     \tag{3}
\]
of the indicated positions.

This is [the three-reflection calculation](no_raw_prices.md#4-local-quantitative-three-reflections) with the indicated smaller error. Here are the rate checks. In the initial strict-suffix test, a discarded menu has a prefix with excess in twice-cardinality over length at least \(\epsilon t\). Truncate to the first prefix attaining the maximum excess. Its maximum is at least \(\epsilon t\) and every suffix there exceeds half. Applying [the suffix bound](rail_tail.md#how-many-at-one-scale) on these prefixes, one dyadic floor at a time, costs \(O(\epsilon^{-1}\log^2(2t))=O(t^{8/9})\). In the remaining menus the whole-menu deficit and the prefix bound give the required half-suffix tests with error \(2\epsilon t\).

In the reflected color test use \(\eta=\epsilon^{1/3}\). For maxima below \(2t-\eta t\) use position windows of length \(\eta t/4\), testing against \(2t\); for the others use length \(t/4\), testing against \(4t\). The central reflection margin h there is 1 or \(\lceil\eta t\rceil+1\). In either case the three-point count gives \(O(\sqrt{t(h+\epsilon t)})\) positions per window. This uses only the \(O(h+\epsilon t)\) exceptional distances per center, from the complementary suffixes at the relevant power in (2). Since \(\epsilon t\ge1\), the totals are \(O(t\sqrt\epsilon/\eta)\) and \(O(t\sqrt\eta)\), both \(O(t^{8/9})\). This proves (3) with the stated error.

There are \(O(R/t)\) windows at scale t in the whole chain. Thus the total count at all high prices is
\[
                         O(R H^{-1/9})=o(R/K)=o(n).
\]
No loss proportional to the number of intervening thin moves enters this count.

## 3. A low nonbare cap controls a whole interval of steps

Among the first \(\lfloor n/4\rfloor\) steps there is a plain index i with \(A_i\) nonbare and \(\max A_i<H\). Otherwise apart from \(o(n)\) thin or high positions all those steps have a unit opposing edge. Two consecutive ones give a square by (2). Fix such i and a consecutive pair of opposing prices. These prices are at most H.

Fix sufficiently small \(\tau>0\) with \(\tau<1/8\) and \(T\tau<\gamma/8\), for the charged margin constant. Among the next \(\lfloor\tau n\rfloor\) steps there are **fewer than K thin steps**. If there were K, take a simple cycle closing the branch of i against the chosen opposing pair. Inside that branch use all the movements in this interval, independently using the two available choices at K of the thin steps. Finish with the entire price menu of the child at the end of the interval. The fixed leads of i cost two. The two-track choices at different depths concatenate as ordinary terminal substitutions, with reversal permitted. The closing pair at i has its own interior outside this entire branch.

Before inserting the last child, the attainable costs form an interval of width at least K. In fact the initial consecutive pair allows even the increments of two to join, in any order. The interval lower is at most \(H+2+T\tau n\). The last child's maximum is at least \(n/2\), by the number of further steps it supports. Its entire hull is absorbed by overlapping translates using the gap bound K. Thus the resulting cycle interval has excess at least
\[
                         \gamma n/2-H-2-T\tau n>0 ,
\]
since \(n=\Omega(R/K)\) and \(R/K^{13}\to\infty\). This contradicts exclusion of powers of two.

## 4. Ending the plain runs

Split that same interval at its fewer than K thin steps. In each consecutive plain run, keep the positions with opposing maximum below H. They offer either one or a power of two at least four. In (2) the position difference within this run is exactly twice the step-index difference. Thus [aligned service](mixed_aligned.md#counting-lemma) with no type B positions bounds the run length by 14 times the number of discarded positions plus \(O(H)\). Use the first power above H as the cutoff in that lemma. The discarded positions cost \(o(n)\) by Section 2, **once over all runs**, and
\[
                           KH=K^{12}=o(n).
\]
Even after adding back the thin steps this leaves \(o(n)\) positions, impossible in an interval of length \(\lfloor\tau n\rfloor\). This proves (1).

Any slot is on a circuit and every proper raw occurrence is in such a slot. A root route visits at most \(K^2\) slots by the minimum-weight route bound, giving the terminal estimate. The [physical path calculation](first_bad_slot.md#an-effective-order-bound-and-direct-recognition-of-a-witness) now gives the arbitrary-path estimate.

The result controls true maxima even for very unbalanced parallel trees. It does **not** show \(K=O(M)\) when arbitrary signed losses are allowed on the raw terms, with M the maximum opened logical circumference. See [the actual remaining charge](signed_gap_descent.md#4-what-a-superlinear-minimum-would-require). The [finite checks](check_polynomial_minimum_prices.py) and [receipt](check_polynomial_minimum_prices.txt) test the run and reserve arithmetic and a sample of plain chains separately from the structural and asymptotic proof.
