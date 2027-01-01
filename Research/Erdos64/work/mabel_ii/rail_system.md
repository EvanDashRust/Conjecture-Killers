# Short costly returns at all scales on a bridgeless support

1 January 2027 UTC. This upgrades the single-bin argument of [the shared-scale proof](common_window.md). The support can have many unrelated rails and extremely large degrees. Different return prices may lie in arbitrarily many bands, with no loss in the number of bands.

## 1. A physical statement

Let L be a finite graph with no bridges or isolated vertices. Write m for a size parameter, and let \(P\to\infty\). Use positive integer lengths on the edges, realized by actual internally private paths, of total length \(O(m)\). Assume
\[
                 |E(L)|-|V(L)|+c(L)=O(m/P),                     \tag{1}
\]
where \(c(L)\) counts connected components. Thus \(m\gtrsim P\) if L is nonempty. Vertices refer to the original sites of L, with the realizing paths fixed once. Let B be those sites.

Take private arms from distinct B sites to other B sites or to \(o(m)\) labels outside L. Starts and destination roles are disjoint. Different arms may meet only at a common destination. Arm open parts miss all labels and the entire realized L, and they use no L edge. Each arm offers actual lengths \(A_i\subseteq[1,p_i]\), maximum \(p_i\), satisfying uniformly
\[
     \min_i p_i\longrightarrow\infty,\qquad p_i\le C P,\qquad
          |A_i\cap I|\ge |I|/2-o(p_i)\quad(I\subseteq[1,p_i]),               \tag{2}
\]
and a unit difference. The physical union is simple and has no dyadic cycle. Then there are **\(o(m)\) starts**.

This assertion is uniform over (1) at fixed constants. In particular the upper cutoff P is relative to the *average length per independent cycle*. A single isolated short rail with much higher arm prices is not covered on its own.

## 2. Choosing active circuits

In a uniform even subset of L each edge occurs with probability one half. Decompose such a subset into edge-disjoint simple cycles. Their number is at most the left side of (1), since the incidence vectors are independent in the binary cycle space. The sum of degrees of all junctions of degree at least three in L is \(O(m/P)\), by the degree sum. Ignore starts at junctions. Any other start belongs to a selected cycle with probability one half, and belongs to only one in a given decomposition. Such a site's two edges have the same selection indicator.

We can ignore cycles of length less than \(aP\) in any decomposition, at cost \(O(am)\) starts, for any fixed \(a>0\). On the rest, the sum of physical lengths is \(O(m)\). In these arguments a statement of \(o(\text{length})\) on each cycle is uniform by applying the underlying theorem to any contrary sequence of individual cycles. Thus we can always suppose the retained start lies on a cycle D of length at least \(aP\), choosing a sufficiently small if there were a positive density to begin with.

