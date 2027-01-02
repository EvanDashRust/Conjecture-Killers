# Pass 941 — Leviathan: dual-gap separation extracts a genuinely disjoint expensive-detour bank

Pass939 extracted many actual high-ratio punctured geodesics from Mabel II's finite expensive-fan interval dual, but their open interiors might intersect. This is now repaired by the *dual weight of the intervening physical rail*, not by assuming distinct owners. A long enough gap in the optimum dual makes any two cheap bypasses physically disjoint. Greedy separation then gives a bank of real simultaneous shortest detours; adapting the cutoff yields a finite alternative between one compulsory expensive departure and arbitrarily many such private detours. This part is independent of the special diagonal-cell case and of polynomial ambient scale.

## 1. The actual dual-gap exclusion

Use precisely the finite fan/rail setup of Pass939 and [Mabel radial_fan_dual §§1–2](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d3c4a2151fce410dbb13dc28ce92473f27ffaf0/Research/Erdos64/work/mabel_ii/expansion/radial_fan_dual.md). Let h be the cheap-bypass cutoff, and lambda the nonnegative weights of the optimum interval-cover dual on the actual extended J sites, whenever all its sites are covered. Every genuine cheap bypass with open part missing J has cost at least the total lambda-weight of its strictly covered intermediate sites.

Take two actual cheap bypasses P and Q with disjoint closed spans in J order a<b<=c<d (meeting J only at their own ends). For the disjointness conclusion assume that the total lambda-weight on J sites strictly between b and c is at least h. In particular b and c are distinct. Suppose they meet at an open site z. Join their two outer flanks from a to z and z to d, and independently join their two inner flanks from b to z and z to c. Erase loops in each concatenation. These are two simple actual bypasses missing J internally; it is NOT necessary for these resulting two new bypasses to be mutually disjoint. Their total prices are at most len(P)+len(Q)<2h because the four original flanks partition the edges of the two original paths, counted with incidence multiplicity. Both of the new bypasses cover the weight-h gap (the inner bypass exactly covers it, and the outer covers at least that). If either had price<h it would contradict the very same dual inequality. Thus each must cost at least h, a contradiction to their combined cost.

Hence
```
  lambda-weight strictly between the two spans >= h
       implies the two original cheap bypasses have disjoint open interiors.
```
This conclusion applies even if individual bypass prices are very close to h and even if their owner component is the same. It uses neither a maximum-degree bound nor a prescribed disjoint realization of the cross paths. The endpoints, gaps and flanks are all real vertices and portions of physical paths.

## 2. Extract a simultaneous high-ratio bank at any large fan-cost factor

Let F be the minimum finite cost of an actual two-fan from w to distinct R terminals. Assume its short shortest route price t satisfies t<h/10, and all extended J sites are covered by cheap bypasses. Write Lambda=F/h. Mabel's dual argument gives optimum cover cost >=F-t (with strict inequality if a strict lower threshold was specified). Take its irredundant optimal parity sublist, exactly as in Pass939. Cost >=(F-t)/2. The closed J spans on the parity sublist are disjoint or touch, and every selected interval is dual-tight.

Discard a possible terminal/sink-ending interval (cost<h), then discard bypasses with cost<h/t or ratio of cost to actual J-span price<h/t. The latter two classes cost at most h each by the count and J-span ledgers of Pass939 (at most t intervals and sum of actual span prices at most t). Thus the retained cost is at least
```
                 C > F/2 - t/2 - 3h .
```
Every retained interval uses actual J endpoints and is a cheapest punctured proper passage for those fixed endpoints avoiding J and R internally, with price and return ratio at least h/t (as proved in Pass939). Its price is still <h.

Sort retained intervals along J. Greedily select the first; after each selection skip subsequent intervals until their costs sum to at least h, and then select the next one, if present. Each skipped block costs less than 2h (last summand <h); if the list ends before crossing h, its cost is smaller still. A selected interval plus its skipped block costs <3h. The covered J sites of every skipped intermediate interval lie strictly between the two selected closed spans, even when one of its endpoints touches the adjacent span. By disjointness and dual tightness their total dual weight is at least h. Section 1 therefore proves that all selected bypass open interiors are pairwise disjoint, not just that their rail spans are separate. Their endpoints also cannot coincide, since a positive-weight gap separates their closed spans. Nonconsecutive chosen intervals satisfy the same condition.

If k paths are selected, then C<3hk. Hence
```
             k > F/(6h) - 1 - t/(6h),
             each proper price >= h/t,
             each price / actual J-span cost >= h/t.
```
For instance F>20h already ensures at least three genuine private high-ratio bypasses; when F/h grows the bank cardinality grows. These are independently usable physical passages with disjoint open supports and disjoint spans on J, not arbitrary choices from the same owner. We do not claim every simultaneous use creates one desired cycle with other supplied paths; a specific concatenation and outside closure still need to be justified.

## 3. Adaptive large-fan dichotomy without polynomial-order assumptions

For each internal site of the extended J (excluding w and the sink), let its bypass threshold be the cheapest cost of a bypass straddling it, and let b_* be the maximum of these finitely many thresholds. They are finite because the two-fan exists: after deleting any one of those sites a route survives, whose J-hit sequence includes a straddling bypass. Consider any sequence of actual configurations with F/t tending to infinity.

* If along a subsequence b_*/F is bounded below by a positive constant, some site forces every bypass straddling it to have cost on the order of F. An actual avoiding route gives such a high-price bypass; as in Pass939 one can take a cheapest actual J-to-J proper route or truncate at a target to obtain an expensive terminal departure. The old J-span costs at most t. A sink-ending departure requires the genuine short exterior connector from the original target to that actual other target if a closed exterior return is to be claimed.
* Otherwise take a subsequence with b_*=o(F). Choose integer cutoff h near sqrt(F*max(t,b_*,1)), increasing by one as necessary. Then h/F→0, h/t→infinity and h>b_* eventually. Every internal site is covered by the cheap bypasses, so §2 applies. Both k and the individual lower bounds on price and return ratio tend to infinity. The selected open supports are actually pairwise disjoint, even though the original candidate bypasses may share a large owner component.

This adaptive selection is a purely finite price argument on each graph: it requires no order-dependent rank or bisection assumption, nor a uniform quantitative signed comparison. Nothing ensures that an arbitrary high-maximum receiver actually contains such a costly two-fan, so that upstream property must be proved or used as a case assumption. The selected paths still need actual full-star geometry to prove an absolute ceiling on the receiver, but dispersion is no longer just a count of distinct sites. The outcome is the requested expensive-detour dichotomy in one precise physical fan setting, rather than a completed series-class bound.

[Controls](check_pass941.js) and [receipt](check_pass941.txt) independently check exact interval weight separation, greedy skipping, the finite fan-factor bound, and the adaptive-scale inequalities. They are numerical checks of the displayed dual accounting; the physical disjointness is proved in §1.
