# Short physical minima on the logical circumference scale

30 December 2026 UTC. Written consequence of [clipped logical distance](clipped_logical_distance.md), [the constant-count reserve](cardinality_prices.md), [the physical detour ratio](physical_detour_diverges.md) and [the binary height test](deterministic_parallel.md). In particular the proof does not require short logical routes through two prescribed edges. It uses a different route for counting such edges.

## 1. Results and scope

Use actual ordinary derivations strictly below the one-defect order N. They may be a family with the common parameters of [minimum pricing](cardinality_prices.md). Write M for the maximum opened logical circumference, increased to three, and K for the maximum true circuit minimum, also increased to three. Then \(K=O(M)\). Put
\[
          p(A)=\max A,\quad d(A)=\min A,\quad
          E(A)=\max_{[l,r]\subseteq A}(r-2l),
\]
using nonempty integer intervals, including singletons. All statements of order \(o(M)\) are uniform as \(M\to\infty\).

* For every whole true slot menu A,
\[
                      E(A)\ge c\,d(A)-o(M)                     \tag{1}
\]
with c absolute and positive. This includes slots in unenclosed roots, since **their raw children** are proper. The same assertion holds for proper raw bodies and for raw roots with a qualified enclosure or a bound \(E\le C_1K\) as in [clipped routes](clipped_routes.md#1-scope).
* Every proper raw body, and every raw root with one of these qualifications, has
\[
                                  d=o(M).                      \tag{2}
\]
This second assertion is for a 2-connected body, not a serial slot. A serial list of small terms can have a much larger minimum.

* In a rigid opening with one of these qualifications, **every simple logical path of \(o(M)\) steps has true minimum bill \(o(M)\)**. In particular each individual slot in that opening, including a serial one, has minimum \(o(M)\). This includes paths between arbitrary logical vertices, not just paths at the marker.

The price bound used on individual proper raw passages and slots is \(P_*=C M\log^C(2M)\) for fixed C, from [nearly linear prices](nearly_linear_prices.md) and [clipped paths](clipped_routes.md). A slot itself lies on a logical circuit. The constant can include the fixed qualification parameters at a root. Every true gap of a raw or slot menu is at most K. Ordinary raw terms and full turns in the two nonsingleton shores of an incompatible split have the [uniform data](cardinality_prices.md#2-uniform-data-including-at-a-turn)
\[
       |A_i|-1\ge\delta p_i,\qquad
       p_i-2d_i\ge
         \begin{cases}2+\gamma p_i&\text{raw},\\
                       \gamma p_i-C_2&\text{turn},
         \end{cases}                                          \tag{3}
\]
and a unit change and gaps at most K. We write \(p_i,d_i\) for these maxima and minima. The gap test for a turn uses internal circuits in its opening and the true slot-minimum switches, as there. For a turn of a qualified root the same hypotheses hold: its two sites and the possible third socket are the only possible low sites, it is a genuine 2-connected expanded shore, and its internal slots use proper terms. The [detour theorem](physical_detour_diverges.md#a-stronger-result-for-arbitrary-physical-terminals) gives \(d_i=o(p_i)\) uniformly as \(p_i\to\infty\) for either kind of term. Throughout a growing denial the strict comparisons at each fixed order are licensed.

At any proper body or any slot, a fixed physical exterior of price at most K closes every passage. Use the remaining positions of a parent logical circuit at their minima, including the rest of the same serial slot for a proper raw occurrence. It follows that E is at most K on every subfamily of its prices. For a bounded-excess root use its given bound. For an enclosed root without such a fixed price, include the actual independent exterior list of raw terms and units as in [the enclosure calculation](enclosed_prices.md#1-an-enclosed-route). Its units minus its number of terms are \(O(K)\). The full family consists of simple cycle lengths, hence has negative excess. The exterior is for counting only; we do not use its terms as prices inside the root.

## 2. A counting inequality with a variable unit bill

Take any expansion of the menu under study into a list of independent raw terms and turns with u extra unit edges. Include the exterior just specified if needed. Suppose the resulting family has \(E\le C_3M\). Let a,b be the raw and turn counts and let N' count terms of either kind above the threshold
\[
                                T=B M ,
\]
with B a large fixed constant to be set. There are constants \(C_4,C_5\) **independent of B** such that
\[
              N'\le C_4+C_5\,\frac{(u-2a)_++b+M}{BM}.         \tag{4}
\]
Use \(B\ge 10 K/M\), possible with an absolute choice by minimum pricing.

Indeed if there are at least r such terms, reserve the r smallest of them, with r a sufficiently large even constant depending only on \(\delta\). Write H for the largest reserved maximum. In each pair of reserved terms take a K-integer window with at least \(\delta K/2\) prices from one term and a unit pair from the other. The first window exists by partitioning into consecutive K-integer windows. The sum has diameter at most K, a unit step and excess cardinality at least \(\delta K/2\). The [uneven sumset estimate](uneven_sumsets.md#an-uneven-sumset-test) gives an interval of width K in the total reserve for r large, with lower endpoint at most \(rH\). Every unreserved term adds its whole hull. By (3) the resulting interval therefore satisfies
\[
     C_3 M\ \ge\ \gamma(N'-r)H+2a-2r-C_2 b-u-rH .
\]
This proves (4) since \(H\ge BM\). In particular one can pay a fixed multiple of M per **additional** expensive term, by taking B sufficiently large.

## 3. Actual and counting routes

Call a raw occurrence live when its maximum exceeds T. Start with one raw occurrence as above, or all the raw constituents of a single slot. In the latter case the initial number of units is at most the raw count plus one. We construct one actual expansion down to terms at most T. Alongside it keep one auxiliary expansion, called the counting list. The two lists can use different routes, each realizable separately. On every continuing occurrence shared between the lists they have identical further choices available at that occurrence's two fixed poles.

Here are the rules at a live raw occurrence, using its own logical opening.

1. If there is at most one live child, take a shortest logical terminal route avoiding its slot when present. This is a **stop**. In a rigid opening the deletion leaves the terminals connected by 3-edge-connectivity before deleting the marker and that slot. The distance is \(o(M)\) by (1) of [clipped logical distance](clipped_logical_distance.md), since at most four sites are damaged. At a parallel opening use the other branch.
2. If there are exactly two live children in distinct incompatible slots, one in each, this is a binary step. Use the two alternatives in [the incompatible expansion](binary_minimum_frontier.md#2-a-partially-expanded-physical-circuit). A chosen movement exposes all the other raw terms of its slot and its units, and at a rigid split each required nonsingleton shore contributes **one whole turn**. There are at most two turns. The units minus the newly exposed raw count increase by at most two. Every parent passage takes exactly one of the two live children.
3. In the remaining case at a parallel opening take a branch with at least two live children. At a rigid opening with only two distinct live slots that are incompatible and with more than two live children, choose one slot having at least two live children and delete the other. Every terminal route now uses the chosen slot since the original two slots with the marker form a cut. Use a shortest logical route after this deletion. In every other rigid case take an unrestricted shortest logical route. All these routes have \(o(M)\) steps. If there is no live child on the selected route, this is also a stop.

In rule 3 with at least one live child on the selected route, call this a **continuation**. Expose all raw terms and units on the selected route for the actual expansion. If it contains at least two live children, use exactly the same route for counting. If it contains just one, say g, use instead a terminal route containing g **and another live child** in the counting list only. Such a route exists. The exceptional two-slot case was treated explicitly, and any given rigid slot has at most one incompatible other slot by the three-edge criterion and symmetric difference of the two resulting cuts. Two live raw terms in the same slot are always compatible. Thus in the single-live traversal case g has a compatible partner. The [prescribed-slot route](quadratic_activation_prices.md#2-a-low-unit-or-two-unit-move-at-a-unary-step) with logical unit weights has at most \(30M\) steps. We need **only** this linear upper bound on the replacement used for counting. Keep every extra live child on this counting route frozen as an unexpanded term. It is foreign to every continuing choice in the actual list. No use of its physical price on the actual route is inferred.

In particular a continuation increases the number of live raw terms on the counting list by at least one and still represents every live child of the actual list. A binary step uses identical choices in the two lists and preserves that number. Any choice on a continuing child is independent of all exposed siblings and turns, even if that child's orientation on the two routes differs.

## 4. A bounded number of continuations

Use \(h=\lceil M/\log_2(2M)\rceil\). In every live subtree some branch reaches a stop or a continuation in fewer than h binary steps. Otherwise the full binary tree above that depth contradicts [the deterministic height test](deterministic_parallel.md#1-data), applied at \(p=P_*\) with a sufficiently large fixed power of its logarithm. The two alternative movement and closure hypotheses there are exactly rule 2. The available donor has bounded order by the bare-leaf comparison. Fix one such branch for each live occurrence that is reached.

Postpone **the whole chosen segment** at each live occurrence whose first nonbinary event is a stop. Whenever one leads to a continuation, perform its binary steps and then its continuation. No stop has yet been performed. If f continuations have been performed, the counting list has at least f live terms. It also satisfies
\[
      u-2a\le C_6 M+30M f+2h f,\qquad b\le 2h f .
\]
These include any external raw list. A logical route with l steps exposes units minus its raw count at most l; binary steps obey rule 2. Consequently (4) on the counting list gives
\[
               f\le N'\le C_4+(C_5/B)(C_6+1+34f).
\]
Fix B so large that \(34 C_5/B<1/2\), as well as the earlier requirement. Then f and \(N'\) are bounded absolutely **at every stage**, including a possible last overshoot. The construction is finite and must leave only postponed segments. Their number is bounded too, since each contributes an unexpanded live term on both lists.

Now discard the counting list and execute all the postponed segments, each of fewer than h binary steps and a single short stop. On the actual interior list the resulting counts satisfy
\[
                 u-a\le o(M),\qquad b=o(M).
\]
Only a bounded number of \(o(M)\)-step routes occurred, and all the other movements used a total of \(O(h)\) unit overhead. All raw terms remaining are at most T in maximum. By (4), with the exterior added if needed, only boundedly many remaining turns have maximum above T. Replace each of those turns by a shortest logical passage in its own shore. It costs \(o(M)\) steps by [clipped logical distance](clipped_logical_distance.md) at three damaged sites. All raw terms on the replacement are at most T since the split had exactly two live children and neither lies in the shore. The two last count estimates remain unchanged in order.

## 5. Paying the final actual route

On this final interior list the sum of the maxima is \(O(M)\). To see this, write W for that sum. The ordinary sumset estimate at cap T supplies the interval of sums up to losses \(O(T)\) at each end, by (3). If the interval is empty then \(W=O(T+b)\) by the diameter bound from (3). Otherwise, if \(W/M\to\infty\), this interval has width above K. It absorbs the entire hull of every external term, when an exterior list is needed. The resulting interval excess is at least
\[
                   \gamma W+2a-u-C_2 b-O(T+M)
\]
using just the interior counts and the exterior allowance. This is impossible because \(u-a\le o(M)\), \(b=o(M)\), and \(T=BM\) at fixed B. Without an exterior list one uses the directly available \(O(M)\) excess bound.

Here is the sharper signed calculation. Fix a small absolute \(c>0\) with \(c\le\min(1/4,\gamma/2)\) and any \(\eta>0\). For every sufficiently large raw term (cutoff depending on \(\eta\)), its singleton minimum has interval excess
\[
                        -d_i\ge 1+c+c\,d_i-\eta p_i
\]
by the physical detour theorem. On all remaining raw terms together the unequal sumset estimate at the now fixed cutoff gives excess at least
\[
        \sum_{\rm small\ raw}(2+\gamma p_i)-O_\eta(1)
           \ \ge\ \sum_{\rm small\ raw}(1+c+c\,d_i)-O_\eta(1).
\]
The inequality also holds if that sum has bounded total diameter, by adjusting the constant. On every turn use its minimum, with \(-d_i\ge c\,d_i-\eta p_i-C_\eta\) by the three-site detour theorem. Add the intervals independently and translate by the actual u units. The resulting interval belongs to the original interior menu A and gives
\[
          E(A)\ge c\bigg(u+\sum_i d_i\bigg)
                    +(1+c)(a-u)-\eta W-O_\eta(1+b).
\]
The first parenthesis is at least \(d(A)\). Take limits with \(\eta\) fixed and then let it decrease, proving (1). A single bare slot is covered by the additive \(o(M)\) allowance. No logarithmic rate for the physical detour theorem enters.

## 6. Short physical minima

Take a rigid opening as in (2). In its logical graph let P and Q be any two simple terminal routes of \(o(M)\) logical steps each. As in [short-route agreement](short_route_agreement.md#1-the-cost-of-a-circuit-union), their edge symmetric difference S is even and splits into edge-disjoint simple circuits. Write \(d_e,p_e\) for true slot minima and maxima. The sum of the slots' individual interval excesses on S is nonpositive, by applying true cycle exclusion separately on each constituent circuit. No common physical traversal of them all is needed.

At a bounded number of exceptional slots use (1). The remaining maxima sum to \(O(M)\) by [clipping](clipped_routes.md#1-scope) on the two paths. For each of these remaining slot menus the [arbitrary-price signed estimate](short_route_agreement.md#1-the-cost-of-a-circuit-union) gives, at any fixed \(\eta>0\),
\[
                     E_e\ge c_1 d_e-\eta p_e-C_\eta
\]
with an absolute \(c_1>0\). Thus \(\min(c,c_1)\sum_S d_e\le o(M)+O(\eta M)+C_\eta|S|\), and \(\sum_S d_e=o(M)\).

Take **any** simple logical path P of \(o(M)\) steps. Use its two ends as terminals for this argument. There are two edge-disjoint terminal routes \(R_1,R_2\) by 2-connectivity of the opened rigid graph. In turn delete \(E(P)-E(R_i)\) and take a new shortest terminal route \(Q_i\). Connectivity is witnessed by \(R_i\) and the terminal component loses incidences at \(o(M)\) sites, so \(Q_i\) also has \(o(M)\) steps by [clipped logical distance](clipped_logical_distance.md). Every P edge is missing from at least one \(Q_i\), and the two symmetric-difference estimates now give \(d(P)=o(M)\). In particular use a shortest logical route between the actual poles to prove (2); it has \(o(M)\) steps by the same distance theorem.

At a parallel opening apply (1) separately to the two branches. Their prices form a true cycle sum, so their interval excesses sum to a negative number. In particular both branch minima are \(o(M)\). This proves (2) also in this case.

For example when two direct slot arms meet at a common receiver, with a true otherwise private physical connection of length \(o(M)\) between their starts, (1) gives \(d(A_1)+d(A_2)=o(M)\) even though both slots could be serial. Indeed the two independent intervals plus the connection give a simple cycle menu. The same argument works whenever a bounded number of such terms are simultaneous around a circuit with that much extra unit cost. The assertion concerns genuine arm passages, not a disjoint overlay at a hub appearing again in the connecting path.

This proof is a written consequence of the indicated earlier inputs, which include computational comparisons. The auxiliary route supplies only a count; all prices used to prove (1) and (2) come from the actual expansion.

[Finite controls](check_shadow_prices.py) and [receipt](check_shadow_prices.txt) test the hot-partner ordering, compatible choices, auxiliary count and reserve arithmetic only.
