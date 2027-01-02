# Pass 946 — Leviathan: the linear fan obstruction extends to two changing physical terminal classes

The child of Pass944 has many actual near labels, not necessarily a fixed source. This prevented reusing the linear fan argument of Pass943. Here we remove that restriction using two formal outside terminals only for the interval-cover calculation, and verify all physical path and bank choices when **both** actual endpoints can change. No collapsed label is treated as an original graph vertex for a cycle argument. The resulting dichotomy applies to a true prescribed cut.

## 1. Actual cut and a two-terminal cover device

Let U be a nonempty connected actual open graph with two disjoint nonempty true used label classes A,B, all kept incidences from ordinary sites and no label-label edges. Assume for every actual cross pair a∈A,b∈B an actual external family of simple paths avoiding U supplies a full interval [l+e_ab,u+e_ab]. Their width W=u-l is common; normalize e_(a0,b0)=0 at a chosen shortest proper transverse path J from a0 to b0, price t, and assume |e_ab|<=sigma for all actual pair shifts. Individual exterior paths may meet other exterior labels; a proper transverse path meets only its two end labels. Each cycle closure uses just one external family. Let E=u-2l>=0 and let T be the next dyadic at or above t+l. As before
```
                   g=T-(t+u),       0<g<t-E
```
by original dyadic avoidance. Work in actual unit-edge lengths; weighted versions require actual physical disjoint lifts and are not assumed.

For the interval-cover calculation add two formal vertices alpha,omega with zero-price edges from alpha to every A label and from every B label to omega. Extend J by the two final formal edges. These are used for ordinary path packing and interval bookkeeping only. A proper actual transverse route is obtained from any formal simple alpha-omega path by taking its portion after the last A before its first B and stopping there. Such trimming never increases price. Let F be the minimum total price of two **vertex-disjoint actual proper A-B paths**, including distinct end labels (in the formal graph these have common endpoints alpha,omega only). The minimum for two internally disjoint formal routes is the same: trimming them produces actual disjoint routes of no greater price, and conversely actual routes can be extended at the formal ends. If no such pair exists, see §4.

Define a cheap bypass of price<h as a genuine formal-graph simple path with two endpoints on the extended J and open interior off that extended J. Its covered interval is the strictly intermediate extended J sites. If all internal sites (including a0,b0) are covered, the cheapest interval cover has cost at least F-t. This is the same elementary Menger/interval-dual argument as [radial_fan_dual §2](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d3c4a2151fce410dbb13dc28ce92473f27ffaf0/Research/Erdos64/work/mabel_ii/expansion/radial_fan_dual.md): the union of J and the bypasses of a cover has no one-site separator of the two formal endpoints (any J station can be avoided by its covering bypass), so two disjoint formal paths exist at total price at most the total price of this union. Trim actual endpoints as above. The cost of the union is at most t plus summed bypass costs. Nonnegative interval dual, tightness and the disjoint-span optimum parity sublist are exactly as in the one-source proof and do not require nonzero formal endpoint edges.

## 2. No spurious use of label names inside an optimal bypass

Orient each chosen bypass from its earlier extended-J endpoint to its later endpoint. In an optimum irredundant cheap cover each bypass can be normalized to one of four actual types:

* two actual J positions, no intervening true label;
* alpha to an actual J position, starting at a true A label via its formal edge, no third true label inside;
* an actual J position to omega, ending at a true B label via its formal edge, no third true label inside;
* alpha to omega, one actual proper transverse path between true A,B labels.

To verify this, if a bypass visits an A label not at its permitted start, cut off the earlier portion and prepend the formal alpha incidence. The covered interval only expands to the left. If it visits a B label not at its permitted end, stop there and append omega, expanding the covered interval to the right. If both changes are needed and the B visit precedes the A visit, one may make either one of the shortening operations and then normalize the retained portion. A positive removed physical portion strictly decreases the optimum cover cost, impossible. A zero-priced portion can occur only at the stipulated original start/end formal incidence; otherwise positive unit edges attend any travel between distinct actual labels. Thus the normalized types hold. The formal alpha or omega cannot occur in an open bypass interior by definition, and a0,b0 are already actual J sites; they cannot be unrecorded internal label hits. Both endpoint-changing bypasses, if they occur, are respectively first and last in the chosen disjoint-span sublist; an alpha-to-omega bypass alone covers everything and no other bypass is needed in an irredundant cover of that type.

Replacing an individual J span by a normalized bypass of price c and old actual span price a (formal incidences cost zero) gives one genuine proper A-B route, with the indicated one or two changed actual terminal labels. Its new length is t+delta, delta=c-a>=0 by global shortest transverse price t. Its exterior interval is the original interval shifted by beta=delta+e_ab at those actual endpoints.

