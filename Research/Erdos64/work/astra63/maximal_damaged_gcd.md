# A maximum passage at large modulus despite missing restorations

31 December 2026 UTC. The [marked version of congruence service](damaged_gcd_service.md) obtains a high proportion of powers on **some** route. A dirty parallel decision can hide almost all of a prescribed maximum. Here we charge precisely the decisions where the missing stars make a pole comparison unsafe. The exterior needed to pay an annulus comes from two unused alternatives, using the **same real apex**. Its total price need not be small. We use [signed charge with deletions](physical_mesh.md#2-intrinsic-distances-on-both-sides-of-a-sparse-cut) separately on these two approaches.

## 1. Result

Take a finite simple physical two-pole through network B as in [large-gcd service](large_gcd_service.md#data-and-conclusion), with poles s,t. Thus B is a single edge or its completion with the terminal edge is 2-connected, and every edge lies on a simple terminal path. Every internal bivalent except for at most d sites has a decoration to one common vertex y off B. Each decoration meets B only at its own base, has positive degree at both ends and all internal degrees at least three, and can be a single edge. Their interiors are private. Assume the actual union, including y, is simple, dyadic-free and of order \(n<N\), the one-defect minimum. All lengths are true physical costs. Assume all simple s,t lengths in B agree modulo some \(g\ge2000\); exact lengths qualify.

For **any** longest s,t path P in B of length p, except at
\[
                       100p/g+O((1+d)^{1/9}n^{8/9})             \tag{1}
\]
internal sites there are arms of power price, including one and two, to y as in large-gcd service. Each arm meets P only at its own base. The arms are private off y and their bases except for matching conflicts. In particular
\[
                              p\ll (1+d)^{1/9} n^{8/9}.          \tag{2}
\]
The implied constants are absolute and independent of g and degree. A nonterminal degree loss in B relative to full degree is charged in d only if its restoration is unavailable. Exceptional sites cannot be assumed to have fictional arms.


We prove a more general accounting point for the nested decisions. Suppose that on a graph of order w at most n with b low sites, after at most **two** vertex deletions, every connected pair of terminals of distance D satisfies
\[
                       E\ge cD-C(1+b+w^{1-\theta}),            \tag{3}
\]
where \(E=\max_{[a,c']\subseteq A}(c'-2a)\) in the actual integer path menu A after deletion, and \(0<\theta\le1/2\). The signed deletion result above gives this with \(\theta=1/3\). The power on \(1+d\) in (1)–(2) can be replaced by \(\theta^2\), with the complementary power on n. For example using the separate [near-square estimate](near_square_signed.md) if available gives every fixed exponent below \(1/4\).

## 2. Geometry of the decisions

Use [the rooted reduced decomposition](clean_strands.md#decomposition-and-clean-pieces). In a visited occurrence of this tree the chosen route is maximizing. All its available lengths agree modulo g by substitution. A dirty occurrence has a marked site strictly between its poles, the d missing bivalents being the marks. These nodes form a rooted subtree, with at most d leaves, at most d branching nodes of summed child counts at most \(2d\), and at most d nodes introducing a local mark at a skeleton site or series joint. Split the remaining unary nodes of the dirty tree into \(O(1+d)\) maximal runs in parent-to-child order. An occurrence not reached on P has no reached descendant. In each run at most one visited node does not traverse its only dirty child.

In a run inspect the **visited parallel** decisions taking their sole dirty child. Designate such a decision when at least one unchosen clean alternative contains an internal vertex. Use one such alternative, with both poles, as its auxiliary network. This network has an internal bivalent in B. Indeed this holds for a path, and any nonpath alternative has a nonbridge block. If it had at most two internal bivalents the [two-spare theorem](fixed_two_spare_step.md) at that block's chain ends would give an impermissible change of one or two. Its internal bivalents have actual full decorations, since it is clean.


On P let the successive pole pairs of the designated decisions in a run be
\[
                    (a_1,b_1),\ldots,(a_k,b_k),
\]
where the a's are nondecreasing in path order and the b's nonincreasing. The open intervals are nested. The left and right coordinate sets are disjoint since the last pair is distinct. Each step strictly advances at least one pole. Indeed between two different visited parallel decisions on a branch of the reduced tree there is at least one series or rigid step, whose chosen passage uses at least two links. The alternative at a parallel decision may itself begin with a rigid child occupying its same two poles; strict decrease at that *individual* transition is not assumed.

## 3. The annular payment

Use a consecutive stretch of the list in §2, from an outer decision i to a strictly later inner one j, in one of two situations:

* The two end pairs are disjoint, and we count some intermediate pairs which are pairwise disjoint and miss both end pairs.
* One pole is **constant throughout** the stretch. Count every intermediate pair, whose other poles are strictly ordered, and designate the constant pole for deletion.

In the first situation use the two left poles as terminals \(v_i,v_j\), and in the second use the two moving poles. Let the annular network consist of the **chosen child** of decision i with the entire occurrence of decision j removed except for its poles. Restore all original decorations at bivalents in the annular interior, putting their other ends at y just as in the original union. Do not add any decorations at the at most four boundary poles. The annulus may be disconnected. Its only losses before deletion are the boundary poles, y if low and any marks inside. Indeed the only ways to leave the chosen child or to reach the removed occurrence in B are through their respective pole pairs. Every intersection of the two boundary pairs in the second situation is just the one constant pole.

Delete y for the terminal measurement, and in the second situation also the constant pole. The two chosen terminals are connected by the intervening P portion, nontrivial and avoiding the deleted pole. The distance between them in this measurement is at least the number l of counted intermediate pairs. To see this, entry to the interior of each corresponding occurrence requires a visit to one of its poles.


The outer chosen site is outside each of those occurrences, while the inner chosen site lies strictly inside it, by nesting of the visited pole pairs and the counted disjointness. In the second situation the deleted pole cannot pay an entry, so every distinct moving site must be used. In either case l different internal positions are necessary. Open decorations after deletion cannot bypass these requirements since they are attached to B at single sites.

For the exterior at each end retain the designated unused auxiliary network with its internal bivalent decorations to y. Delete the other pole of that network, asking for the true path lengths from \(v_i\) or \(v_j\) to y respectively. These terminal pairs are connected even after the indicated deletions: use a passage of the auxiliary network to any internal bivalent and its decoration. Before deletion all sites except possibly the poles and y were full. No exterior path now visits the annulus except at its indicated terminal. The two exterior graphs after deletion meet only at y. In particular if a pole was constant it has been removed from **both** of these graphs too. Thus any three of the measured paths together form one simple physical cycle.

Apply (3) separately in the three graphs. Let w be the sum of their orders before deletions, including the copies of y and the boundary sites, and h the number of marks in the open annulus. The sum of their three E values is strictly negative. Indeed intervals attaining each E concatenate to an interval of cycle lengths, and a right end reaching twice the left end would force a power of two. This proves
\[
                         l\ll 1+h+w^{1-\theta}.                 \tag{4}
\]
We need no upper bound at all on the costs of the exterior paths. The metric lower bound was needed just in the annulus.

When using R disjoint stretches in list order over the runs, meaning the selected index intervals within a run are disjoint, the total w is \(O(n+R)\) and the summed h is at most d. Here is the order check. The annulus plus the two chosen alternatives lies in the outer occurrence. It contains no open vertex of the **traversed child** of the inner occurrence. Any later stretch on that same descent is inside this child, including stretches below a subsequent branch in the dirty tree.


Two stretches on incomparable branches have disjoint open supports by the pole property of expansions. Thus the open vertices (including their given decorations) on one stretch are never charged as open vertices on another. Each stretch can charge its own bounded number of boundary copies and y. This sums separate inequalities on actual subgraphs, requiring no comparison on their union after copying any boundary sites.

### First charge, then remove a stationary site

In each run take a maximal disjoint sublist of designated pole pairs, not requiring consecutive indices. When there are at least three, use the first and last as ends of a stretch of the first kind, counting the other members of this disjoint sublist. Apply (4), one stretch per such run. The number q of selected pairs over all runs satisfies
\[
           q\ll 1+d+(1+d)^\theta n^{1-\theta}
             \ll (1+d)^\theta n^{1-\theta}.
\]
Here and subsequently use concavity for the sum of \(w^{1-\theta}\). The number of marked nodes plus the number of all tree nodes is not needed: the runs number \(O(1+d)\).

Every designated pair in a run meets one of the \(2q\) selected endpoints by maximality there. A fixed endpoint occurs on a consecutive interval of the list in its run, always on the same side. Thus we can cut these lists into \(O(1+d+q)\) disjoint stretches on each of which one pole is constant: split at entrance and exit indices of the indicated endpoint intervals, leaving all indices covered. The bound is global even when an endpoint reappears in other runs, since q counts its selections with multiplicity across runs. In stretches of at least three use (4) in the second situation. Writing J for the number of designated decisions, we obtain
\[
           J\ll 1+d+q+(1+d+q)^\theta n^{1-\theta}
                       \ll (1+d)^{\theta^2} n^{1-\theta^2}.      \tag{5}
\]
We used \(q=O(n)\) above and the fact that \(1+d\le O(n)\). There is no assumption that two different left sites must appear whenever the nesting is long.


## 4. Rigid and short-alternative counts

We detail the remaining use of [the selected-tree argument](large_gcd_service.md#the-selected-tree). Call a visited parallel node short if some unused alternative has maximum one or two. Every short node is variable: at constant length one we would have duplicate edges and at two we would have a square between two alternatives. The maximum on the whole occurrence is one or two modulo g. For a clean visited parallel node which is not short, the untouched alternative supplies an arm at either pole, avoiding the opposite pole, by [the clean comparison there](large_gcd_service.md#assigning-the-arms). This comparison uses only the decoration of the clean node's internal bivalents. A dirty visited parallel node which is not short was charged in (5) or is one of \(O(1+d)\) exceptions. Indeed on one of the runs, if it follows its dirty child then each unchosen alternative is clean and not a single edge.

Every rigid node is variable, by the interior-link identity of [the same proof](large_gcd_service.md#through-expansions-and-their-pole-incidences), independent of any missing decoration. Form the tree of visited variable nonseries occurrences with a virtual root. Each has length at least g aside from the virtual root, by maximality. If there is any, put \(D=p/g\ge1\). There are at most D leaves, at most D branching nodes aside from the virtual root, summed child counts at branching nodes at most \(2D\) including the possible branching root, and at most \(2D\) runs of nonvirtual unary nodes. The sum of all unary advances (node length minus child length) is at most p by disjointness.

In one run, any three short parallel nodes spend at least \(g-1\) between the first and last. Indeed their lengths **strictly decrease among the parallel nodes** by the reduced-tree observation in §2, and the residues are one or two. This does not require a strict decrease from every dirty parallel node to the next nonseries node of arbitrary type.


Thus the count of short nodes is at most \(2p/(g-1)+4D+2D\le9D\). The rigid counts in [large-gcd service](large_gcd_service.md#a-rigid-unary-step) apply without change: at most \(7D\) visited rigid nodes and at most \(41D\) selected rigid skeleton links in total. For clarity, these calculations use only the true maximum weights and their congruences. At a small unary rigid step the continuing link of the forced \(K_4\) has weight a positive multiple of g. These weights strictly decrease **between such rigid nodes**, since the next rigid traversal has other links of positive price. A possible zero advance at an intervening parallel node does not change this. The two-band change, bounding selected edges per rigid node, is made on the true maximizing path with no restrictions on its skeleton passage. If there is no variable node the rigid and short counts are both zero.

Give arms to every internal bivalent on P with a decoration, using the direct edge, a common neighbor or identification of its ends. Use also the available clean parallel offers. A position with an extra edge in B not accounted for must lie at an end of a selected rigid link or at a visited parallel pole, by tracing that edge to the first omission on the visited tree. Thus the short and rigid counts lose at most \(2(9+41)p/g\) positions. The extra cost at dirty parallels, including both poles per charged decision, and the original marks cost \(O(1+d+J)\). The offers stay private except for possible pairs using a common unused branch, as at a clean occurrence their supporting sites avoid its poles except when one is the origin. This proves (1).

## 5. Two images

The total cost of the chosen arms is \(O(n)\) by interior privacy with multiplicity at most two. Discard those above \(\lceil\sqrt n\rceil\), at cost \(O(\sqrt n)\). For each remaining price a at position i place the two images \(i+a,\ i-a+U\), with dyadic \(4\lceil\sqrt n\rceil<U\le8\lceil\sqrt n\rceil\). A collision among different allowed groups gives a dyadic through y; within a matched pair at most one image can coincide by the sum of images at a position.


Consequently
\[
             \tfrac32\big(p-100p/g-O(1+d+J+\sqrt n)\big)
                              \le p+O(\sqrt n).
\]
Since \(g\ge2000\), (5) proves (2) and its general version.

The proof works with an arbitrary true common vertex y. It does not claim safety of identifying several different labels, or allow an exterior decoration to re-enter the annulus before reaching y. [Finite controls](check_maximal_damaged_gcd.py) and [receipt](check_maximal_damaged_gcd.txt) check the pole-interval and separation ideas independently of the physical signed estimate.
