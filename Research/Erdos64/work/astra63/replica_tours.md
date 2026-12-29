# Reordering a cycle on actual repeated labels

29 December 2026 UTC. Written proof in the setting of [repeated blocks](repeated_leaf_groups.md). The size parameter here is **total logical tree length**, which is different from its diameter. The argument permits arbitrary tree slot prices and arbitrary chosen arm prices. It uses the [seven-interval test](disjoint_rails_loss.md#seven-intervals) and simple order changes on an actual set of labels. No comparison threshold is required once the replicas and arm data have been obtained.

## Statement

A finite tree has \(R\ge1\) logical edges, with bare or weak slots. Take \(k\) distinct actual labels outside it and for each label a private arm from a tree site to it. Bases may coincide. All arms avoid the rest of the tree and all other labels. Fix \(B\ge2\). Each arm provides either

* an interval with positive integral lower endpoint \(a\), width at least one and signed cost at most \(B\), or
* a nonconstant menu of positive integers at most \(B\), of minimum \(a\) and difference gcd one or two.

In particular a passage of at most \(B\) logical steps through a bounded leaf block from its joint to one label suffices when [the one-exception hypothesis](leaf_gcd.md) holds. If an active slot is present in a passage, choose that passage and its interval. A nonbare edge inside the block can be used between any two distinct sites there. Otherwise use the entire indicated bare menu. Keep at most one label role per leaf block.

Require at least \(\max(k,6)\) copies of this marked tree and its arms disjoint off the labels, with identical logical arrangement, chosen tree lows and arm data, and the same assignment of **actual** label names. It suffices that each pair can be connected through each replica with the indicated independent prices. In a dyadic-free physical host,
\[
                  \boxed{k=O_B\!\left(\sqrt{R+1}\log(2R+2)\right).}       \tag{1}
\]
If the supporting tree is a **path**, the logarithm can be replaced by its square root. There is no bound here on the number of repetitions of one label.

## The replica metric

Give each tree edge its chosen low as length and append a twig of length \(a\) from each selected base, ending at a point representing its label. Write \(d\) for this tree metric on the points. Every cyclic list of \(j\ge3\) distinct points gives a simple physical cycle. Use a different replica for each successive pair, including the closing pair. No two routes intersect off the labels, and exactly the indicated two incidences meet at each used label. The baseline
\[
                       L=\sum_{\rm consecutive} d(v_i,v_{i+1})
\]
is even since a closed walk of a tree uses each edge evenly. Every twig contributes two independent menus. The tree paths may be kept at their lows.

Keep at least half the labels with the same arm difference gcd, assigning interval arms to one by using just \(\{a,a+1\}\) for the variation. For the large-distance tests below keep the full interval. Write \(k\) for the remaining count. With \(E=4B^2\), every list with \(j\ge 4B^2\) gives every even length in
\[
                         [L+E,L+2j-E].                              \tag{2}
\]
Indeed translate the arm minima to zero and apply the [equal-width reserve calculation](uniform_leaf_size.md#the-parity-and-the-numerical-threshold) to \(2j\) menus of widths at most \(B\). This does not require the arm costs themselves to be small.

Two preliminary bounds will be useful.

1. Any subset of physical metric diameter \(A\) has at most \(C_B(A+1)\) points. Otherwise choose \(j_0=\lceil 4(A+E+1)\rceil\) and a cyclic order of \(4j_0\) points. Rotate so the first \(j_0-1\) distances sum to at most one quarter of the full total. On closing the first \(j\) points, the baseline increases by at most \(2A\) at each insertion. Thus (2) joins for \(j_0\le j\le4j_0\). The first lower is less than half the final baseline, since the latter is at least \(8j_0\) and the extra cost at the first closure is at most \(A+E\). This gives a dyadic.
2. In any connected region of logical diameter \(t\) in the tree, four labels based there cannot be pairwise at distance at least \(2(t+2B)\) in the metric. Otherwise choose six separate replicas, one per pair. Each route offers an interval of signed cost at most \(t+2B\) with the prescribed lower. A bounded-menu arm may be held at its minimum for this test, and the entire tree path uses the original weak intervals. This gives the [seven-interval contradiction](disjoint_rails_loss.md#seven-intervals). Thus three balls of radius \(2(t+2B)\) cover the labels of the region. In particular the first bound implies a constant bound per tree site when \(t=0\).

## A short order

Apply the second bound at \(t=R\), keeping one of the three balls with the most labels. Thus we may retain a fixed fraction with physical diameter \(O_B(R+1)\). For \(q\) between a sufficiently large constant depending on \(B\) and this diameter, partition a depth-first tour of the logical tree into intervals of \(\lfloor q/16\rfloor\) steps, permitting a last shorter one. Every interval sees bases within a connected region of diameter at most \(q/16\). By bound 2 each such set of labels is covered by three sets of physical diameter at most \(q\). The number of points in a pairwise \(>q\) separated set is therefore \(O_B(1+R/q)\).

Construct a spanning tree on these retained metric points in dyadic stages. At distance threshold \(q\), join the previous components using all distances at most \(q\), retaining only edges of a forest for the mergers. Representatives of different surviving components are pairwise farther than \(q\). Each stage therefore costs \(O_B(q+R)\), using the preceding threshold for the number of mergers. For the initial constant threshold use the per-site bound above. Doubling the tree edges and shortcutting gives a cyclic order of total cost \(O_B((R+1)\log(2R+2))\).

On a path, discard the arms of cost exceeding \(m+2B\) where \(m=\lceil 24(R+1)/k\rceil\), now writing \(k\) for the retained count. At most three such arms occur in any interval of \(m\) logical steps, by bound 2. Thus at least half survive for large \(k\). Keep them in path order. The travel along the supporting line is at most twice the retained physical diameter, and the sum of the remaining twig lengths is \(O_B(R+1)\) by the per-site count. This gives total \(O_B(R+1)\).

## Interpolation by permutations

We show that any cyclic order of \(k\) retained labels of total cost \(D\) must satisfy
\[
                            k^2=O_B(D\log(2D)).                       \tag{3}
\]
This assertion alone uses only (2), even baselines, the triangle inequality and the first diameter bound. The preceding short orders and the fixed retention fractions now give (1) and the path improvement.

Suppose to the contrary \(k^2/(D\log(2D))\to\infty\). Put \(p=4\lceil\log_2(4D)\rceil\). Keep the first half of the cyclic order as a fixed list. From the second half take \(2p\) successive disjoint groups of \(n=\lfloor k/(4p)\rfloor\) points each. At least \(p\) of them have internal ordered distance at most \(D/p\). Select exactly \(p\) such groups. All other sites may be kept fixed.

We design one group for each stage \(i=0,\ldots,p-1\). Write
\[
                   w_i=\min(2^i\lfloor k/4\rfloor,16D/p),\qquad h_i=w_i/8.
\]
Break the original order of its \(n\) points at every gap above \(h_i\). The resulting number of runs is
\[
                       q_i\le1+8D/(p w_i).
\]
On each run keep its first and last points permanently, just one for a singleton. Begin with all other points of the run omitted. These choices throughout all the groups define one starting cyclic list, with baseline \(D_0\le D\) by shortcutting. Each run can change its interior independently in the calculation of the baseline. The inter-run edges are fixed, including those joining different groups.

On a run of size \(m\ge4\), insert the interior points in their original order, before the last point. Each insertion has cost increase at most \(2h_i\), by proximity to the preceding point. Then permute the interior arbitrarily by transpositions of labels consecutive in the **original** interior order. They generate all permutations even when the two labels no longer occupy adjacent positions. Each move changes total distance by at most \(4h_i\), since at most four incident edges are changed and the two labels are within \(h_i\). Each complete intermediate cyclic list still has distinct labels.

Some permutation increases the cost over the initial endpoint distance by at least \(c_B m^2\), for all \(m\ge m_B\). Indeed take a uniformly random order of the \(m-2\) interior points. The two expected end costs add to at least the original endpoint distance by the triangle inequality and the identical marginal distribution of the two neighbors. A uniformly random pair of different interior points has expected distance at least \(c'_B m\). This follows since every ball of radius \(m/(10C_B)\) contains fewer than half the interior points for large \(m\), by the diameter bound. The \(m-3\) interior steps give the required expectation. All actual insertion and permutation configurations cost at least the endpoint distance.

Do this for all runs in the group, one after another, leaving small runs unchanged. The possible **even** increments start at zero and include a walk by jumps of absolute value at most \(w_i/2\) to a value
\[
        G_i\ge c_B\sum_{m\ge m_B}m^2
                     \ge c_B(n^2/q_i-m_B n).
\]
Here the sum is over run sizes with multiplicity. Uniformly in \(i\), \(n/q_i\to\infty\) since \(p=O(\log D)\), \(w_i\ge\min(\lfloor k/4\rfloor,16D/p)\), and \(k^2/(Dp)\to\infty\). Moreover
\[
         \frac{n^2}{q_i w_i}\ \ge\
              \frac{n^2}{w_i+8D/p}
                   \ \ge\ \frac{n^2p}{24D}\ \longrightarrow\infty .
\]
Thus \(G_i\ge 2w_i\) throughout for large instances.

At any configuration of the groups at least half the labels remain. Formula (2) gives a common reserve of all even increments from \(E\) to \(E+2\lceil k/6\rceil\) above **that configuration's baseline**. It is applied afresh to each order. Adding the stage-zero walk to this reserve covers a full even interval of span at least \(w_0+G_0\), since the translates overlap. Add the next walk to the accumulated interval in the same manner. This is an operation on sets of attainable prices. Each increment from each group is realized by one interior order, and all chosen orders define one list on which (2) applies. No cycle traverses the different intermediate orders in succession.

At every stage the width before adding the group is at least \(w_i\), by \(w_{i+1}\le2w_i\). For the last half of the stages \(w_i=16D/p\). Their total width contribution exceeds \(D+E\). The even interval starting at \(D_0+E\) now reaches at least twice this value. This forces a dyadic in a true cyclic list, proving (3).

## Transfer

In the [finite-side limit](weak_all_pairs.md#where-enlargement-can-fail), the [replica argument](leaf_label_recurrence.md#1-a-finite-pattern-can-be-repeated-with-its-actual-label-names) can be applied for each **fixed** marked tree with its bounded leaf attachments. The preliminary price and degree bounds may depend on the occurrence. The constants in (1) need only the logical bound on the arms, by the first paragraph. At fixed leaf circumference the [uniform order result](uniform_leaf_size.md) even bounds the number of labels per leaf. To count distinct names, greedily choose names in different blocks, losing at most this fixed factor.

This is a count of **different names** on a connected support. It does not forbid repetitions of one label at distant joints. A tree with many long twigs can still have total length much larger than its diameter. In particular (1) does not replace the different simultaneous tests in [the four-scale tree argument](leaf_tree_scales.md).

## A shorter proof of recurrence

This estimate can replace the last step of [label recurrence](leaf_label_recurrence.md#5-equal-menus-on-positive-density-stations). Keep its uniform marked family, charge to a first label, thinning to \(U\), and stationary geodesic construction. For the initial domination of the shifted measures use the original **ball** estimate there, since a ball can have much more total tree length than radius. Once a geodesic is obtained, positive intensity of stations in its nearest-point cells, with actual labels all different and each connecting path of at most a fixed \(c\) logical steps, is impossible directly.

Indeed among the first \(r\) indices of the stationary path, take one assigned joint per such station, using a path in the cell. The cells are disjoint and the paths meet the geodesic only at their respective bases. A double ray cannot enter a finite open leaf behind one joint. Shortest paths to the assigned joints do not enter other such leaves. Thus the geodesic segment and the approaches are a tree of total logical length at most \((1+c)r\). The finite replica transfer applies to this entire pattern for every fixed \(r\), on one probability-one event. By (1) its station count is \(O_{B,c}(\sqrt r\log(2r))\). Stationarity makes the expectation \(r\) times a fixed positive probability, a contradiction. This argument does not require an expected edge price or separate treatment of its possible divergence. The underlying disjointness is for marks on one chosen geodesic, not all sites in its neighborhood.

## Checks

The [finite controls](check_replica_tours.py) test the equal-width reserve lemma by direct sumsets, all interior orders on small random tree metrics with repeated bases, the cost of adjacent-label transpositions and the feasibility of composing disjoint changes. [Receipt](check_replica_tours.txt). These are checks of the arithmetic and ordering argument, not a verification of the limiting or graph-comparison inputs.
