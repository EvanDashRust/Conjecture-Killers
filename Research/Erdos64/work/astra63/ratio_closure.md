# Closing the overhead estimate from the three ear bounds

This note uses the precise hypotheses of [strip frontier](strip_frontier.md), including the finite comparison regime and the fixed untagged realization. The conclusion concerns that setting only.

Use [packing_audit](packing_audit.md) first. For each finite decomposition make the choices in [ratio route](ratio_route.md), including the unary strand choices. At branching nodes pack the unused ears there, with **every** varying good link marked for KKM. The universal per-node estimate is
\[
       \ell_i\le C(1+k_i+p_i),
\]
where \(k_i\) is the number of retained varying children and \(p_i\) the number of unused ears after exclusions. The constant depends only on the fixed data, not on any later ear weight scale. Use the two-hole one-node estimate at unary nodes. The weighted version of Locke's bound gives the preliminary polynomial \(d/m\le C_0m^2\), independently at every varying subroot. The role of this polynomial is only to bound the possible logarithmic cost scales of a given ear weight.

Suppose ratios are unbounded. In each decomposition pass to an extremal ratio subroot among all its varying nodes, with ratio \(R=d/m\to\infty\). The already established polynomial gives \(m\to\infty\). Viewed on this subroot's selected path, the unused ears from all retained branching nodes have distinct endpoints and disjoint interiors as spelled out in [large_ear_bound](large_ear_bound.md). That estimate gives
\[
         \lim_{L_0\to\infty}\limsup\frac{\#\{\text{ears of weight}\ge L_0\}}d=0.
\]
For each fixed \(L_0\), [bounded_ear_density](bounded_ear_density.md) gives \(o(d)\) remaining ears. Thus \(\sum p_i=o(d)\). Since \(\sum(1+k_i)=O(m)\) over the branching nodes, their entire contribution is \(o(d)+O(m)\). Leaves cost \(O(m)\).

All other terms are unary. As in [ratio route](ratio_route.md) let U be the number of unary steps and N the number with a bypass. The two-hole estimate and the bounded runs give a fixed A with \(U\le A(m+N)\). For each fixed J the small-bypass argument gives \(N_{<J}\le U/(2A)+O_J(m)\). Its use is purely on unary chains whose nonchild contributions already have constant cost. The corrected comparable-count crossing estimate gives \(N_{\ge J}\le C' d/J\) for dyadic J sufficiently large. It requires only the actual total length d for the disjoint differences in the pruned tree. Consequently
\[
               d\le o(d)+O_J(m)+C''d/J
\]
with \(C''\) independent of J. Choose J large and then take \(R\to\infty\), which is impossible. Thus the selected maximum-count paths have length uniformly \(O(m)\). Positive density of minimal varying occurrences on these paths now invokes the W-free price recurrence as in [untagged strips](untagged_strips.md).

This argument does not assert that each individual all-exact run on such a path has bounded length. It charges the total over the retained tree. No comparisons above are licensed merely by the order of an arbitrary finite graph.
