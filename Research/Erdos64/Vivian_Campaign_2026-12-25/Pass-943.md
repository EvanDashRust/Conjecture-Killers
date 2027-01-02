# Pass 943 — Leviathan: a wide all-pair exterior bank makes the covered expensive-fan bound linear

Pass942 used a separated sublist of costly bypasses and a single fixed target return, producing a square-root fan-cost bound under its cutoff conditions. In the actual translated all-pair bank state of Pass916 one can do better. Every cheap bypass, including the terminal-changing one, has an individual price cap from the same exterior interval. At a suitable cutoff the **entire optimal parity sublist** is then physically disjoint by strict improvement of the optimum cover, not merely by a greedy dual-gap filter. Adding all its increments forces a linear bound on the true minimum cost of a two-fan. This removes the t<h/10 requirement and directly separates a covered branch from a compulsory expensive-bypass branch.

## 1. Setup and physical endpoint shifts

Use the finite fan setup of Pass939–942: actual source w, target set R, shortest w-to-R path J of price t ending at r0, and minimum actual two-fan cost F (two internally vertex-disjoint w-to-R paths with different final sites). Work in integer actual path lengths, or in a weighted graph only when every needed price comparison lifts to the required real disjoint physical paths. Use the same formal zero-cost sink, actual cheap-bypass intervals and optimum cover. Neither its finite dual nor the deletion path-cover inequality requires t<h/10 for the covered case: this was used to make the earlier extracted bypasses large, not for the optimum/irredundancy and parity properties themselves.

Assume for every actual r in R an exterior family of true simple w-r paths is available with full integer interval
```
                    [l+e_r, u+e_r],   e_(r0)=0,
                    |e_r|<=sigma .
```
Their open supports miss the entire receiver of all proper paths under test; one family is used at a time. This is exactly a fixed-width translated-bank type, not an assumption that different exterior returns can be installed simultaneously. The earlier Pass916 all-pair translations provide it in a suitable actual cut-state, with the spread sigma measured relative to the bank used by J. Write W=u-l, E=u-2l>=0. Dyadic avoidance for J implies T>t+u, where T is the first power at or above t+l, and
```
                 g=T-(t+u),     0<g<t-E.
```
All real closed cycle lengths are at least three, so the first power in these intervals is a forbidden one. Define h as a positive integer cutoff with
```
                         h+sigma <= W+1 .                  (1)
```
For now assume the internal extended J sites are covered by cheap bypasses of price <h.

## 2. Individual bypass cap, including the terminal departure

A cheap bypass of nonterminal type replaces an actual J subpath of price a between two of its real sites, with true price c<h, open part missing J. For the optimum cover we can assume it has no internal R visit: otherwise truncate toward its first target and use the sink, decreasing price while covering a superset. Thus the modified proper w-r0 route is simple. Its increment delta=c-a>=0 by shortestness; delta<=h<=W+1. The old and modified real cycle intervals overlap or touch, so dyadic avoidance forces delta<g.

For a cheap bypass ending at the formal sink, stop at its actual R endpoint r; it replaces the suffix of J from its actual first site, of price a. The new proper path from w ends at r, with price t+delta, delta=c-a>=0 by shortestness to all R. Its actual cycle interval is the original interval displaced by beta=delta+e_r. If beta>0, then by (1) beta<=c+sigma<W+1 or at most W+1, so the original and displaced intervals overlap or touch. Hence beta<g. If beta<=0, then beta<g automatically since g>0. In either case delta<g+sigma. Therefore for EVERY cheap optimum-cover bypass (including the possible sink-ending one)
```
                    c < a+g+sigma <= t+g+sigma
                      < 2t-E+sigma =: M .                 (2)
```
The strictness makes subsequent extremal equalities harmless. This cap is about actual shortest punctured proper routes, not the arbitrary maximum at a target.

## 3. The entire optimal parity sublist is disjoint at a wide cutoff

In addition to (1) require
```
                         h >= 2 M .                       (3)
```
Take an inclusion-irredundant optimal cheap interval cover. By the finite dual proof of [Mabel radial_fan_dual](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d3c4a2151fce410dbb13dc28ce92473f27ffaf0/Research/Erdos64/work/mabel_ii/expansion/radial_fan_dual.md) its total cost is at least F-t. One parity sublist (strictly ordered spans disjoint or touching) has cost >=(F-t)/2.