Assume
```
                 h+2 sigma <= W+1.                         (1)
```
Then if beta is positive it is <=W+1, so the original and changed intervals overlap or touch. If beta<=0 it already lies below g. In either case delta<g+sigma. Thus every chosen cheap bypass in the optimum cover satisfies the same individual bound as in Pass943,
```
                c < 2t-E+sigma =: M .                      (2)
```
This includes start-changing, end-changing and both-end-changing bypasses. It is crucial that the available exterior family is for the **actual** new cross pair and that t was the minimum across both true classes.

## 3. Whole parity list and linear fan-cost obstruction

In addition require
```
                              h >= 2M .                    (3)
```
The higher-cost parity sublist has cost >=(F-t)/2. Its actual full open supports must be disjoint. For two intersecting bypasses with ordered disjoint/touching spans, concatenate their outer flanks and erase loops, keeping any formal incidence at the outer endpoint. The resulting bypass covers both intervals and costs strictly less than the sum (the two omitted inner flanks have positive price since the shared vertex is internal, and the adjacent station ends are actual). By (2),(3) it is cheap. Normalize label hits as above if needed, which only enlarges the interval or lowers cost. Replacing both old intervals contradicts the optimum cover. This is real open-support disjointness. When both changing endpoints happen to select labels from the old lists, the physical routes cannot revisit those labels internally by the type check above.

Install any chosen subset of the nonterminal bypasses on J. Their gains G sum independently and remain true proper paths with fixed actual endpoints once the choices of endpoint-changing bypasses are fixed. There are at most two endpoint-changing bypasses, one at each end, or just a single both-end bypass. Write delta_s,delta_t for their nonnegative gains (zero if absent), choosing only the one variable in the both-end case. For a selection I of these end choices, the actual cycle lengths include the full interval of width W+G with lower endpoint
```
              t+l + sum_(i in I) delta_i + e_(a_I,b_I).
```
Indeed the independently usable nonterminal gains are each <=W+1, so they generate the whole interval with width W+G for *every fixed* pair of end choices. The endpoint shifts e_(a_I,b_I) need not add or factor between the two endpoints.

Two selections differing at one end have their lower endpoints differing in absolute value by at most delta_end+2sigma <= h+2sigma <=W+1. Thus their two full intervals overlap or touch. The end-choice hypercube is connected (one or two binary choices), so the union of all attained intervals is itself an integer interval containing the original t+l. The upper endpoint for all end substitutions plus all nonterminal gains must therefore lie strictly below T. Consequently
```
             sum_all delta_i + e_(a_final,b_final) < g,
             sum_all c_i <= t+sum_all delta_i < M .
```
The parity list cost gives
```
                         F < 5t - 2E + 2sigma .             (4)
```
This preserves the exact linear bound of Pass943 with only the extra spread allowance in (1). Feasible cutoff condition is W+1>=4t-2E+4sigma. Both endpoints may change together with an arbitrary bounded pair-dependent shift. No equality of dyadic exponents for different comparisons or paths was assumed.

If no cheap cover exists, there is an actual station of the extended J (necessarily an actual vertex, possibly a0 or b0) not straddled below h, and a surviving formal path after its deletion exists by the actual two-path packing. Pass944's physical cut extraction now has two changing ends; the exterior bank for its child is obtained by actual prefix/suffix extension of the corresponding original label pair. A separate write-up is needed for the exact shift ledger in that multi-label descent, rather than treating the virtual terminals as newly physical labels.

## 4. The zero-packing structural alternative

If F is infinite but a proper crossing exists, there is an actual single site separating alpha and omega by Menger, since two disjoint formal paths would otherwise give two proper disjoint crossings. If both A,B have at least two used labels and U is connected, no true label can be such a separator: another label of its color and any opposite label can be linked through U avoiding it. Hence the separator is an ordinary site j of U. Every component of U-j meets the old labels of at most one color, because a component meeting both would give a proper transverse path avoiding j.

This offers a genuine decomposition alternative when the expensive-fan assumption cannot even be posed. Proper transverse paths through j factor into actual A-to-j and j-to-B passages in different components with disjoint interiors. A fixed opposite-side passage plus the original actual exterior family can give a smaller one-sided receiver (which branch and numerical scale need checking). A bound on the maximum ratio of those one-sided receivers has not been proved here. If one color is a sole label, absence of two vertex-disjoint proper crossings can be a mere terminal multiplicity issue, not an ordinary articulation; use the original single-source fan test instead.

The linear fan bound is now reusable with two arbitrary true terminal classes in the wide-bank regime. This is not a bound on their unrestricted maximum passage price; the remaining narrow-bank, uncovered-station, cheap-fan and ordinary-separator regimes still matter. BC-WEAK and BC-STRONG remain open.

[Controls](check_pass946.js) and [receipt](check_pass946.txt) test exact pair-dependent endpoint shifts, the connected union over all end choices, and formal/actual packing equivalence in finite physical fixtures.
