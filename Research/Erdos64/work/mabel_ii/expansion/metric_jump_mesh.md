# Vanishing relative gaps at the price being tested

2 January 2027 UTC. We now bound each gap in terms of **its own upper price**, even with no upper bound on the ratio of the terminal maximum to that price. The proof uses the physical geometry in this directory and the finite star and paired-interval assembly of [Astra](../../astra63/strip_partition.md). It avoids applying [the earlier relative-to-maximum result](../../astra63/vanishing_gaps.md) at a smaller, unlicensed maximum.

## 1. Price bound and assumptions

Take X simple, dyadic-free and 2-connected of physical order \(n\le2N\), with z vertices of degree below three and the numerical one-defect comparison strictly below N. Assume the summed strict-gain input to [the metric estimate](metric_damage.md#4-application-to-damage). Use either the fixed weighted crossing choice of [the power hierarchy](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) or [the separate unweighted route](restart_unweighted.md), retaining in particular the respective guarded local comparison hypotheses. These are mathematical dependencies. No algorithm for computing all their numerical constants is asserted.

For every fixed \(\eta,c>0\), if \(a<b\) are adjacent attainable lengths of simple paths between two prescribed distinct vertices, then
\[
                  \boxed{b\le(1+\eta)a+
                               C_{\eta,c}(1+z)n^c.}            \tag{1}
\]
The same holds for adjacent simple cycle lengths **through one prescribed edge**, and on the list of all simple cycle lengths. Under [the stronger quantitative inputs](expander_forward_spacing.md#5-a-quantitative-consequence), one can instead use
\[
                  \boxed{b\le(1+\eta)a+
                    C_\eta(1+z)\exp(C\ln^{3/4}(3n)).}           \tag{2}
\]
In particular throughout any polynomial price range at bounded z the largest **relative** gap tends to zero. The estimate allows all bounded prices to have arbitrary gaps. It does not give an interval of consecutive integers, prescribe a parity or force an exact power.

## 2. Choice of scales before the contradiction

Take a sequence denying the assertion at fixed \(\eta\), with the proposed error coefficient increasing to infinity. Use a genuine path P of length b above the gap. In the cycle cases cut a cycle of length b at the prescribed edge, or any one of its edges in the unrestricted problem, and forbid the cutting edge. Decrease both a and b by one in those cases. The lower value need not be attained in the resulting path problem. All that is required is the actual closure and the exclusion of strictly intermediate prices.

With \(g=b-a\), pass to a subsequence with
\[
              b/g\to L<\infty,\qquad
           g/((1+z)D)\to\infty,\qquad D=n^c
\]
or \(D=\exp(C\ln^{3/4}(3n))\), respectively. In particular n tends to infinity. Use \(r=\lceil n^{c/4}\rceil\) in the power case and \(r=\lceil\exp(C_0\ln^{3/4}(3n))\rceil\) in the quantitative case. Here \(C_0\) is large enough for the original strict-gain aggregate test. Choose C in (2) large enough after \(C_0\). The discrete budget [at this one scale](metric_damage.md#4-application-to-damage) gives
\[
         F=O(1+z),\qquad T=O(r\ln(2n)+1+z),\qquad
                           F+rT=o(g).                            \tag{3}
\]
T bounds the cost in the geodesic bisection assertion and the diameter of every level part. Constants can be increased, independently of n and of the graph realizing the gap.
In fact (3), the single-scale aggregate test and the metric conclusion suffice for the rest. The proof does not assume prices at an arbitrarily high multiple of the distance. For \(b/g\le L+1\) the same scales work without knowing the number of different star destinations.

## 3. Where the argument differs from use of a global maximum

Apply the [crossing interval selection](metric_jump_core.md). In the resulting nondegenerate closed interval of the normalized path, every tip is covered by a vanishing-price jump to another point of that interval. No contact at a strict interior point leads outside. Each contact except possibly the full endpoint pair is crossed within the interval. Its ambient metric diameter divided by g tends to zero. All jumps are realized off **the whole original P**. The crossing property is obtained by minimizing over uncrossed limit contacts. The ambient height proof uses the original graph, with its original low count.

Partition this restricted compact relation by [finite strips](../../astra63/finite_strips.md#statement) at some fixed mesh below \(1/10\). The hypotheses for that partition are just the covered tip relation, the minimum span one and the two- and four-jump reversal tests. They are available on the restricted interval, since any of those changes saving a positive fixed fraction below one would lift on P by keeping the external flanks. At a boundary contact the approximation may use a P site within \(o(g)\) steps outside this interval. In comparing the strictly ordered tips, this has no effect on their order or on their normalized savings.
For each [isolated trim](../../astra63/strip_partition.md#isolated-trims-in-a-remaining-piece) of positive measures, take its two closed rails at strictly interior coordinates, as permitted by the margins in that proof. On this one trim use the following steps.

* The strict crossing and collapse give a true jump E across the two rails and one short longitudinal route by [the first crossing argument](metric_jump_core.md#4-a-short-crossing-on-an-isolated-pair).
* Use the [two collars](metric_jump_crossing.md#2-the-two-forbidden-ends), including an additional outer end rung. In the graph missing the original exterior and the specified connector interiors a shortest collar-to-collar route has length \(O(T)\), by the ambient geodesic in its middle. It reaches both ends up to \(o(g)\) rail costs.
* Sort and retain only actual ordered rungs as in [the bracket calculation](metric_jump_bands.md#2-retain-genuinely-ordered-brackets). There are \(O(T)\) bands. In a band that misses the interior switch, bracket the missing gap by two rungs and close its opposite side by a short rail arc. All but a negligible summed length can be tested in actual geodesic windows of price r. The failed-length budget F and the simultaneous choices within each individual cycle give exactly [the interior switches](metric_jump_bands.md#3-interior-rungs-on-all-but-negligible-length). This is where the product \(rT\) in (3) is used.
* The [forward traverse](metric_jump_bands.md#4-a-physical-traverse) covers both rails up to \(o(g)\) length and uses \(o(g)\) further off-P steps. Its entering and leaving rails are free, as required.

All assertions can be made for any fixed finite list of trims by taking subsequences together. At no point is any ordinary passage of cost above a stated cap presumed to continue through the same physical subgraph as a shorter one.

## 4. One simple physical path

Apply [the endpoint assignment](../../astra63/paired_strip_parity.md#a-path-with-two-sorts-of-segments) and [the partition and realization proof](../../astra63/strip_partition.md#simultaneity-and-the-final-price) at this restricted relation. Here are the scope checks.

1. That proof needs the free-end longitudinal passage only on the isolated trims of §3. It makes a **finite** partition up to a chosen fixed total flat error. It uses the actual real contacts at ordinary ends or the mixed rule with one star change and one nearby ordered turn. No assumption of a continuous single-valued partner map is required.
2. The parity path uses one layout per pair, after the indicated suppressions. When two turns are used together each has a separate interval of both rails. A one-passage choice uses the selected trim transits, with the prescribed approaches and connections from the margins. These alternatives are never overlaid on one paired region. All off-P motion of a trim traverse consists of genuine jumps. Meeting open interiors of traverses on distinct separated trims would give a limiting contact forbidden by isolation. The remaining finitely many short connections and turns can be chosen after the layout with their candidate starts at fixed positive separations. Any previously chosen short connection can meet at most one option from such a list, since meeting two would join their different nearby starts off P and save strictly between zero and g. This is precisely the privacy check in the cited assembly.
3. For the first and last checkpoint take the exterior ends of the actual \(o(g)\)-sized joining neighborhoods, including the actual tips of any used approximations there. Continue from these two exterior ends along the untouched portions of P. There is only one selected incidence at each of these first and last names. If at a true pole of P the joining interval must be clipped, the approximants are already on P and the pole can still be used as that exterior end. At all other names each of the at most two incidents is joined by the prescribed short section, on which no other selected path is used.
The conclusion is a single simple path with the required actual ends, avoiding the specified closing edge when present. The construction saves a fixed positive normalized amount and less than one, up to errors tending to zero, by the [end and total cost check](../../astra63/strip_partition.md#simultaneity-and-the-final-price). It therefore has length strictly between a and b. In the cycle case restore the one omitted edge. This is impossible. This proves (1) and (2).

## 5. Implications and limits

For any fixed \(0<\eta<1/4\), each target \(m\) between the actual minimum and maximum at a pair in §1, with \(m\gg_\eta(1+z)D\) at a sufficiently large fixed multiple, has an attained price in \([(1-\eta)m,m]\). Indeed take the gap straddling m when m is not attained and use (1) or (2) at tolerance \(\eta/4\). The same statement holds immediately above m if it lies below the maximum. Thus no pair can have a fixed-proportion gap at any intermediate polynomial scale at bounded z. The error is still relative. The argument does not supply full cardinality or a prescribed integer.

The dependency chain for the switch through one trim uses the aggregate strict gain at the original host, then the elementary metric proof and the finite combinatorial assembly. It does not require the signed-distance estimate after vertex deletion or global upper pricing in an individual receiver. For finite checks see [the metric tests](metric_damage_check.txt), [the ordered projections](jump_switch_check.txt) and [the crossing controls](metric_jump_check.py) with [receipt](metric_jump_check.txt). The continuous selection and the antecedent comparison theorems are written mathematical inputs.
[Six earlier finite controls](metric_prior_check.py) also [replay exactly](metric_prior_check.txt) against the original endpoint, jump-order and strip receipts. The two extensions are [proper prices with connected exterior](shared_jump_proper.md) and [prescribing every label cut](metric_jump_cut.md).