For destinations in B that are not junctions compare the two binary selection indicators. If equal on every even subset, in any decomposition a cycle through the start also contains its destination. Indeed the single cycle is itself an even subset. Thus these arms are sparse by the cycle assertion of [the chord theorem with trivial stems](shared_stems.md#1-layout) on each D. If unequal as functions then they are linearly independent over the two-element field. Thus with probability one quarter the start is on a selected cycle but the destination is not selected. The destination then lies on an unused degree-two portion of L.

For destinations at junctions, use the same chord test whenever their junction lies on D. Otherwise it is a free external label **for that D**, regardless of its other visits in the decomposition. There are just \(O(m/P)\) possible such labels altogether.

For destinations off L, assign each label y a fixed mate, an arrival of least maximum there. Omit this one start per label from consideration, losing \(o(m)\) starts. Its actual path at minimum, used backwards, gives a private stem from y to the omitted start, of cost \(o(p_i)\) for every other arrival i there. Mates are distinct and avoid all retained starts. At junction mates treat y as an external label, from a list of \(O(m/P)\) labels. Otherwise compare the start and mate indicators as above. If equal, use the cycle assertion of [shared stems](shared_stems.md#1-layout) on D, with the mate path as stem. If unequal, with probability one quarter the mate lies on an unused degree-two portion and the start is selected.

This is a counting by expectations, or one may retain a positive-density type in a contrary sequence and choose a single favorable even subset. In the remaining cases either we have external labels from a list of \(O(m/P)\), or **each label has a distinct anchor on unused degree-two portions**, with a private stem, possibly trivial. In both cases a given arm in the remaining list ends off its own D. Subdivide the unused degree-two portions at junctions, omitting the junction sites and their incident edges. There are \(O(m/P)\) paths, counting also one opened path for each unused whole cycle component. Their total length is \(O(m)\). No one of these paths meets any selected D.

## 3. A simultaneous estimate for different anchors

In the distinct-anchor case fix a dyadic band \(s\le p_i<2s\). Take one arm per used label, together with its stem to its anchor. These routes have distinct tips on both sides. We claim that there are
\[
                              O(m/s)                              \tag{3}
\]
of them. The same bound holds trivially for the short list of junction labels. All constants here allow \(s\le CP\).

Open each selected cycle at one edge. For every pair of representatives on the **same** opened cycle whose anchors are on the **same** unused path take the closed interval between their starts and the closed interval between their anchors. Disjoint objects in these two coordinates permit simultaneous changes. Replace the indicated start intervals by the two representatives and the intervening unused path interval. The opening edges are retained. The detours have disjoint interiors on the target side, and the selected representatives have distinct labels. Each changed cycle separately is simple.

On each changed cycle of old length l with k installed arms, the arm maxima have sum at least ks, minima \(o(ks)\), linear excess cardinality, unit differences and largest maximum below \(2s\). The extra stem cost is \(o(ks)\). If the total length of unused-path portions on this cycle is t then
\[
                              ks=O(l+t+s).                       \tag{4}
\]
This follows directly by [uneven interpolation](../astra63/uneven_sumsets.md), since the unchanged portion costs at most l. Use (4) with t included. Summed over the selected cycles the t terms cost \(O(m)\) by disjointness, as do the l terms, and their number costs \(O(m/P)\). Thus at most \(O(m/s)\) such two-interval objects are jointly disjoint.

Apply [the two-interval transversal](../astra63/arbitrary_ladder_matching.md#a-geometric-cutting-calculation) to the formal concatenations of the two lists of paths. Neither interval of any object crosses a formal join. Drop representatives at the cut sites, at most one per cut on either side, and subdivide the remaining actual path pieces to physical diameter \(s/100\) or less. There are \(O(m/s)\) bins in all. Each pair of bins contains at most one representative, since otherwise the two intervals of that pair missed every cut.

A simple cycle of the bipartite projection gives one simple cycle using these representatives and genuine turns of cost at most \(s/100\) per visited bin. By (2), using also the \(o(s)\) stems, its length in projection edges is bounded by an absolute constant. Otherwise the same interval reaches a power of two, since the endpoint losses are \(O(s)\) and the sum of the maxima is at least s times the number of arms. A longest-path endpoint in each subgraph now gives bounded degeneracy. This proves (3) without charging a separate exterior for each pair of rails.

## 4. All labels together

We verify [the several-label test](several_hubs.md#1-statement) with the physical length l of D as its size parameter. At a single label the estimate in any subinterval follows from [simultaneous scales](many_scales.md) on the arm menus themselves. The sum of all used \(p_i\) in disjoint replacements by same-label pairs at distinct labels is \(O(l)\), since these changes can be installed on D keeping the opening edge. Indeed their maxima are \(O(P)=O_a(l)\), so if the sum divided by l diverged, interpolation on that one simple cycle would force a dyadic. A label through which two arms are joined uses no stem. The same replacements with a bound on the arm maxima suffice for smaller price parameters.

For the isolation hypothesis it is useful to count simultaneously over **all** D. For each fixed \(\lambda>1\) choose **arbitrary sublists** on each opened D. In each band below l cut these rails into \(O_\lambda(m/s)\) bins of diameter at most \(s/(100\lambda)\), including the \(O(m/P)\) end costs. Take starts isolated within their own sublist, meaning no other arrival at their label on this D of no larger maximum within \(\min(p_i,l)/\lambda\). At a given bin and label at most one such start in the band is possible. For bands straddling or above l, the same argument works by using diameter at most \(a s/(100(C+1)\lambda)\), since \(l\ge aP\). By (3) there are \(O(m/s)\) labels in each band.

There is one overlap issue in this projection. Different D can share junctions, and a junction label could be on another D. Before projecting, cut **all** the D rails at junctions, omitting those sites. This costs only \(O(m/P)\) cuts since each visit uses distinct incidences. No start is lost, and the surviving bins are disjoint and avoid every external label. A simple projected cycle thus lifts with genuine short turns and is bounded in size by the same interpolation as in §3. This yields \(O_{a,\lambda}(m/s)\) isolated starts. Summing geometrically from the diverging lower cutoff gives \(o(m)\).

For precision, let the cost on D be the maximum isolated count over sublists, separately at each fixed integer \(\lambda\ge2\). The preceding sum bound applies also to these maxima since the optimizing sublists can be selected independently. If there were linearly many remaining starts, choose cycles D with a fixed positive start density and these costs divided by l tending to zero for all fixed integers \(\lambda\), by discarding the few high-cost cycles at finitely many \(\lambda\) and diagonalizing. Their lengths tend to infinity. This is exactly the isolation condition of the several-label theorem, also for real \(\lambda>1\) by rounding up. It gives \(o(l)\) starts, a contradiction. This completes the proof of §1.

## 5. Logical application

Take a connected L in a genuine opening, of total minimum length \(O(m)\), with (1). Use \(m\) also as an upper bound up to a constant on its number of logical edges. On the available exterior assume the fixed test at \(J,\delta\), or designation in F with
\[
                 h\le p_e\le P,\qquad
                |A_e\cap I|\ge |I|/2-o(p_e)
                           \quad(I\subseteq[1,p_e]),\quad h\to\infty.       \tag{5}
\]
Use effective units where appropriate. In a private family as in §1 let each logical arm contain F, and let \(b_i\) be its sum of actual maxima and \(\ell_i\) its logical length. Then
\[
                   \ell_i=o(b_i)\text{ uniformly }
                   \quad\Longrightarrow\quad \#\text{arms}=o(m).           \tag{6}
\]

Indeed discard sole arrivals at external labels. Since L is connected all remaining arms are cyclic in their union with L. More precisely for the positive-excess charge **retain only the arms of positive whole-arm excess**, omitting singletons at the external labels again. Each remaining arm is cyclic. In a uniform even set each occurs with probability one half, and decomposing into simple cycles charges the sum of their excesses by at most the physical minimum length of L, up to a factor two. For this auxiliary test a cycle through an external label uses two private arms, not a shared last edge. This bounds the number with any fixed positive relative excess by \(o(m)\), since \(b_i\ge h\).

On a contrary linear list with positive relative excess tending to zero, [the path calculation](arms.md#2-two-reductions-on-the-price-of-one-path) selects one whole slot \(e_i\in F\) of price \(p_{e_i}\asymp b_i\), with the other minima of total \(o(b_i)\). Only the choices of this slot translated by these actual fixed costs are needed. They satisfy (2), including the upper bound \(O(P)\), the unit step and the moving estimate on the translated full range. Section 1 is a contradiction. No upper cap on the fixed positive edges is necessary. In particular (6) holds when \(\ell_i=o(\max_{f\in F\cap R_i}p_f)\) uniformly.
