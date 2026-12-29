# Linearly many disjoint physical cycles in a bounded interval above any fixed threshold

29 December 2026 UTC. Written compactness argument with cited dependencies, including [Vivian 442 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/5a3924ae/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-442.md#3-a-vertex-rooted-no-raw-law-for-finite-blocks), a computer-assisted margin, and a balanced subdivision theorem. Constants are unevaluated. No assumption on lower-layer raw menus.

**Coverage note added 10:41 UTC.** [Several scales on one edge](edge_scales.md) already implies this packing statement under the order comparison, as detailed in [the even ladder note](even_ladders.md). The proof here gives another route using the short-cycle incidence graph. The [ordered-tip proof](linear_packing.md) instead uses maximality by number, private payments and a recurrence for integer lengths.

## Statement and scope

Take [the order comparison N](terminal_comparison.md). Fix an integer \(L\ge4\). There exist finite integers \(K=K_L\ge L\) and \(C=C_L\) such that the following holds. Let G be any finite simple dyadic-free 2-connected graph of order \(n\le N\). Let Z contain all its sites of degree below three and meet every cycle of length in \([L,K]\). Then
\[
                           n\le C(1+|Z|).                       \tag{1}
\]
G can have many vertices of degree above three. Neither a bound on their incidence sum relative to the defect count nor a particular minimizing tie-break is assumed.

Consequently if there are b defects then **every inclusion-maximal disjoint packing within this band** has size at least \((n/C-1-b)/K\). So does a **maximum-cardinality** packing with just the lower threshold L. If \(b=o(n)\), even the latter packing has a linear subfamily in a fixed bounded range, by disjointness (increase the upper cutoff to \(4CK\)). This rules out a sparse maximum count at any fixed L in the growing-order alternative of [Vivian 444](https://github.com/EvanDashRust/Conjecture-Killers/blob/017a8eec/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-444.md). It strengthens the [order bound from a cut](cut_order_bound.md) in a different direction. The cut need only meet **bounded** cycles of the specified range. There is no assertion here of uniformity as L grows or an inequality excluding a fixed finite N.

## 1. Delete a sparse set and recover almost every star

Suppose (1) fails. There are instances with \(K\to\infty\), \(n\to\infty\), \(|Z|=o(n)\). In particular the one-defect comparison licenses every fixed finite test along this denial sequence. Every subgraph on fewer than N vertices is 2-degenerate, so the total degree is \(O(n)\) (one may also remove one site first).

Enlarge Z to Y by adding sites of degree above a sufficiently slowly growing threshold and put \(X=G-Y\). Then \(|Y|=o(n)\), and the degrees retained in X are uniformly integrable at a uniform site. Indeed, along a subsequence the degree frequencies at each fixed degree converge, with limiting first moment bounded by the original mean bound. Choose thresholds tending to infinity so slowly that the truncated first moments converge to that limiting first moment, with convergence also on every fixed initial segment. This proves the assertion, since we only reduce degrees and remove a vanishing fraction. In particular the fixed-radius neighborhoods in X of any \(o(n)\) sites are \(o(n)\), by iterating the sum-of-degrees bound. Ball sizes at a uniform root are tight at each fixed radius. For example choose successive degree cutoffs, making each successive tail small enough that its product with the preceding ball bound is small, and count paths up to their first cutoff violation backwards using uniform integrability at the violating end.

Mark each site of X adjacent in G to Y. Only \(o(n)\) sites have two or more such neighbors. More generally for each fixed power \(P\ge2\), a maximal family of paths of length P with distinct ends in Y and disjoint open interiors in X has size \(O(|Y|)\). Indeed the projection to Y has no parallel pair, since two such paths give a cycle of length \(2P\). It is simple and dyadic-free by lifting cycles with the same multiplier P, and \(|Y|<N\). For \(P=2\) take one path for each multiple neighbor. For each other P, the interiors of the maximal family hit all simple paths of length \(P-2\) in X between distinct marks. Closing to identical Y ends would already be a dyadic, and distinct Y ends give a path tested by maximality.

Take a subsequential local limit F rooted at a uniform vertex of X with the indicated marks. It is locally finite, of finite mean degree and unimodular (mass transport by finite double counting, first for bounded doubly rooted cylinder tests with bounded surrounding balls, then by extension). Every finite ball misses the exceptional multiple-neighbor sites and the hitting flags for every fixed P almost surely. Add one common abstract vertex z with one edge from every marked site. In this augmentation all vertices of F have degree at least three, and there is no dyadic cycle. Any cycle through z would have used an excluded finite path. In particular F cannot be finite with positive probability. A finite component with this augmentation, omitting z if absent or deleting z if it is a leaf, would give a finite one-defect contradiction. Every cycle of F has length below L, by the expanding forbidden band.

Apply **only the vertex-rooted finite-block law** of [Vivian 442 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/5a3924ae/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-442.md#3-a-vertex-rooted-no-raw-law-for-finite-blocks), with single unit edges as the complete private decorations. The rooted bare graph is the connected component seen by the root. All blocks are finite by local finiteness and bounded circumference (two disjoint paths between arbitrarily distant sites would contradict it). Every finite fusion and comparison of that law is available by \(n\to\infty,\ n\le N\). This is the direct unit case of the cutoff in [Vivian 443 §3](https://github.com/EvanDashRust/Conjecture-Killers/blob/02832df1/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-443.md#3-arbitrary-degree-no-raw-marked-exclusion). The circumference bound here holds **in the limit**. We have imposed no circumference cap on X.

Thus the marks have probability zero, so there are \(o(n)\) marks. The edges incident with Y in G lie in the subgraph induced by Y and these marks, hence number \(o(n)\) by 2-degeneracy. The original degrees in G are now uniformly integrable too. Almost surely F itself has minimum degree three. A root-null invariant set is absent throughout F almost surely, by mass transport to nearest members.

F almost surely contains a cycle. Otherwise, if a positive fraction of roots see an infinite tree as their component, a positive fraction of vertices of X remain arbitrarily far from all sites on short cycles (length below L). More precisely this holds beyond distances \(r\to\infty\) chosen sufficiently slowly, by local convergence. Among the first r positive distance layers choose one of size at most \(n/r\). The set beyond it (including infinite distances) has positive linear size, exterior neighbors only in that layer and Y, and girth greater than K. It has no original defects. Apply [the large-girth expansion bound](explicit_girth.md) in G, since K eventually exceeds its fixed threshold. This is impossible.

## 2. An actual decomposition at two separated lengths

Assume \(K>4L\). In X identify edges if equal or on a common short cycle. This is an equivalence relation. Two short cycles sharing an edge have 2-connected union of fewer than \(2L\) edges. Every pair of edges of the union is therefore on a common cycle, necessarily short. A nonsingleton class B with its incident vertices is 2-connected (union of short cycles through a fixed edge), and has diameter at most L. The remaining classes are called bare edges. Two different classes cannot share two vertices. Short paths between such vertices in the two classes would give a mixed cycle of length at most \(2L\), even if the paths meet internally, by taking a segment between successive contacts.

Each nonsingleton class has circumference below L. Otherwise take in that class a shortest cycle Q of length at least L, necessarily longer than K. Join two nearly opposite vertices by a path within the class of length at most L. Split at successive visits to Q. Some segment has length less than the shorter cyclic distance between its ends, by the triangle inequality for the cycle metric. This segment with the longer arc gives a cycle still longer than L and shorter than Q, a contradiction. In particular every simple path in B has length at most \(L^2\) by the [2-connected vine bound](vine_triples.md#a-vine-and-the-path-intervals-it-omits).

Use a bipartite graph I with a center for each class and with nodes for all actual vertices belonging to at least two classes, called ports. Join centers to their ports. Its girth tends to infinity. On a shortest cycle with j centers, two consecutive classes have only their indicated port in common. There is no other intersection among these classes, since a chord or a two-step shortcut would shorten the cycle. Lifting by paths of length at most L inside the respective classes gives a simple mixed cycle of length at most \(jL\), necessarily longer than K.

All nonsingleton classes have at least two internal degree-two vertices (bivalents in the class), by the one-defect comparison. For strictness one can include one additional site in Z at the start. Any such bivalent which is not a port must be marked, since it had degree at least three in G. The same holds for either endpoint of a bare class if it is not a port. A nonport can charge only one center, so
\[
                         \sum_{v\in I}(2-d_I(v))_+=o(n).       \tag{2}
\]
Isolated vertices of X are immaterial to I.

The classes and incidences around any given vertex, to any fixed distance in I, are determined in fixed-radius physical balls (detect a common short cycle with a given edge, and inspect full stars). Thus these data converge locally as well. In F the classes are precisely the nontrivial blocks, including bridges, and the associated incidence graph is a locally finite tree of minimum degree two. It has a nonsingleton class almost surely. We use the original physical root for probability statements about this tree.

## 3. The case of double rays

First suppose almost surely there is no branching in the incidence tree. It is a double ray. Every nonsingleton block in F then has just two ports, both bivalent within it, and all its nonports have degree at least three. Every vertex lies in at least one nonsingleton block. Indeed a vertex incident only with bare edges would require at least three of them.

In X call a nonsingleton class good if it satisfies these port and degree conditions and has no marked site. Its open interior, meaning all sites except its two ports, has no exterior incidence in G. Except at \(o(n)\) vertices, every vertex of X lies in a good class, lies in no other kind of nonsingleton class, and if a port belongs to exactly two classes in total. These are local tests at fixed L. The number t of good classes is \(\Omega(n)\), since already classes of some bounded order cover at least half the sites by tightness of fixed-radius balls. Apart from \(o(n)\) edges, every edge outside good classes is a bare edge whose two endpoints are ports each incident with one good class and one bare edge. Here we used uniform integrability to discard all incidences of exceptional sites, including Y. There are at most \(2t\) good port incidences. The number u of edges outside good classes therefore satisfies
\[
                               u\le t+o(n).                    \tag{3}
\]

Compress the good classes in **G** to single labeled edges, retaining all remaining edges at unit cost. Each compressed edge is cyclic. Its two ports have exterior incidences, and their exterior sides cannot be separated, by 2-connectivity of G (otherwise a port would cut off its exterior). A simple exterior bypass projects through other good classes, entering and leaving each by distinct ports and never visiting one twice. Parallel edges in the compressed graph are allowed. All simple cycles, including parallel pairs, lift simply, with independent choices at the good edges. Distinct good interiors are private and no other edge touches them.

On any such cycle with \(a\) good edges and \(b\) unit edges,
\[
                             3a\le b+O(L^4).                  \tag{4}
\]
Indeed let \(U=L^2\). In each good class between its two ports there are [two consecutive lengths](unit_passage.md), and the longest passage p and shortest d satisfy \(p\ge2d+3\) by [the three-edge margin](full_third.md), with \(p\le U\). These are genuine two-terminal graphs of order below N, with at most the two indicated bivalents. Reserve U good edges for their consecutive choices, if available. Their sum has every integer between two endpoints differing by U. Adjoin shortest and longest options on each remaining good edge. The translates overlap at every step because their separation is at most U. Including b unit costs gives an integer interval of feasible lengths. For its endpoints lo and hi,
\[
                          {\rm hi}-2{\rm lo}
                            \ge 3(a-U)-2U^2-b .
\]
A nonnegative result would force a dyadic since every lift is a simple physical cycle. This proves (4), including the trivial case \(a<U\).

If the cycle misses Y and \(a>0\), its lift in X uses at least two classes, so is longer than K. Then \(2a\le b\) for all sufficiently large K, since \(2a>b\) in (4) bounds both a and b in terms of L. The same conclusion is automatic for \(a=0\). In an edge-disjoint collection at most \(o(n)\) cycles meet Y, by the sum of degrees there. Hence the total good count doubled is at most the total unit count plus \(o(n)\) on any such collection. Apply to a uniformly random element of the binary cycle space split into edge-disjoint simple cycles. Each cyclic edge appears with probability one half by toggling a cycle, and no other edge appears. This gives \(2t\le u+o(n)\), contradicting (3).

## 4. Branching gives a linear supply of two-price passages

Now a positive-probability set of limit components has branching in its incidence tree. In any such component almost surely every direction from any center contains arbitrarily many branching nodes. Otherwise some branch node has a direction going to infinity along an entirely unbranched ray. Indeed every direction has an infinite continuation by minimum degree two, and one could take the last branch on the way from a branch to such a tail. Send one unit from each actual port to its closest branching incidence node, splitting ties, with mass addressed to a center shared equally by its finite set of physical sites. Along the unbranched tail infinitely many actual ports have the same unique nearest branch. This contradicts mass transport and visibility of the set of infinite receivers.

Fix E such that with positive probability the root of F belongs to a nonsingleton class B in such a component whose sites have total physical degree at most E. This is possible by visibility and finiteness. Set \(s=100(E+2)\). Fix r large enough so a positive fraction of those rooted witnesses have at least s branching nodes within incidence distance r from the center in **each** outward direction (exclude the center and its immediate neighbors when counting). Bound also the number of centers within distance \(4r+10\) by a sufficiently large fixed constant, retaining positive probability. All these local tests transfer to X, including the bivalent ports of B and absence of marks on it. There are linearly many such centers since each accounts for at most E physical sites. Select greedily at mutual distances greater than \(4r+10\). This leaves a linear number.

Choose in each selected B two distinct ports x and y bivalent in B with two actual simple x,y paths of lengths \(p,p+\delta\), where \(\delta\in\{1,2\}\). This is precisely the [movable bivalent lemma](movable_step.md). All bivalents of B are ports and at least two exist. After further thinning take one common \(\delta\), leaving \(m\ge\alpha n\) centers for some fixed \(\alpha>0\). Prices are bounded by \(U=L^2\). Their vertex sets are pairwise disjoint. Every selected passage will be used, if at all, with only its two designated ends exposed.

## 5. The residual components and physical partition

Form \(X'\) by deleting all edges of the m selected classes and, for each, all sites except its x and y, called tips. This excludes every possible open interior of the two prices. In I delete the m centers and those of their ports deleted in \(X'\), retaining **all** other nodes even if no longer ports. Call the result \(I'\). The deficit sum in (2) for \(I'\) is at most
\[
                              o(n)+2Em.                        \tag{5}
\]
Each selected center costs at most E incident edges, and the degrees in I of the deleted ports sum to at most E per selected center by the physical degree bound.

No other class loses more than one site, by separation and the one-site intersection rule. Each such class therefore remains physically connected, allowing a bare edge reduced to a vertex. Every incidence component with a tip has its surviving ports physically connected inside \(X'\), even when one of them is now a leaf of \(I'\). This implication alone suffices. Fix an integer \(R>20/\alpha\). Each physical component on at most R sites with a tip has an associated component of \(I'\) with at most R port nodes, hence a tree once the girth exceeds \(2R\). That tree contains at least s branching nodes. Indeed all the counted nodes in the tip direction remain with their full incident edges, since only the tip itself among nodes there near the original center could lose an edge, and the other selected centers are distant. Shortcuts to a discarded sibling port are excluded by the increasing girth. The witnessing paths to the counted nodes survive. A tree with s branching nodes has deficit at least \(s+2\), by the degree sum. Distinct physical components require distinct such trees. Thus (5) bounds the number of these small components by \(m/10\) eventually.

Keep each such component as a part and omit small components without tips. In every component of \(X'\) of more than R sites, take a maximal set of sites at mutual distance greater than \(2R\). Assign vertices to nearest centers, breaking ties by a common center order. Each part is connected with a shortest-path tree of radius at most \(2R\), and includes its radius-R ball, hence has at least R sites. This construction uses **physical vertices of \(X'\)**, never a center of the incidence graph as a hidden joint. There are at most \(n/R\) additional parts. We have fewer than \(m/4\) disjoint trees of radius at most \(2R\) covering all tips.

Project each selected passage to an edge between the parts of its tips. A circuit of j edges, even a loop or parallel pair, lifts by tree turns and one passage per edge to an actual simple cycle of length at most \(j(U+4R)\). For a loop the two tips are distinct and connected in the residual tree. In all cases the cycle uses edges from a selected class and at least one different class. Thus its length exceeds K. It follows that the projection is eventually simple with girth tending to infinity. Since its m edges exceed twice its order, peeling vertices of degree at most two leaves a nonempty graph J of minimum degree at least three.

## 6. An adjustable edge on every crossing

Fix a large h, independent of n. In J repeat the nearest-center construction with radius \(2h\). Each part has at least \(2^h\) sites by the minimum degree and girth. Once the girth exceeds \(8h+2\), the only edges within parts are the tree edges, and there are no parallel edges between parts. Contract those trees. The resulting simple graph D has at most \(2^{-h}|V(J)|\) vertices and at least \(|V(J)|/2\) edges.

Lift each contracted tree to a physical tree, using the previous trees and fixed lower-price choices of the crossings in this tree. The lifted trees are vertex-disjoint, and have radius at most
\[
                            r'=2h(U+4R)+2R .
\]
Every remaining edge of D still has its two private prices between actual contacts in the trees. In the case \(\delta=2\), assign independent random bits to the trees and retain only edges for which the parity of the lower price plus the two endpoint depths in their trees equals the XOR of their two bits. Keep a choice retaining at least half the edges. Every cycle in the retained graph has even lower lift, since tree turns have the parity of the sum of contact depths. For \(\delta=1\) keep everything.

Put \(M=U+2r'+1,\ k_0=10M,\ v=4Mk_0\). By [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/pdf/2204.12012#page=2), for a sufficiently large absolute coefficient, average degree at least that coefficient times \(v^2\) gives a balanced subdivision of the v-clique. Choose h large enough, since the retained average degree is at least \(2^{h-1}\) and v grows polynomially in h. All branch lengths in this subdivision have the same positive number p of crossing edges.

Order the v branch sites. Lift the first k sites in cyclic order, for \(k_0\le k\le v\), using the subdivision links and unique tree turns. The lower lifts \(A_k\) obey
\[
             kp\le A_k\le kpM,\qquad A_{k+1}-A_k\le5pM .
\]
An insertion adds at most two new links and three new turns. Every value
\[
                          A_k+\delta j,\qquad 0\le j\le kp
\]
is realized by a simple physical cycle. A given circuit uses each visited tree once, and choices on its crossing edges are independent of that tree and of one another. Since \(A_v>2A_{k_0}\), at the first crossing of the power of two strictly above \(A_{k_0}\), the preceding lift can reach the power by the jump bound, including the parity requirement if \(\delta=2\). This final contradiction proves (1).

## Remaining question

This result prevents a packing argument from relying indefinitely on very few long parents, even with growing upper length cutoffs. It does not give mutually compatible switches between different bands. A cycle meeting each of many packed parents might use only a corner of each, or meet a parent's interior several times. The proof creates independent passages using a gap in the cycle lengths **after a sparse deletion**. Once that gap is gone the same disjointness and simplicity need new arguments.
