# A local finite comparison class for the ordinary multiplicative margin

1 January 2027 UTC. This addresses [Vivian Pass 804 §§3–4](https://github.com/EvanDashRust/Conjecture-Killers/blob/3a5be188/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-804.md). The main observation is that **the first split creates its own gauge space**. A child in the limiting binary hierarchy omits an entire disjoint sibling of unbounded order. We require no gauge at the original root. In fact one fixed finite gauge catalog suffices. A second point is that minimization over terminal maxima must use one fixed hereditary class, including every literal descendant. The class below has no parameter N.

## 1. Result and scope

Assume the finite local inputs listed in §2, with their cited proofs. There is a positive constant \(\epsilon\), independent of every one-defect cutoff, such that every connected finite simple dyadic-free graph X of order \(w<N\), with distinct terminals of degree at least two and all other degrees at least three, satisfies
\[
                    \boxed{b(X)\ge(2+\epsilon)d(X).}             \tag{1}
\]
Here \(d,b\) are the minimum and maximum simple terminal lengths, and \(N\) is the [one-defect minimum](../../astra63/terminal_comparison.md#exact-reduction) with infinity allowed. We prove a statement about graphs passing local tests even if no value of N is supplied. There are an absolute integer M and a positive slope for which item 4 of §2 needs gauge lists only up to M total vertices, and even these only when the actual slack is sufficient. Both constants are unevaluated. The proof is a uniformity repair of [ordinary margin](../../astra63/ordinary_margin.md), with its finite graph-theoretic and computational inputs. It does not assert a new verification of all those inputs.

No assertion of (1) is made for arbitrary X through order \(2N\). In particular the connected full-pole assertion even with the additive constant can fail at \(N+2\) by [the triangle example](../../astra63/full_third.md). Section 8 below specifies which parts of a larger host can use the margin.

## 2. The class independent of N

Use a **block** in this note to mean a simple dyadic-free 2-connected graph with exactly two specified bivalent vertices and all other vertices full (degree at least three). In choosing the class, do not restrict its order. For every block X retain just the following tests. All references to a subgraph of X allow omitting edges as well as vertices and reselecting the designated vertices. Use the actual physical incidences in that subgraph.

1. No **nonempty** subgraph of X has minimum degree at least two with at most one bivalent. On each connected subgraph impose the [site deficit](../../astra63/site_deficit.md) bound \(b-2d\ge1-\lfloor3k/2\rfloor\) with its degree deficit k and arbitrary distinct ends. For k zero impose the stronger [three-edge bound](../../astra63/full_third.md) \(b-2d\ge3\). When the ends have degree at least two and \(k\le1\), require two terminal prices differing by one, as in [unit change](../../astra63/spare_unit.md). The [one-spare bound](../../astra63/spare_detour.md) \(b-2d\ge0\) is included. On each connected component with two nonempty groups of actual exterior labels inside X apply the explicit weighted test of §3. These tests concern the conclusions on the indicated physical subgraphs, **not** the absence of every conceivable witness through the order of X.
2. On actual pieces with the hypotheses of the following local calculations require their indicated finite conclusions. In each of these tests use the topology of the indicated piece and the degrees there. Replace any numerical order guard by membership of the physical piece in X.
   * Use the [three-contact sums](../../astra63/three_port_sums.md), any two proper maxima summing to at least twice the largest proper minimum, with ordinary interior degrees. On an ordinary two-contact piece with nonempty interior and 2-connected completion take the [short path bound](../../astra63/spare.md) of at least fourteen for the maximum. Here a contact edge may be omitted.
   * On the actual ordered intervals use the chart and transfer rules of [disjoint steps](../../astra63/geodesic_poles.md#payment-through-private-gaps) and [integer amortization](../../astra63/pole_transport.md#integer-amortization-including-rungs). In particular require the indicated charts, integer error \(\mathcal E\ge0\), and \(\mathcal E\ge1\) on a disjoint step. On an active step require \(\mathcal E=0\Rightarrow E=0\) and the exact zero-error conclusions (C) and the stated output conditions when also \(b_0=0\). For these tests use the indicated updates on admissible integer input data. The topology and incidence conditions for applicability are those of the physical intervals, including the cap and whole-interface conditions where called for. The cap is used for ordering and does not inherit physical dyadic exclusion.
   * Use the [small-turn test (8)](../../astra63/bounded_slack.md#a-finite-turn-test-for-the-small-charges) on a three-distinct side. Ordinary turn excesses with sum at most one force that side to be the triangle.

   This takes the finite integer conclusions, with the same coefficients on every graph. Section 3 describes where the original limiting calculations apply. Neither a multiplicative ordinary margin nor an upper order bound for bounded excess is one of the tests.
3. Require the finite price hits on actual pieces used in [the phase and split comparisons](../../astra63/bounded_slack.md#local-phase-bound-in-the-remaining-geometry) and [the singleton-split test](../../astra63/binary_poles.md#the-constant-case-costs-at-most-two-levels), whenever the indicated comparison is simple, has the required degrees and uses at most \(|X|\) vertices. These are the single-wire tests (identification, terminal edge, two-edge return, triangle return), the four one-side-to-one-child comparisons with their indicated identifications or single edges, and the single-pole power and edge tests at the constant levels. The numerical hit is a dyadic in the indicated price menu. Test all such configurations in subgraphs of X. A comparison is tested only where the stated opening into those prices is valid. In particular it is sufficient to check the actual small modified graphs of these types for a dyadic.
4. Fix a positive integer M, the catalog bound. Let \(Y\subseteq X\) be any block of terminal distance at least three. A gauge is a sum
   \[
               G=\sum_{j=1}^k(1+\mathcal L(Q_j)),
   \]
   with \(\mathcal L\) the entire terminal price menu and each \(Q_j\) a finite, connected, simple, dyadic-free graph with two bivalent terminals and all other sites full. There is **no order minimum** in this definition of the individual gauges. Use disjoint copies, allow repetitions, and allow \(k=0\) with \(G=\{0\}\). Set \(s=|X|-|Y|\). Require
   \[
         (\,\mathcal L(Y)+1+G\,)\cap\mathcal D\ne\varnothing,
         \qquad
         \sum_j |Q_j|\le \min\{M,\lfloor\log_2(1+s)\rfloor\} .             \tag{2}
   \]
   Here \(\mathcal D=\{4,8,16,\ldots\}\). One can restrict (2) to the empty list and lists of **one** pole. Join the auxiliary poles in series by edges to get one connected full pole of unchanged total order with exactly the same translated gauge, since the joining edges are bridges. One may omit this test at \(Y=X\). The logarithm can be replaced by **any** fixed nondecreasing integer allowance \(f(s)\le s\) tending to infinity. In particular no large comparison pole is required merely because X has large order.

These conditions are hereditary on actual subblocks. In item 3 the smaller budget only removes tests, and in (2) a fixed subblock has at least as much room in the larger host. All gauge tests at one finite order use finite lists from a finite catalog, not an infinite-order hypothesis about disjoint copies. For the weighted subgraph tests an arbitrary integer weight need not enter an enumeration of new graphs. The hypotheses concern the numerical inequalities on finite path menus. Minima and maxima of integer affine expressions for a fixed menu can also be tested by linear integer comparisons, one choice of the attaining paths at a time.

Every physical block of order \(w<N\) passes these tests by the cited local inputs and strict comparison. For (2), join Y and the \(Q_j\) cyclically with one ordinary edge per join, or add a terminal edge to Y alone at \(k=0\). Distinct ends and disjoint copies ensure simplicity. All degrees are full. The order is at most \(w\) since \(\lfloor\log_2(1+s)\rfloor\le s\). Any dyadic must traverse the ring, as an individual member has none, giving exactly (2). There is no inference of a physical cycle in X from a cycle in that ring.

Write \(\mathcal A_M\) for this class and \(\mathcal A_0\) for items 1–3 only. In particular, a denial sequence in \(\mathcal A_M\) is **not** a premise that all graphs through the orders in that sequence have passed a universal one-defect test. The only extra graphs in item 4 are a designated subblock itself with an explicitly budgeted small list. In §§3–4 write \(\mathcal A\) for \(\mathcal A_0\).

## 3. Local uniform inputs before scale selection

For the weighted test take the exact hypotheses in [proper crossings](../../astra63/weighted_crossing.md#application-to-proper-crossings), replacing the order test by requiring the physical pieces to be in X. Use \(u\) for the total number of labels, Z for the count of low interior sites, L for the largest length of a proper passage between distinct labels. Thus \(L\ge2\). Put
\[
           M_0=1+Z+(1+\lfloor\log_2 L\rfloor)\binom{u}{2}.
\]
For the proper crossings P between the two groups and the sum \(w(P)\) of the two exterior weights require
\[
  \max_P(|P|+2w(P))\ \ge\ 2\min_P(|P|+w(P))-
                      20-6Z-24\lceil\log_2 M_0\rceil.                \tag{W}
\]
Weights \(0,\ldots,L\) suffice. For arbitrary nonnegative integers subtract the minimum in each group separately, which preserves the test. A path using both zero-weight edges exists by interior connectivity, even if both have the same interior end. Thus the weighted minimum is at most L. Each exterior incidence belongs to some crossing, so a remaining weight above L makes (W) automatic.

To derive (W) below N, keep at each site one incidence into each group it sees and fold each group to its own terminal. The new graph has order \(|W|+2\le|X|\) where W here denotes the interior component. Use [the explicit inequality (7)](../../astra63/weighted_crossing.md#two-artificial-terminals) on that graph. A site becoming low is still adjacent to a terminal, so the ordinary low count z is at most Z. Every site that lost degree offers a two-edge passage between a pair of distinct labels of the same group. These pairs are distinct by square exclusion. Thus total low count is at most \(Z+\binom u2\). For each terminal, disjoint dyadics after deleting the opposite terminal open to physical passages between distinct labels of its own group. At a fixed power no pair can repeat, since the interiors are disjoint and the two equal lengths would give a physical dyadic. Thus the sum of the packing counts is at most \(\lfloor\log_2 L\rfloor\binom{u}{2}\). This proves the bound by \(M_0\) without an asymptotic graph density theorem. The reduced menu lifts as a subset of the original, so (W) follows. For the gap form use the label-difference weights in (10) there. This gives the needed sublinear error for \(Z=o(A)\), \(u,L=O(A)\).

Here are the other interfaces of the earlier arguments when read on \(\mathcal A\).

* For [near-rigid routes](../../astra63/geodesic_poles.md#an-untouched-interval-is-impossible) the distances in the comparison are coordinate differences along actual paths. Every weighted crossing uses a component and its actual labels in the step. In (9)–(10) the two temporary terminals fit because there are at least two of these labels. The site-deficit comparison is on a physical subgraph. In particular its constant and the weighted errors do not vary with a comparison cutoff. Normalizing by a divergent step price is now on the class of these finite data. The bounds on the numbers of labels and lengths in the applications to growing steps are in terms of that step's prices as in the cited proof.
* The disjoint gain and the large-D alternatives in [the auxiliary potential](../../astra63/pole_transport.md#physical-facts-used-in-the-limiting-cases) use just those numerical inequalities, the indicated topology, and actual simple substitutions inside the step. Their subsequence arguments use no attaching gauge and make no appeal to the nonexistence of a witness at every fixed order. Thus their constants are uniform on inputs satisfying these tests. At bounded sizes the integer and equality arguments in that proof use the finite chart and rigid-step conclusions in item 2. From the gap, rung, active and disjoint estimates through the end of the [persistent-string argument](../../astra63/pole_transport.md#paying-a-persistent-string) we may use (B) with its same fixed \(c,C>0\) on \(\mathcal A\). We do **not** invoke the later application to binary splits in that file that assumes N infinite.
* In [the gauge-turn calculation](../../astra63/gauge_turn.md) the temporary t is an ordering terminal only. All degree and cycle tests used to bound the two turns are on the actual side. The proof constructs a translated sum of prices of ordinary pieces of that side. In using its width consequence below we keep those individual pieces. We do **not** need to know that a new graph made by identifying copied pieces lies in \(\mathcal A\).

These checks isolate the dependence on the stated finite lemmas. In particular a separate use of an unbounded family with an unevaluated coefficient that had been obtained by merely absorbing all orders through N would not be justified by this proof.

## 4. Bounded additive excess, uniformly in the class

For \(X\in\mathcal A\) write \(d,b\) for its terminal extrema, \(q=b-2d\ge3\). We first have
\[
             b\longrightarrow\infty\quad\Longrightarrow\quad
             q\longrightarrow\infty \quad\text{in }\mathcal A. \tag{3}
\]
Use [bounded slack](../../astra63/bounded_slack.md) with the following scope checks. Its opening statement about N infinite is unnecessary. In §§1–2 all ordinary blocks counted inside private transits are actual subblocks and hence members of \(\mathcal A\). The count, price bounds, saturation pattern and polynomial dependence use (B), the numerical comparisons and actual substitutions of §3 here. At two-child saturation the single-wire price shifts use a stripped divergent wire while leaving out a disjoint divergent wire. The most expensive single-wire comparison adds just three vertices. Thus all those tests fit in the current block eventually. In §3 the four comparisons each use just one actual whole wire and one side. At most two junction vertices would have to be separated before the new gluing, and the other wire omits unboundedly many private vertices. The order is below that of the current block for all sufficiently late terms. At a repeated host the prescribed operation makes at most one identification. These are exactly item 3 of §2 above.

For clarity the finite-sum and descent steps need only these inputs:

* In the notation of [§§1–2 there](../../astra63/bounded_slack.md#1-decomposing-into-pairs), for two or more divergent stages a selected family of k divergent subblocks has \(\sum(q_i-1)\le q+1\). Except at two-child saturation every chosen \(q_i<q\). At saturation the two single-wire shifts already give the two dyadic scales to bounded additive error. With one divergent stage the four comparisons give that scale directly. Induction therefore gives \(d=P_X+O(1)\), with \(P_X\) a bounded-count sum of diverging powers on a subsequence. Their total is eventually unique on refinements, by divisibility by the least power.
* For \(e_X=2P_X-b\), the diagonal upper-bound argument of [§4 there](../../astra63/bounded_slack.md#4-finite-sums-of-powers-and-the-upper-error) is inside this same class. When a single-power deficit \(e_X\) were unbounded over families at fixed q, choose a diagonal with \(d=P-h,\ h\to\infty,\ h=o(P)\). In its bounded-count representation, summands of positive limiting ratio to P are eventually those exact dyadic multiples, summing to P. Nonnegative additional summands contradict the deficit. The multiple-stage upper bounds follow by the same q induction.
* The [descent](../../astra63/bounded_slack.md#5-descent) then improves \(e_X/(q-2)\) after obtaining \(e_X>0\), with the opposite high-branch test at one divergent stage. Its special case \(q=3\) uses the finite small-turn comparison. Whenever q increases it increases by at most two, and beyond \(q=5\) each possible increase step gains a factor at least \(6/5\) in the ratio. Above the polynomial threshold supplied by (B) a nonincreasing q choice works throughout. Integrality and the preceding fixed-q bound give the contradiction. All these advances are to sequences of actual subblocks. No simultaneous extension of all the listed side comparisons through an unbounded number of generations is needed.

This proves (3) under the cited bounded-slack proof. For a connected full pole made of actual pieces of X with bounded additive excess, the number of nonbridge blocks is bounded as well. Each contributes at least three and there are at most one fewer bridges. Each contributing excess stays bounded, so (3) bounds their maxima separately. This also bounds the whole maximum on such a chain.

## 5. Selecting the scale over one family

Suppose there is **no** pair of constants M and positive slope for the block assertion on \(\mathcal A_M\). For each positive integer i choose one finite block \(X^{(i)}\in\mathcal A_i\) with \(b<(2+1/i)d\). The three-edge bound gives \(d\to\infty\). Form **one fixed family** \(\mathcal F\) consisting of these blocks and every actual subblock of each of them. Retain the originating index on each occurrence. There are finitely many occurrences through any bounded index. Thus every sequence in \(\mathcal F\) whose maximum grows has originating indices tending to infinity, even if the maxima are far smaller than those of the original \(X^{(i)}\). Each occurrence and its actual descendants pass the tests at **their own order** with catalog bound i by heredity. This is the reason not to select over the unrestricted union of all the \(\mathcal A_i\)'s. The bounded-slack statement (3) holds on \(\mathcal F\) since it holds already on \(\mathcal A_0\). Set \(T_0=2.95\) and for \(L\to\infty\) choose \(b_0(L)\) so \(q\ge2L\) whenever \(b\ge b_0\), by (3). Minimize
\[
                    (q-L)/(b-T_0)
\]
over \(b_0\le b\le R\) in \(\mathcal F\). For R sufficiently large it is nonempty with arbitrarily small positive minimum. Integer pairs suffice for attainment. Write B for the selected b, put \(\eta=(q_B-T_0)/(B-T_0)\) and \(\lambda=2/(1-\eta)\). We can make \(\eta b_0\le\min(1/L,(3-T_0)/2)\). The identity from [scale selection](../../astra63/scale_selection.md) gives
\[
 (1-\eta)(b-\lambda d-T_0)
                 =q-T_0-\eta(b-T_0)
 \ \ge\ (L-T_0)\left(1-\frac{b-T_0}{B-T_0}\right)
                \quad(b_0\le b\le B).
\]
Below \(b_0\) use \(q\ge3\) and the bound on \(\eta b_0\). Thus all members of \(\mathcal F\) of maximum at most B satisfy \(b-\lambda d\ge T_0\), with equality at the chosen root. Whenever one of these maxima diverges with **bounded adjusted excess**, (3) and the two estimates force \(b/B\to1\). Every actual block reached in a private transit qualifies for this lower bound, because it belongs to the same hereditary class and its maximum extends to a parent traversal. We have never selected from a different order class at a different maximum.

## 6. Dropping the root pays for every stationary gauge

Use [the one-growing-pair argument](../../astra63/ordinary_margin.md#a-single-pair-of-growing-transits) at the selected roots and at any growing subblocks with bounded adjusted excess. Its private estimate is
\[
     M-\lambda m+1\ge\sum_i(w_i-1-\delta)-\delta,\qquad
              w_i=b_i-\lambda d_i,\quad \delta=\lambda-2 .
\]
All the \(w_i\) in it are at least \(T_0\) by §5. The bounded error and discrepancy arguments using (B) therefore apply, including to sequences inside a given fixed depth. A divergent transit has a divergent mate. One divergent block chosen from each growing pair can be traversed simultaneously with the others in that selection, and so can any further divergent block in the chosen member. Since all their maxima are asymptotic to B, there is exactly one growing pair and one growing block in each member. Denote the two growing children by \(X_1,X_2\). They are actual disjoint blocks after the [normalization](../../astra63/bounded_slack.md#3-one-divergent-pair-including-possible-shared-vertices). Even allowing a bounded number of common interface sites would suffice.

The split costs \(A_i\), closure C and \(e_i=\max A_i-2\min A_i+2\) of [ordinary margin](../../astra63/ordinary_margin.md#the-split-and-its-prices) have bounded width at each fixed node along the sequence. For the uniform rule across nodes when \(e_1,e_2\) are bounded, use the [factorization](../../astra63/ordinary_margin.md#factoring-a-connector-through-ordinary-poles). Its triangular middle calculation is [gauge turn](../../astra63/gauge_turn.md#prescribed-routing-and-exact-offsets). For a bounded turn charge, the fixed legs and the number of variable private factors are bounded. More explicitly the assembled pole of that calculation has bounded additive excess, since a translated menu inside the turn supplies the estimate there. It is a serial identification of actual full pieces with extrema added. Each piece has excess at least three, hence bounded, and each decomposes into actual subblocks covered by (3). This proves the uniform width bound without applying (3) to a formal new graph. In (F) one may keep its finite gauge as a single assembled pole, or equivalently take the individual gauge menus and adjust the translation by their number minus one, bounded by the same \(O(1+e_1+e_2)\) charge. All fixed side choices lift in the original physical split.

Now make the diagonal choice of [the stationary reduction](../../astra63/ordinary_margin.md#passing-to-stationary-cancellation), retaining the finite prices, finite corrections, and the membership indicators for all offsets at the two powers. There is a common pair \(P,2P\), with \(P\) tending to infinity. This uses only the four one-side comparisons of §4, each omitting the other growing member, and physical closure for opposite comparisons. For any fixed depth all its nodes have minima \(P+o(P)\) and maxima \(2P+o(P)\). In detail all nodes have minimum \((1+o(1))P\), all have the same two powers in range, and lifting a lower comparison gives a price \(P+O(1)\). Only the **relative** estimate on the minimum is needed, not the lower bound \(P-O(1)\).

Discard the original root, and use just the descendant tree of its first growing child. For any fixed node Y of this tree, in the corresponding finite root X we have
\[
              |X|-|Y|\ \ge\ |X_2|-O(1)\ \ge\ b(X_2)-O(1)
                                      \ \longrightarrow\infty .             \tag{4}
\]
This is actual unused order, even if the original root itself nearly used the whole cutoff. Fix any one finite list of gauge graphs of total order m. By (4), eventually \(m\le\lfloor\log_2(1+|X|-|Y|)\rfloor\). Also \(m\le i\) eventually for the originating index i of this root, by §5. Hence (2) applies at Y. Since all gauge prices are fixed and the growing Y prices lie in the asymptotic range \([(1-o(1))P,(2+o(1))P]\), the only usable dyadics are \(P,2P\). The offset indicators stabilize, so the resulting node satisfies
\[
                     R_Y(p)\cap(1+G)\ne\varnothing
                                  \quad\text{for some }p\in\{P,2P\}.
\]
This is precisely (T), for every fixed node and every fixed finite gauge. Countably many such conditions survive. A finite price set arising from a gauge in a limiting move has a finite realization by any one of its eventual occurrences. Its original realizations do not have to have bounded order.

For the auxiliary gauges of the [stationary cancellation proof](../../astra63/binary_stationary.md#data-and-extra-hypotheses) fix any tolerance. One sufficiently late root of §5 is a finite gauge pole whose translated maximum divided by its translated minimum is at most two plus that tolerance. For each requested large target, repeat **that fixed pole** enough times to round the desired minimum upwards. Choosing the original tolerance and pole on successively later target ranges makes the minimum \(a+o(a)\) and maximum at most \(2a+o(a)\). Each request is a finite list in (T). Likewise the sum of gauges from any fixed finite descent is itself a finite list, even if chosen after seeing the limiting tree. There is no use of a list whose order grows with the finite index of the initial root sequence.

The root deletion changes the slope budget only by an additive constant. Before deletion every fixed n-step descent has \(\sum e_i\le2n\) in the limit by telescoping \(b-\lambda d\) and using bounded fixed widths. After deletion every n-step descent from the new root has \(\sum e_i\le2n+2\) since the omitted first charge was nonnegative. The nonnegative errors, finite translates, sibling exclusions, bounded local offsets, uniform width rule and consecutive-move condition are inherited. In particular the no-three-singleton-level test uses just bounded modifications or terminal fusion with the two actual powers. Apply the [general stationary obstruction](../../astra63/binary_stationary.md#slightly-more-general-data). This contradicts the assumed failure for every M. Thus there exists one finite M and an absolute slope for the whole class \(\mathcal A_M\). The proof selects neither by learning whether N is finite.

## 7. Connected poles and charged prices

Now apply the class theorem on the literal blocks of a full connected pole below N. No branch off its terminal block chain is possible by pruning at the sole joint. There are k nonbridge blocks with bivalent ends and at most \(k-1\) bridges. The extrema add. If the block slope is \(\epsilon_b>0\), take \(\epsilon=\min(1/4,\epsilon_b/4)\). On a block,
\[
     b_i-(2+\epsilon)d_i
         \ge (1-\epsilon/\epsilon_b)\,3\ \ge 9/4 .
\]
This covers all bridges at loss \(1+\epsilon\) apiece and proves (1). In particular, using the additive bound again, for \(\nu=\epsilon/(4(2+\epsilon))\) we have
\[
                    b-2d\ge 2+\nu(b+1).
\]
Indeed average the bounds 3 and \(\epsilon b/(2+\epsilon)\) with weights \(3/4,1/4\). These are the charged and ordinary margins used in the serial calculations.

## 8. Order range for use

Every individual physical block to which (1) is applied must meet its own order test. For the [terminal forest](../../astra63/terminal_forest_boxes.md#4-intervals-on-the-clean-chains) at \(w<N\), this is automatic on the literal chain blocks. For \(w\le2N\) mark a site in every block of order at least N, and every unmarked end block as needed, using a private site away from its joint. The block order sum is at most \(2w\), so the extra marks cost \(O(w/N)\). A small end block without any other original low site would already be a forbidden one-defect graph. Every ordinary block in a clean chain is now strictly below N. The original special-block *quantitative path charge* still requires its own separate uniform proof.

For [damaged margin](../../astra63/damaged_margin.md) the undamaged slope input now holds on all smaller blocks. The damaged-step and larger-end inequalities in that proof remain separate local dependencies. For [the signed section argument](../../astra63/signed_escape_without_width.md#2-costing-independent-geodesic-sections), only disjoint individual tests strictly below N can directly use that damaged bound. In a host of order at most \(2N\), first discard every test of order at least N and fix its original path. At most two such tests occur. Under the stated length cap \(d/(BR)\) per section the cost is at most \(2d/(BR)\), absorbed by increasing B as in [the actual two-N argument](../../astra63/true_nested.md#1-a-local-distance-charge-beyond-the-comparison). This licenses the section comparison. The other unit, cardinality and placement steps require their own stated inputs.

[Finite controls](shared_margin_check.py) and [receipt](shared_margin_check.txt) check the catalog thresholds and heredity, scale inequalities by rational arithmetic, bridge costs, 1,458 label folds and 35,730 actual simple cycles using seam edges. The seam fixtures test the combinatorial identity with multiplicity, ignoring cycles internal to a piece. They need not be dyadic-free. These are local checks and do not test the asymptotic hypotheses.

No part of this proof uses an error coefficient chosen after learning a finite N, or the assertion that a growing sequence of comparisons forces a fixed N to be infinite. In particular this does not by itself prove the uniform physical circumference power estimate, the all-scale packing exponent, or a ceiling on the ordinary minimum.
