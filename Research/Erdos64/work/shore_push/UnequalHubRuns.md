# A physical dyadic when no single full hub run dominates

Consider disjoint simple leaf cycles and one hub cycle whose cyclic order consists of one consecutive full run per leaf. Each site's unit spoke links it bijectively to one site of its designated leaf, in any order. Extra edges may be ignored. Write q_i for the leaf lengths, H=max q_i, V=sum q_i, L=ceil(log₂(2H+2)), g=4L+4. Assume q_i≥12. A sufficient condition for a physical dyadic is

    V ≥ 10000 g (L+4) H.

There is no comparability assumption on the q_i, girth condition, or bound on repeated incidence between one leaf and the hub. This applies to a quotient star unusually hostile to transferring many disjoint corridors between different leaves. The condition concerns the aggregate size relative to the largest run. It is sufficient and intentionally not optimized.

### Exact local charges

Number a hub segment 0,...,q−1. Let d_j∈{1,...,q−1} be the positive clockwise displacement on the leaf from the foot of 0 to the foot of j. For 1≤j≤q−1 detour from 0 to j through the leaf and then follow the hub segment to its end. The two simple terminal path lengths are

    u_j=q+1−j+d_j,      v_j=2q+1−j−d_j.

Let X_i be all terminal path lengths within this run and its leaf, plus one for its edge into the next run. Any selection x_i∈X_i produces one simple physical cycle of length sum x_i: the terminal paths have disjoint underlying module vertex sets, with distinct end sites and one true join per site pair. For l_i=min X_i and h_i=max X_i one has h_i≤2q_i and

    h_i−2l_i ≥ q_i+ceil(q_i/2)−2floor(q_i/2)−5 ≥ q_i/12.

Indeed the shortest can use the smaller leaf arc at j=q−1 and the longest may use the larger arc at j=1. Distinguish the hub cycle (physical) from the much smaller quotient star.

### Synchronized differences across unrelated permutations

In any group of g modules choose a common integer t with 1≤t≤min(q_i−2). Compare in each module the choices at j=1 and j=1+t. The attainable signed differences u_1−u_(1+t), v_(1+t)−v_1 are c_i+t and c_i−t, where c_i=d_1−d_(1+t). Reversing the two choices also gives −c_i±t. The charge of one cancels in every difference.

The 2^g subsets of modules have at most 2(gH+1) classes according to the sum of their c_i and the parity of the subset size. The interval from the smallest to the largest sum has length sum|c_i|≤gH. Since 2^g>2(gH+1), two distinct subsets agree in both. Subtract the indicators. The coefficients ε_i are ±1 on a nonempty even number r of modules and zero elsewhere; sum ε_i c_i=0. On each active module one may independently compare two actual physical paths whose charge difference is ε_i c_i+t or ε_i c_i−t. Choose (r+2)/2 positives. The two resulting aggregate configurations differ by exactly 2t, with no disjointness requirement between the two alternatives. Within each choice all paths lie in separate modules. This costs only g modules regardless of t.

### Filling enough even lengths with heterogeneous run sizes

If any X_i has mixed parity, reserve one such module for the final parity adjustment. If none has mixed parity, each q_i is even (the leaf arcs at j=1 differ in parity when q_i is odd), and the original hub cycle certifies even total parity. From the unreserved modules accumulate a set with total rim length R first reaching V/200. The hypotheses give enough unreserved weight after losing at most H. Thus V/200≤R≤V/200+H. Sort the accumulated modules in order of nondecreasing length, and partition from the start into groups of g, leaving fewer than g unused at the end.

For a full group of minimum size q let capacity q−2 denote its maximum permitted t. The sum of these capacities is at least (5/6)(R/g−2H). Indeed the leftover weight is less than gH, and the sum of the ranges max q−min q over all full groups is at most H by the sort order. Each group's capacity is at least five sixths of its minimum size. Starting with S=0, ask each group for t=min(S+1,capacity); replace S by S+t and stop when S≥2H. The increments 2t independently fill every even increment up to 2S. Before reaching the threshold there can be at most L groups where t<capacity: each doubles S+1, and other groups increase it. The total capacity missed before stopping is consequently at most LH. If every group were consumed without success, S would be at least (5/6)(R/g−2H)−LH>2H by the displayed V bound. Thus the resulting interval has even width at least 4H.

For the modules in used packets retain the two configurations just constructed. Their aggregate spread before restriction is at most 2R. Hence the loss in upper endpoint plus twice the increase in lower endpoint is at most 6R. Take unconstrained minima elsewhere and choose the reserved mixed-parity module, if any, to make the baseline even. Freeze it there; its loss in the same accounting is at most 4H (the old range of length ≤2H is split between the two endpoint changes). Pair the remaining modules with odd h_i−l_i, freezing any last singleton at its minimum, for a further loss at most 2H. All surviving independent extrema switches have even increments at most 4H. Adding these switches to the packet interval preserves coverage of every even length up to the resulting upper endpoint. The final surplus is at least

    V/12 − 6R − 6H ≥ V(1/12−6/200)−12H > 0.

Every length used is physical, and the final upper endpoint is at least twice the positive lower endpoint. There is an exact dyadic in this interval. A star with one overwhelming run or with permuted sites from different runs interleaved arbitrarily on the hub is not classified by this theorem. Neither the existence of a ring factor nor this particular star arrangement follows in unrestricted minimum-degree-three graphs.
