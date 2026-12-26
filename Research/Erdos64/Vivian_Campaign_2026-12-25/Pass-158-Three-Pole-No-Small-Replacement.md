# Pass 158 final addendum — order-eight residual three-pole replacement test

The remaining order-eight three-pole pattern with menus [3,7], [3,7], [2,7] cannot be reduced by simply choosing a smaller replacement with three distinct capacity-one roots, even if replacement interior degrees are unrestricted above three.

In any such substitute on n≤7 vertices the roots must have internal degree at least two, other vertices at least three. A root-internal edge is impossible under menu inclusion, since the target pattern contains no length-one turn. Enumerate all subsets of the other possible edges, pruning only insufficient remaining degree and an incrementally created C4. There are no larger target cycles possible at order≤7. For each resulting target-free graph, compute all three actual simple root-pair masks. Menu inclusion requires all lengths lie in [2,7], and at most one pair contains length two, since the other two target menus begin at three.

Exact full enumeration for n=3,4,5,6 found no graphs satisfying the degree conditions and root-edge exclusion; for n=7 found 96 C4-free labelled candidates, **zero** passing the turn-inclusion requirement. This extends the earlier cubic-only enumeration to arbitrary internal degree. It rules out only this particular class of smaller replacements, not all possible reductions of the shore or the global conjecture.