If any two bypasses in this sublist with endpoints a,b and c,d in J order a<b<=c<d shared an open site, their outer flanks would concatenate and simplify to a bypass from a to d of price STRICTLY less than the sum of their prices: the two omitted inner flanks both have positive price (for the formal sink case the zero sink incidence does not make the entire inner flank zero; shared site is genuinely internal and the inner endpoints are actual J sites). This outer bypass covers both original intervals, including any intermediate gap, even if d is the formal sink. It can stop at the first encountered R and append the sink if necessary, still covering a superset at no greater price. By (2) and (3) it costs <h. Replacing the two old intervals by this one strictly improves the optimum cover, impossible.

Thus the entire chosen parity sublist has pairwise disjoint open supports and disjoint rail spans (shared endpoint when consecutive spans touch is permitted). Neither an upper bound on overlap multiplicity nor the separated-weight greedy filtering is needed in this branch.

## 4. Install every replacement, including the terminal-changing one

There is at most one terminal-changing bypass in the irredundant optimum sublist and it is last. All others can be installed simultaneously on their disjoint rail spans, with their independent optional gains delta_i>=0. The bank width absorbs each increment (<h<=W+1), filling the actual interval from t+l to t+u+sum_nonterm delta_i. If no terminal bypass occurs this implies sum delta_i<g.

If a terminal bypass occurs, let beta=delta_last+e_r, using the fixed exterior family for its actual target. Every subset of the earlier bypass choices remains legal when installing that terminal bypass, since their open supports are disjoint. They give a second complete interval shifted by beta from the first one. If beta>0 it is <=W+1 so the union is complete up to t+u+sum_nonterm delta_i+beta; dyadic avoidance yields sum_all delta_i+e_r<g. If beta<=0, the original interval already implies sum_nonterm delta_i<g and adding beta does not increase its upper end, so the SAME strict inequality holds. Hence in all cases
```
         sum_all delta_i < g+sigma .
```
The disjoint replaced actual J spans have sum <=t. Therefore the cost of the entire parity sublist satisfies
```
                   sum c_i < t+g+sigma < M .
```
Together with its cost >=(F-t)/2, this proves the linear obstruction
```
                   F < 5t - 2E + 2sigma .                 (4)
```
No upper bound on the maximum receiver price was introduced, and no quantitative n-dependent lemma or assumed common dyadic exponent appears.

## 5. The uncovered alternative and regime

A natural integral choice is h=4t-2E+2sigma=2M (all lengths integer). Conditions (1),(3) can be met whenever W+1>=4t-2E+3sigma. If that condition holds and F violates (4), then at least one actual internal site of J cannot be straddled by any bypass of price below h at that cutoff. Since a true two-fan exists, deleting that site has a surviving actual route but it must use a straddling bypass of price at least h. As in Pass939 this yields a genuine expensive punctured departure between actual J sites with short rail connector, or a terminal departure; in the latter case the all-pair real bank supplies the appropriate actual exterior, with their stated translation spread. One should retain the deleted site and actual endpoint labels for the next physical descent.

When the exterior interval is not this wide, the weaker covered estimate of Pass942 can still be strengthened slightly: no t<h/10 or filtering is necessary. Take the optimum parity sublist and discard at most the sink-ending interval. Its cost is >=(F-t)/2-h (strict if a sink interval was discarded, and still > this lower expression if not). Partition into total-price-h blocks and choose maxima in alternating complete blocks exactly as Pass942. Their actual dual-gap disjointness holds at any cutoff, and their span count <=t remains. Under the single-target exterior bank and E>=0 this gives
```
                  F < t + 4h + 8 sqrt(h*t*(2t-E)).
```
This only requires cheap coverage and h<=W+1, without h>10t. The linear multibank estimate (4) requires the stronger width guard but yields a sharp additional contradiction to expensive fans when it applies.

This explicitly identifies how a large actual positive signed bank constrains the upstream fan cost. A receiver may remain in the narrower-bank, noncovered, or never-expensive-two-fan regimes. No assertion that all surviving receivers meet the wide-bank hypothesis follows. BC-WEAK and BC-STRONG remain open.

[Controls](check_pass943.js) and [receipt](check_pass943.txt) check exact interval shift, terminal sum, cutoff cap and parity cost arithmetic including negative translations. Physical disjointness is proved by the optimum-cover improvement above.
