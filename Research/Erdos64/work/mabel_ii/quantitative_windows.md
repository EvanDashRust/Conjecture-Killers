# A numerical scale for the loss on arbitrary windows

1 January 2027 UTC. This uses the [signed absolute suffix estimate](signed_half.md) and upper-band reflection. The result gives a rate in terms of the enclosing price ratio and signed excess. It makes no assertion that an unknown sublinear error on a single window can be rounded up to half.

## 1. Bound

For a genuine raw or a genuine serial slot as in [signed half §1](signed_half.md#1-statement), put \(B=L+E^+\), where L is its own logical circumference parameter. Let \(p=\max A\) and \(I\subseteq[0,p]\) be any integer interval of length t in edges. Then
\[
 \boxed{\displaystyle
        |A\cap I|\ \ge\ t/2-CB\log^2(2+p/B) .}                 \tag{1}
\]
In a common derivation below N, on **proper raws or any actual whole nonbare slot** one may use \(B=K\), the common circuit-minimum parameter. In particular the latter loss is \(O(K\log^2\log(16+K))\) by [the improved price bound](remote_trimming.md#5-from-a-single-row-to-prices). In the local form the same replacement by \(O(B\log^2\log(16+B))\) applies, since [signed half §5](signed_half.md#5-the-unenclosed-raw-and-a-serial-list) leaves only a bounded number of immediate terms with larger price than a constant times B, each controlled by the common price bound **one level down**. For a serial list first use that step on the few exceptional raw roots at their own \(O(B)\) allowance.

This supplies quantitative information complementary to the [scale-local asymptotic theorem](../astra63/uniform_windows.md#1-results). For example (1) need not be useful when t is just slightly above B and \(p/B\) is very large.

## 2. Prefix calculation on a single maximizing tree

Use a proper raw with full maximum p. On its maximizing tree take a sufficiently large constant times K as the large-node threshold as in [signed half §4](signed_half.md#4-the-bounded-frontier-for-a-suffix). There are at most a constant number of large leaves, maximal unary chains and branching nodes. We need one further feature of that argument. Along the whole tree the nonplain large nodes can be divided into

* calls whose summed cost **outside their one large child** is \(O(K)\) in total,
* a bounded number of other calls, each with boundedly many large children, with all its small children and actual units costing \(O(K)\) on the chosen template.

Indeed on the initial chain use [signed half (2)](signed_half.md#2-one-initial-part-of-the-maximizing-descent). Each substantial side subtree and the stop have width \(O(K)\), with only boundedly many such subtrees. In them use [width rank](../astra63/width_rank_budget.md#1-bounded-rank-along-a-descent) on the boundedly many large chains. One may enlarge the cap above the actual width by using the independent list proof at the enlarged cap, since every translated sum still has width at most that cap. Every unary step here uses a maximizing route so its maximum drop is the cost of the exposed terms on that route. Charge the leaves and branches separately. A plain large node whose sole selected raw is small can just be counted as a large leaf.

At any requested prefix through T, \(T\le p\), use only **the fixed maximizing choice** at each node. Start each chosen child at minimum, then fill integer capacities up to its maximum, greedily in a fixed order. Count full menus at fully allocated terms and continue recursively into the one partially filled child, if any. When the template minimum exceeds the target, stop. This loses only \(O(K)\) since all such minima are \(O(K)\). Stopping at any small raw costs \(O(K)\) too. At a bounded-exception call the full large terms supply half up to \(O(K)\) by [signed half](signed_half.md). The units, unfilled minima and small children cost only \(O(K)\). At a nonexceptional nonplain transition just pay the cost outside the continuing large child. If the continuing child is small instead, the full large term or its minimum and the other terms give a terminal calculation with loss \(O(K)\). These count rules apply to actual prefix sets by adding cardinalities minus one when all are nonempty, using only the minimum on a small or stopped call. In particular if the recursive child receives a target at least its minimum, that minimum is still an actual fallback.

At a continued plain step at current target u with other branch maximum q, gain one for the two units whenever \(q<u\). Use the opposition power or the actual direct edge as in [plain gains](../astra63/width_absolute_half.md#3-counting-the-plain-gains). When \(q\ge u\) pay at most one instead. It remains to bound **just these positions**, which all lie on the single partially followed chain.

## 3. The price class controls its own position range

Use any one consecutive stretch of plain steps or any one of the boundedly many unary chains with small nonplain costs. Along such a chain number the plain sites by cumulative true **maximal** advances before the site. For any two of the sites the sum of the two opposing prices and the positive coordinate difference is the length of a real simple cycle by [nested substitution](../astra63/no_raw_prices.md#1-actual-menus-and-maximizing-steps). These are alternative elementary closures at different pairs, not simultaneous use of a fork and its continuation twice.

For \(s\le q<2s\), s dyadic, all the paid sites in that class have current target at most \(2s\). From the first to the last, the number of plain steps is at most \(s+1\), since the remaining target decreases by two at each and never increases. The other advances in the chosen stretch total \(O(K)\). Thus the coordinate diameter for **all charged positions of this class on that stretch** is \(O(s+K)\). The low classes \(q=O(K)\) cost \(O(K)\) positions together, since the first such charge has remaining target \(O(K)\).

Each opposition of price \(q\gg K\) is a true whole slot with **suffix loss \(O(K)\)** by [signed half §5](signed_half.md#5-the-unenclosed-raw-and-a-serial-list). In this paragraph it suffices that q exceed a large fixed multiple of K. By [remote trimming](remote_trimming.md#1-the-local-bound), on boundedly many s-site windows the number of charged positions of this class is at most
\[
                             O(K\log(2+s/K)).
\]
All \(q\le p\) since on the chosen tree each opposition is affordable at its parent maximum. Summing over the large doubling ranges and the bounded number of stretches proves the prefix bound \(T/2-O(K\log^2(2+p/K))\). Terms with no price through T are included by the early stop bound. The argument does not multiply a per-scale error by the number of slots in the structure.

## 4. Placing any interval

For a proper raw and \(I=[a,a+t]\), choose the bounded antichain of [signed half §4](signed_half.md#4-the-bounded-frontier-for-a-suffix) at target \(p-a\). Its maxima sum to s between \(p-a-O(K)\) and \(p-a\). It gives the template \(p-s+\sum A_i\) with actual prices. Its minimum is between a and \(a+O(K)\), since the number of terms is bounded and each minimum is at most K. If the minimum exceeds \(a+t\), (1) is trivial. Otherwise assign integer targets between the respective minima and maxima to reach the right end of I. Each prefix in the sum is nonempty. Their price sets, with the one fixed translation, now lie wholly inside I. The prefix result on the bounded number of proper terms gives (1). In the calculation for the full prefix no interval version was used.

For an unqualified raw use its immediate maximizing template as in [signed half §5](signed_half.md#5-the-unenclosed-raw-and-a-serial-list). Fix the units and the nonexceptional terms at their maxima, of summed cost \(O(B)\). The remaining boundedly many terms are proper raws. Intersect I with this translated sum of nominal ranges \([0,p_i]\), losing only \(O(B)\) length. Distribute the remaining subinterval across the terms. To ensure the individual subintervals are occupied, first trim by a constant times B at each end and then expand the assigned intervals by K at either end within the ranges. Every raw minimum and gap is at most K. Thus adding the true counts is legitimate as in [the interval allocation](low_windows.md#2-arithmetic-on-a-whole-private-path). This proves (1). Use the same proof for the bounded exceptional roots on a serial list, whose individual signed allowances are \(O(B)\). The common-derivation slot case uses only proper terms. In these passages a smaller loss parameter \(b\le C B\) costs at most \(O(B\log^2(2+p/B))\), by boundedness of \(x\log^2(1/x)\) on \(0<x\le1\).

At a true nominal scale much larger than this loss, the [deficit test](central_fill.md#1-the-two-directions-at-a-single-target) and [third-price interval](outside.md) can now use the displayed bound itself. For two menus with parameters \(B_i,p_i\) the combined shortage on any equally sized windows is at most \(O(\sum_i B_i\log^2(2+p_i/B_i))\). The [earlier asymptotic test](../astra63/unclipped_windows.md) remains available closer to K. The result does not put the nominal scale above the loss unconditionally.
